"""repair.py / mp4index.py: finding and fixing sound out of step and interlaced pictures. The judging is
tested on numbers; with ffmpeg there, on small files that really have the faults."""
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helpers

idx = helpers.load("webui/mp4index.py", "mp4index")
rep = helpers.load("webui/repair.py", "repair_under_test")
FF = shutil.which("ffmpeg") and shutil.which("ffprobe")


def track(kind, seconds, rate=44100, hole_at=None, hole=0.0, second=0.0):
    f = 1024.0 / rate
    if kind == "video":
        return {"stts": [(int(seconds * 30), 1)], "scale": 30, "frames": int(seconds * 30),
                "length": seconds, "damage": ""}
    if hole_at is None:
        n = int(seconds / f)
        return {"stts": [(n, 1024)], "scale": rate, "rate": rate, "frames": n, "length": n * f, "damage": ""}
    a, b = int(hole_at / f), int(second / f)
    return {"stts": [(a - 1, 1024), (1, 1024 + int(hole * rate)), (b, 1024)], "scale": rate, "rate": rate,
            "frames": a + b, "length": (a + b) * f + hole, "damage": ""}


class JudgeSoundTest(unittest.TestCase):
    def judge(self, v, a):
        return rep.judge_sound({"video": v, "audio": a})

    def test_a_good_file(self):
        self.assertIsNone(self.judge(track("video", 3600), track("audio", 3600)))
        self.assertIsNone(self.judge(track("video", 3600), None))
        self.assertIsNone(self.judge(track("video", 3600), track("audio", 3000)))   # sound may end early

    def test_second_recording_at_another_rate(self):
        # 3000 s at 44.1, then 600 s recorded at 48 but labelled 44.1
        k = 48000 / 44100.0
        r = self.judge(track("video", 3600), track("audio", 0, hole_at=3000, hole=3000 * (k - 1), second=600 * k))
        self.assertEqual((r["what"], r["fix"]), ("rate", True))
        self.assertEqual([p[1] for p in r["pieces"]], [44100, 48000])
        self.assertAlmostEqual(r["at"], 3000, delta=1)

    def test_a_very_short_second_recording(self):
        k = 48000 / 44100.0
        r = self.judge(track("video", 4856), track("audio", 0, hole_at=4818, hole=4818 * (k - 1), second=38 * k))
        self.assertEqual(r["what"], "rate")

    def test_a_real_hole(self):
        r = self.judge(track("video", 3600), track("audio", 0, hole_at=1000, hole=20, second=2580))
        self.assertEqual((r["what"], r["fix"]), ("hole", True))

    def test_what_cannot_be_worked_out_is_only_reported(self):
        r = self.judge(track("video", 17154), track("audio", 0, 48000, hole_at=12122, hole=1043, second=3989))
        self.assertEqual((r["what"], r["fix"]), ("unclear", False))
        r = self.judge(track("video", 3957), track("audio", 4392, 48000))
        self.assertEqual((r["what"], r["fix"]), ("unclear", False))

    def test_all_of_it_labelled_wrong(self):
        r = self.judge(track("video", 3600), track("audio", 3600 * 48 / 44.1))
        self.assertEqual((r["what"], [p[1] for p in r["pieces"]]), ("rate", [48000]))

    def test_damage(self):
        v = dict(track("video", 3600), damage="3 frames with an impossible size")
        self.assertFalse(self.judge(v, track("audio", 3600))["fix"])


class JudgePictureTest(unittest.TestCase):
    def test_points(self):
        j = rep.judge_points
        self.assertEqual(j([(0, 0, 45)] * 3), "")
        self.assertEqual(j([(45, 0, 0)] * 10 + [(20, 0, 25), (0, 0, 45)]), "tff")
        self.assertEqual(j([(0, 45, 0)] * 12), "bff")
        self.assertEqual(j([(45, 0, 0)] * 3 + [(0, 0, 45)] * 9), "part")
        self.assertEqual(j([(45, 0, 0)] * 6 + [(0, 45, 0)] * 6), "")          # a fine pattern fools idet
        self.assertEqual(j([(3, 0, 2)] * 3), "")                              # a still says nothing


class RetimeTest(unittest.TestCase):
    K = 48000 / 44100.0
    F = 1024 / 44100.0

    def facts(self):
        a, b = int(1000 / self.F), int(500 * self.K / self.F)
        return {"what": "rate", "at": a * self.F, "hole": 88.4, "holes": [88.4, 0.0], "label": 44100,
                "pieces": [[a, 44100], [b, 48000]]}

    def cue(self, t):
        return "1\n%s --> %s\nHi\n" % (rep._srt(t), rep._srt(t + 1))

    def at(self, text, n=0):
        return rep._sec(list(rep._STAMP.finditer(text))[n].groups()[:4])

    def test_lines_before_the_join_stay(self):
        self.assertAlmostEqual(self.at(rep.retime(self.cue(500), self.facts(), self.F)), 500, delta=.01)

    def test_lines_after_the_join_with_the_hole_counted(self):
        # 100 s into the second recording: the broken file says 1000 + 88.4 + 100 * 48/44.1
        got = rep.retime(self.cue(500) + "\n" + self.cue(1088.4 + 100 * self.K), self.facts(), self.F)
        self.assertAlmostEqual(self.at(got, 1), 1100, delta=.2)

    def test_lines_after_the_join_with_the_hole_closed_up(self):
        text = self.cue(1010 * 1.0) + "\n" + self.cue(1000 + 100 * self.K)
        self.assertAlmostEqual(self.at(rep.retime(text, self.facts(), self.F), 1), 1100, delta=.2)


def ff(*a):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + [str(x) for x in a], check=True)


@unittest.skipUnless(FF, "needs ffmpeg")
class RealFilesTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d, True)
        self.trashed, self.done = [], []

        def trash(paths):
            out = []
            for p in paths:
                q = os.path.join(self.d, "trash", os.path.basename(p))
                os.makedirs(os.path.dirname(q), exist_ok=True)
                os.rename(p, q)
                out.append(q)
            self.trashed += out
            return out, None
        self.r = rep.Repairer(os.path.join(self.d, "repair.json"), os.path.join(self.d, "work"), trash,
                              self.done.append)

    def p(self, name):
        return os.path.join(self.d, name)

    def wait(self):
        for _ in range(600):
            if not self.r.P["running"]:
                return
            time.sleep(0.05)
        self.fail("still running")

    def broken_sound(self):
        """80 s at 44.1 kHz and 40 s at 48 kHz, joined and labelled 44.1: made by writing the wrong
        rate into a file whose frames came from a 48 kHz encoder."""
        out = self.p("movie.mp4")
        ff("-f", "lavfi", "-i", "color=c=gray:s=64x64:r=10:d=120", "-f", "lavfi", "-i", "sine=f=440:r=44100:d=80",
           "-f", "lavfi", "-i", "sine=f=440:r=48000:d=40", "-filter_complex",
           "[2:a]asetrate=44100[b];[1:a][b]concat=n=2:v=0:a=1[a]", "-map", "0:v", "-map", "[a]",
           "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", out)
        # open the hole: the frame at the join lasts 80 * (48/44.1 - 1) s longer
        with open(out, "rb") as f:
            b = bytearray(f.read())
        a = idx.tracks(out)["audio"]
        n = int(80 * 44100 / 1024)
        at = b.rfind(b"stts")
        cnt = struct.unpack_from(">I", b, at + 8)[0]
        self.assertGreaterEqual(cnt, 2)          # room for: before, the long one, after
        size = struct.unpack_from(">I", b, at - 4)[0]
        table = struct.pack(">IIIIIII", 3, n - 1, 1024, 1, 1024 + int(80 * (48 / 44.1 - 1) * 44100),
                            a["frames"] - n, 1024)
        b[at - 4:at - 4 + size] = struct.pack(">I", 12 + len(table)) + b"stts" + b"\0\0\0\0" + table
        grow = 12 + len(table) - size
        pos, end = 0, len(b)                     # every box around it grows too
        for name in (b"moov", b"trak", b"mdia", b"minf", b"stbl"):
            hits = []
            i = pos
            while i + 8 <= end:
                s, k = struct.unpack_from(">I4s", b, i)
                if k == name:
                    hits.append((i, s))
                i += s if s >= 8 else 8
            i, s = hits[-1]
            struct.pack_into(">I", b, i, s + grow)
            pos, end = i + 8, i + s + grow
        with open(out, "wb") as f:
            f.write(b)
        return out

    def test_sound_is_found_and_fixed(self):
        path = self.broken_sound()
        found = rep.check_sound(path)
        self.assertEqual((found["what"], found["fix"]), ("rate", True), found)
        with open(self.p("movie.en.srt"), "w") as f:
            f.write("1\n00:00:10,000 --> 00:00:11,000\nHello\n")
        before = idx.tracks(path)["video"]["frames"]
        self.r.fix("sound", [path])
        self.wait()
        self.assertEqual(self.r.P["errors"], [])
        self.assertEqual(self.done, [path])
        t = idx.tracks(path)
        self.assertEqual(t["video"]["frames"], before)
        self.assertAlmostEqual(t["audio"]["length"], 120, delta=0.3)
        self.assertIsNone(rep.check_sound(path))
        self.assertEqual(len(self.trashed), 1)
        # both recordings are the same 440 Hz tone again
        for at in (20, 100):
            r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(at), "-i", path, "-t", "4", "-vn",
                                "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
            s = struct.unpack("<%dh" % (len(r) // 2), r)
            crossings = sum(1 for x, y in zip(s, s[1:]) if x < 0 <= y)
            self.assertAlmostEqual(crossings / (len(s) / 8000.0), 440, delta=3)
        self.assertEqual([f for f in os.listdir(self.d) if "vault-part" in f], [])

    def interlaced(self):
        out = self.p("comb.mp4")
        ff("-f", "lavfi", "-i", "testsrc2=s=320x240:r=60:d=20", "-f", "lavfi", "-i", "sine=d=20", "-vf",
           "tinterlace=interleave_top,setfield=prog", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12",
           "-c:a", "aac", out)
        return out

    def test_interlaced_picture_is_found_and_fixed(self):
        comb, clean = self.interlaced(), self.p("clean.mp4")
        ff("-f", "lavfi", "-i", "testsrc2=s=320x240:r=30:d=20", "-c:v", "libx264", "-preset", "ultrafast", clean)
        self.r.scan("picture", [comb, clean])
        self.wait()
        f = self.r.findings([comb, clean])["picture"]
        self.assertEqual(f["checked"], 2)
        self.assertEqual([(x["path"], x["what"], x["order"]) for x in f["found"]], [(comb, "interlaced", "tff")])
        self.r.fix("picture", [comb])
        self.wait()
        self.assertEqual(self.r.P["errors"], [])
        t = idx.tracks(comb)
        self.assertAlmostEqual(t["video"]["frames"], 1200, delta=4)      # both halves of every frame
        self.assertIsNone(self.r.check_picture(comb))
        self.assertTrue(os.path.exists(self.trashed[0]))

    def test_a_failed_repair_leaves_the_movie_alone(self):
        comb = self.interlaced()
        with open(comb, "rb") as f:
            was = f.read()
        self.r.scan("picture", [comb])
        self.wait()
        self.r._encoder = lambda: ["-c:v", "no-such-encoder"]
        self.r.fix("picture", [comb])
        self.wait()
        self.assertEqual(len(self.r.P["errors"]), 1)
        self.assertEqual(self.trashed, [])
        with open(comb, "rb") as f:
            self.assertEqual(f.read(), was)

    def test_a_copy_that_cannot_take_its_place_puts_the_original_back(self):
        comb = self.interlaced()
        self.r.scan("picture", [comb])
        self.wait()
        real = os.rename

        def rename(a, b):
            if a.endswith(".vault-part"):
                raise OSError("share went away")
            return real(a, b)
        rep.os.rename = rename
        try:
            self.r.fix("picture", [comb])
            self.wait()
        finally:
            rep.os.rename = real
        self.assertEqual(len(self.r.P["errors"]), 1)
        self.assertTrue(os.path.exists(comb))
        self.assertTrue(rep.Repairer.known(self.r, comb, "picture"))

    def test_results_survive_a_restart_and_a_changed_file_is_looked_at_again(self):
        clean = self.p("clean.mp4")
        ff("-f", "lavfi", "-i", "testsrc2=s=320x240:r=30:d=6", "-c:v", "libx264", "-preset", "ultrafast", clean)
        self.r.scan("picture", [clean])
        self.wait()
        again = rep.Repairer(self.r.path, self.r.work, self.r.trash)
        self.assertIsNone(again.known(clean, "picture"))
        os.utime(clean, (1, 1))
        self.assertIs(again.known(clean, "picture", again._sig(clean)), False)

    def test_cut_off_and_wrongly_named_files(self):
        clean, ts = self.p("a.mp4"), self.p("b.mp4")
        ff("-f", "lavfi", "-i", "testsrc2=s=320x240:r=30:d=6", "-c:v", "libx264", "-movflags", "+faststart", clean)
        ff("-i", clean, "-c", "copy", "-f", "mpegts", ts)
        self.assertEqual(rep.check_sound(ts)["what"], "type")
        with open(clean, "r+b") as f:
            f.truncate(os.path.getsize(clean) // 2)
        self.assertEqual(rep.check_sound(clean)["what"], "damaged")


if __name__ == "__main__":
    unittest.main()
