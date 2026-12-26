"""Settings -> Repair: find movies with a known fault in the file, and fix them.

Two checks:

  picture  Interlaced picture: every frame holds two moments, on the odd and the even lines, so
           anything that moves has comb-like stripes. Files like that usually claim to be progressive,
           so no player helps. Found by looking at a few short pieces of the movie (ffmpeg's idet).
           The fix gives each half its own frame (bwdif, twice the frame rate), which needs a new
           encode of the picture; the sound is copied.

  sound    Sound out of step: a seller joined recordings whose sound was made at different rates
           (44.1 and 48 kHz) and the file labels all of it with the first one's. From the join on the
           sound is missing for minutes, then too slow and too low, and drifts away from the picture.
           Found from the file's index alone (mp4index.py), without decoding anything. The fix decodes
           each stretch at its real rate; the picture is copied bit for bit.
           The same read finds files that are cut off or have a damaged index: reported, not fixed.

A fix never touches the original until the new file is finished and checked. Then the original moves to
the trash folder and the new file takes its name, so markers, subtitles and ratings stay with it.
"""
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import mp4index

KINDS = ("sound", "picture")
FMT = 1                    # bump when a check changes: everything is looked at again
MP4 = (".mp4", ".m4v", ".mov")
JUMP = 0.5                 # one audio frame "lasting" longer than this is a hole in the timestamps
OTHER_RATE = {44100: 48000, 48000: 44100, 22050: 24000, 24000: 22050}   # the pairs AAC decodes alike


# --------------------------------------------------------------------- sound
def _stretches(audio):
    """[(frames, hole after them in seconds)] and the normal length of one frame, in seconds."""
    if not audio["stts"]:
        return [], 0.0
    lengths = {}
    for n, d in audio["stts"]:
        lengths[d] = lengths.get(d, 0) + n
    usual = max(lengths, key=lengths.get)
    scale, out, run = audio["scale"], [], 0
    for n, d in audio["stts"]:
        if d / scale > JUMP and d > 4 * usual:
            for _ in range(n):
                out.append((run + 1, (d - usual) / scale))
                run = 0
        else:
            run += n
    out.append((run, 0.0))
    if len(out) > 1 and out[-1][0] == 0:           # a hole after the last frame: nobody hears it
        out[-2:] = [(out[-2][0], 0.0)]
    return out, usual / scale


def judge_sound(tracks):
    """None (fine) or {"what", "text", "fix", ...} from mp4index.tracks()."""
    v, a = tracks.get("video"), tracks.get("audio")
    if tracks.get("fragmented") or not v:
        return None
    for t, name in ((v, "picture"), (a, "sound")):
        if t and t.get("damage"):
            return {"what": "damaged", "fix": False, "text": "Damaged index (%s): %s" % (name, t["damage"])}
    if not a or not a["frames"] or a["length"] < 60 or v["length"] < 60:
        return None
    runs, frame = _stretches(a)
    rate = a.get("rate") or 0
    other = OTHER_RATE.get(rate)
    target = v["length"]
    slack = max(1.0, 0.0004 * target)
    if len(runs) > 1:
        holes = sum(h for _, h in runs)
        if holes < 3:
            return None
        at = runs[0][0] * frame
        if other and len(runs) <= 6:
            # which stretch was really recorded at the other rate? The right answer fills the picture
            # exactly, with no hole left over.
            best = []
            for pick in itertools.product((rate, other), repeat=len(runs)):
                total = sum(n * frame * rate / r for (n, _), r in zip(runs, pick))
                best.append((abs(total - target), pick))
            best.sort()
            # the join's timestamps were worked out with the wrong rate, so the hole's length follows
            # from the first stretch's (true to 0.1 s in all 55 cases of a 4,400 file library)
            lawful = len(runs) == 2 and abs(runs[0][1] - at * (other / float(rate) - 1)) < 1.5
            if best[0][0] <= slack and best[0][1] != (rate,) * len(runs) and (lawful or best[1][0] > 2 * slack):
                return {"what": "rate", "fix": True, "at": round(at, 1), "hole": round(runs[0][1], 1),
                        "pieces": [[n, r] for (n, _), r in zip(runs, best[0][1])],
                        "text": "Joined from recordings with different sound (%s): silent for %s at %s, then "
                                "slowly out of step" % (_khz(best[0][1]), _span(runs[0][1]), _clock(at))}
        if abs(a["length"] - target) <= max(5.0, slack) and holes < 0.02 * target:
            return {"what": "hole", "fix": True, "at": round(at, 1), "hole": round(holes, 1),
                    "text": "The sound has a hole of %s at %s; some players stop there or lose step"
                            % (_span(holes), _clock(at))}
        return {"what": "unclear", "fix": False, "at": round(at, 1),
                "text": "The sound jumps %s at %s; joined from recordings in a way Vault can't work out"
                        % (_span(runs[0][1]), _clock(at))}
    if other:
        # one recording, all of it labelled wrong
        real = a["length"] * rate / other
        if abs(real - target) <= slack and abs(a["length"] - target) > 0.05 * target:
            return {"what": "rate", "fix": True, "at": 0.0, "hole": 0.0, "pieces": [[runs[0][0], other]],
                    "text": "The sound is labelled %s but was recorded at %s: out of step from the start"
                            % (_khz((rate,)), _khz((other,)))}
    over = a["length"] - target
    if over > max(20.0, 0.01 * target):
        return {"what": "unclear", "fix": False,
                "text": "The sound runs %s longer than the picture" % _span(over)}
    return None


def _khz(rates):
    seen = list(dict.fromkeys(rates))
    return " and ".join("%g kHz" % (r / 1000.0) for r in seen)


def _clock(s):
    s = int(s)
    return "%d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60)


def _span(s):
    return "%d:%02d min" % (int(s) // 60, int(s) % 60) if s >= 60 else "%d s" % round(s)


def check_sound(path):
    if not path.lower().endswith(MP4):
        return None
    try:
        return judge_sound(mp4index.tracks(path))
    except mp4index.OtherType as e:
        if e.kind == "Matroska":                 # browsers look inside and play it all the same
            return None
        return {"what": "type", "fix": False, "text": "Named %s but it is %s inside; most browsers can't play it" % (
            os.path.splitext(path)[1], e.kind or "something else")}
    except mp4index.BadIndex as e:
        return {"what": "damaged", "fix": False, "text": "Damaged file: %s" % e}


def sound_filter(pieces, frame_samples, out_rate=48000, start=0.0, decoded=44100):
    """The filter graph that plays each stretch at its real rate. Timestamps are thrown away first:
    they are what is wrong. frame_samples: decoded samples per audio frame. start: how much later
    than the picture the sound begins (negative: how much of its beginning isn't played)."""
    n, parts, at = len(pieces), [], 0
    skip = int(round(max(0.0, -start) * decoded))
    head = "[1:a:0]asetpts=N/SR/TB"
    if n > 1:
        head += ",asplit=%d%s" % (n, "".join("[s%d]" % i for i in range(n)))
    else:
        head += "[s0]"
    for i, (frames, rate) in enumerate(pieces):
        a, b = int(round(at * frame_samples)), int(round((at + frames) * frame_samples))
        cut = "atrim=start_sample=%d" % (a or skip) + (":end_sample=%d" % b if i < n - 1 else "")
        parts.append("[s%d]%s,asetpts=N/SR/TB,asetrate=%d,aresample=%d[p%d]" % (i, cut, rate, out_rate, i))
        at += frames
    late = ",adelay=%d:all=1" % round(start * 1000) if start > 0.03 else ""
    join = "%sconcat=n=%d:v=0:a=1%s[a]" % ("".join("[p%d]" % i for i in range(n)), n, late)
    return ";".join([head] + parts + [join])


# --------------------------------------------------------------------- subtitles
_STAMP = re.compile(r"(\d+):(\d\d):(\d\d)[,.](\d{3})\s*-->\s*(\d+):(\d\d):(\d\d)[,.](\d{3})")


def retime(text, found, frame):
    """Subtitles made from the broken sound, moved to where the repaired sound says the lines.
    Works for both kinds: written along the file's timestamps (hole and all), or with the hole
    closed up, which older versions of Vault did."""
    marks = [(_sec(m.groups()[:4]), _sec(m.groups()[4:])) for m in _STAMP.finditer(text)]
    if found.get("what") != "rate" or not marks:
        return text
    join = found["at"]
    kept = not any(join + 3 < s < join + found["hole"] - 3 for s, _ in marks) if found["hole"] else False
    # broken time -> real time, stretch by stretch
    steps, old, new = [], 0.0, 0.0
    label = found["label"]
    holes = found.get("holes") or [found["hole"]] + [0.0] * len(found["pieces"])
    for (frames, rate), hole in zip(found["pieces"], holes):
        length = frames * frame
        steps.append((old, old + length, new, label / float(rate)))
        old += length + (hole if kept else 0.0)
        new += length * label / float(rate)

    def move(t):
        for a, b, n, k in steps:
            if t <= b:
                return n + max(0.0, t - a) * k
        a, b, n, k = steps[-1]
        return n + (t - a) * k

    def put(m):
        s, e = _sec(m.groups()[:4]), _sec(m.groups()[4:])
        return "%s --> %s" % (_srt(move(s)), _srt(move(e)))
    return _STAMP.sub(put, text)


def _sec(g):
    return int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000.0


def _srt(t):
    ms = int(round(t * 1000))
    return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


# --------------------------------------------------------------------- picture
_IDET = re.compile(r"Multi frame detection:\s*TFF:\s*(\d+)\s*BFF:\s*(\d+)\s*Progressive:\s*(\d+)")


def judge_points(points):
    """points: [(tff, bff, progressive)] of each piece looked at -> "tff" | "bff" | "part" | "" """
    order = {"tff": 0, "bff": 0}
    seen = 0
    for tff, bff, prog in points:
        known = tff + bff + prog
        if known < 12:
            continue                                 # black or a still: says nothing
        seen += 1
        if max(tff, bff) >= 0.4 * known and max(tff, bff) >= 10 and min(tff, bff) <= 0.1 * max(tff, bff):
            order["tff" if tff > bff else "bff"] += 1
    top = max(order, key=order.get)
    if not order[top] or min(order.values()):    # now one order, now the other: a fine pattern, not fields
        return ""
    return top if order[top] >= 0.6 * seen else "part"


class Cancelled(Exception):
    pass


class Repairer:
    """The checks' results, and one background job at a time: a scan or a list of fixes."""

    def __init__(self, state_path, work_dir, trash, on_fixed=None, ffmpeg="ffmpeg", ffprobe="ffprobe", log=None):
        self.path, self.work = state_path, work_dir
        self.trash = trash                    # serve._to_trash
        self.on_fixed = on_fixed or (lambda path: None)
        self.ffmpeg, self.ffprobe = ffmpeg, ffprobe
        self.log = log or (lambda m: None)
        self.hold = lambda: False             # True while a video is streaming: a scan waits
        self.P = {"running": False, "mode": "", "kind": "", "done": 0, "total": 0, "now": "", "line": "",
                  "pct": 0, "errors": []}
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._proc = set()
        self._seen = self._load()

    # ---------------------------------------------------------------- results
    def _load(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                d = json.load(f)
            return d["files"] if d.get("fmt") == FMT else {}
        except (OSError, ValueError, KeyError):
            return {}

    def _save(self):
        with self._lock:
            data = json.dumps({"fmt": FMT, "files": self._seen}, ensure_ascii=False)
        try:
            with open(self.path + ".tmp", "w", encoding="utf-8") as f:
                f.write(data)
            os.replace(self.path + ".tmp", self.path)
        except OSError as e:
            self.log("could not save the results: %s" % e)

    @staticmethod
    def _sig(path):
        st = os.stat(path)
        return [st.st_size, int(st.st_mtime)]

    def known(self, path, kind, sig=None):
        """The stored result: a dict (a fault), None (fine), or False (not looked at / file changed)."""
        e = self._seen.get(path)
        if not e or kind not in e or (sig is not None and e.get("sig") != sig):
            return False
        return e[kind]

    def _note(self, path, sig, kind, found):
        with self._lock:
            e = self._seen.get(path)
            if not e or e.get("sig") != sig:
                e = self._seen[path] = {"sig": sig}
            e[kind] = found

    def findings(self, paths):
        """{kind: {"checked": n, "found": [{path, ...}]}} over the library's current files."""
        out = {k: {"checked": 0, "found": []} for k in KINDS}
        for p in paths:
            for k in KINDS:
                r = self.known(p, k)
                if r is False:
                    continue
                out[k]["checked"] += 1
                if r:
                    out[k]["found"].append(dict(r, path=p))
        return out

    # ---------------------------------------------------------------- jobs
    def _start(self, mode, kind, target, args):
        with self._lock:
            if self.P["running"]:
                return False
            self.P.update(running=True, mode=mode, kind=kind, done=0, total=0, now="", pct=0,
                          line="Starting…", errors=[])
            self._stop.clear()
        threading.Thread(target=self._guard, args=(target,) + args, name="repair", daemon=True).start()
        return True

    def _guard(self, target, *args):
        awake = None
        if sys.platform == "darwin" and shutil.which("caffeinate"):
            try:                                       # a Mac doesn't fall asleep halfway
                awake = subprocess.Popen(["caffeinate", "-i", "-w", str(os.getpid())])
            except OSError:
                pass
        try:
            target(*args)
        except Cancelled:
            self.P["line"] = "Stopped."
        except Exception as e:
            self.log("repair: %s" % e)
            self.P["line"] = "Failed: %s" % e
        finally:
            if awake:
                awake.terminate()
                awake.wait()
            self._save()
            self.P.update(running=False, now="", pct=0)

    def scan(self, kind, paths, again=False):
        return self._start("scan", kind, self._scan, (kind, list(paths), again))

    def fix(self, kind, paths):
        return self._start("fix", kind, self._fix_all, (kind, list(paths)))

    def stop(self):
        self._stop.set()
        for p in list(self._proc):
            try:
                p.kill()
            except OSError:
                pass

    def _scan(self, kind, paths, again):
        check = check_sound if kind == "sound" else self.check_picture
        self.P.update(total=len(paths), line="")
        lock, t_save = threading.Lock(), [time.time()]
        count = {"found": 0, "failed": 0}

        def one(path):
            if self._stop.is_set():
                return
            while self.hold() and kind == "picture" and not self._stop.is_set():
                self.P["now"] = "waiting while you watch"
                time.sleep(3)
            try:
                sig = self._sig(path)
                r = False if again else self.known(path, kind, sig)
                if r is False:
                    self.P["now"] = os.path.basename(path)
                    r = check(path)
                    self._note(path, sig, kind, r)
                count["found"] += bool(r)
            except Cancelled:
                return
            except Exception as e:
                count["failed"] += 1
                if len(self.P["errors"]) < 50:
                    self.P["errors"].append("%s: %s" % (os.path.basename(path), e))
            with lock:
                self.P["done"] += 1
                self.P["found"] = count["found"]
                due = time.time() - t_save[0] > 20
                if due:
                    t_save[0] = time.time()
            if due:
                self._save()
        with ThreadPoolExecutor(4 if kind == "sound" else 3) as ex:
            list(ex.map(one, paths))
        if self._stop.is_set():
            self.P["line"] = "Stopped after %d of %d. The next scan carries on from here." % (
                self.P["done"], len(paths))
            return
        self.P["line"] = "Checked %d files: %s%s." % (
            len(paths), "%d with a fault" % count["found"] if count["found"] else "nothing wrong",
            ", %d could not be read" % count["failed"] if count["failed"] else "")

    def _run(self, cmd, timeout=None, seconds=0):
        """Run ffmpeg; with seconds, follow its progress. Returns stderr; raises on failure."""
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE if seconds else subprocess.DEVNULL,
                             stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
        self._proc.add(p)
        err = []
        reader = threading.Thread(target=lambda: err.append(p.stderr.read()), daemon=True)
        reader.start()
        try:
            if seconds:
                for line in p.stdout:
                    m = re.match(rb"out_time_us=(\d+)", line)
                    if m:
                        self.P["pct"] = min(99, int(int(m.group(1)) / 10000.0 / seconds))
            p.wait(timeout)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
            raise RuntimeError("took too long")
        finally:
            self._proc.discard(p)
        reader.join(10)
        for pipe in (p.stdout, p.stderr):
            if pipe:
                pipe.close()
        text = (err[0] if err else b"").decode("utf-8", "replace")
        if self._stop.is_set():
            raise Cancelled()
        if p.returncode:
            raise RuntimeError(text.strip().splitlines()[-1] if text.strip() else "ffmpeg failed")
        return text

    # ---------------------------------------------------------------- picture
    def _probe(self, path):
        r = subprocess.run([self.ffprobe, "-v", "error", "-show_entries",
                            "stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate,pix_fmt:"
                            "stream_disposition=attached_pic:format=duration", "-of", "json", path],
                           capture_output=True, timeout=120)
        d = json.loads(r.stdout.decode("utf-8", "replace") or "{}")
        v = next((s for s in d.get("streams") or [] if s.get("codec_type") == "video"
                  and not (s.get("disposition") or {}).get("attached_pic")), None)
        a = next((s for s in d.get("streams") or [] if s.get("codec_type") == "audio"), None)
        try:
            dur = float((d.get("format") or {}).get("duration") or 0)
        except ValueError:
            dur = 0.0
        return dur, v, a

    def _look(self, path, t):
        text = self._run([self.ffmpeg, "-hide_banner", "-nostdin", "-ss", "%.2f" % t, "-i", path, "-an", "-sn",
                          "-map", "0:V:0", "-frames:v", "45", "-vf", "idet", "-f", "null", "-"], timeout=120)
        m = _IDET.findall(text)
        return max((tuple(map(int, x)) for x in m), key=sum) if m else (0, 0, 0)

    def look_at(self, path, dur):
        """A few short pieces; more of them only when the first ones look interlaced."""
        spots = [0.2, 0.5, 0.8]
        points = [self._look(path, dur * x) for x in spots]
        if not judge_points(points):
            return "", points
        points += [self._look(path, dur * x) for x in (0.07, 0.14, 0.27, 0.35, 0.43, 0.58, 0.66, 0.73, 0.9)]
        return judge_points(points), points

    def check_picture(self, path):
        dur, v, _a = self._probe(path)
        if not v or not dur:
            raise RuntimeError("no picture could be read")
        kind, points = self.look_at(path, dur)
        if not kind:
            return None
        if kind == "part":
            return {"what": "part", "fix": False,
                    "text": "Interlaced in some places only (often a film copied from TV): left alone"}
        ok = path.lower().endswith(MP4 + (".mkv",))
        return {"what": "interlaced", "fix": ok, "order": kind, "size": "%s×%s" % (v.get("width"), v.get("height")),
                "text": "Interlaced picture, %s×%s%s" % (v.get("width"), v.get("height"),
                                                        "" if ok else " (this file type can't be rewritten)")}

    def _encoder(self):
        r = subprocess.run([self.ffmpeg, "-hide_banner", "-encoders"], capture_output=True, timeout=30)
        have = r.stdout.decode("utf-8", "replace")
        for name, args in (("libx264", ["-preset", "slow", "-crf", "18"]),
                           ("h264_videotoolbox", ["-q:v", "70"]),
                           ("h264_nvenc", ["-preset", "p6", "-rc", "vbr", "-cq", "19", "-b:v", "0"])):
            if " %s " % name in have:
                return ["-c:v", name] + args
        raise RuntimeError("this ffmpeg can't write H.264 video")

    # ---------------------------------------------------------------- fixing
    def _fix_all(self, kind, paths):
        self.P.update(total=len(paths), line="")
        good = 0
        for path in paths:
            if self._stop.is_set():
                raise Cancelled()
            self.P.update(now=os.path.basename(path), pct=0)
            try:
                self.fix_one(kind, path)
                good += 1
            except Cancelled:
                raise
            except Exception as e:
                self.log("repair %s: %s" % (os.path.basename(path), e))
                self.P["errors"].append("%s: %s" % (os.path.basename(path), e))
            self.P["done"] += 1
        self.P["line"] = "%d of %d repaired. The originals are in the trash folder." % (good, len(paths))

    def fix_one(self, kind, path):
        sig = self._sig(path)
        found = check_sound(path) if kind == "sound" else (self.known(path, kind, sig) or self.check_picture(path))
        if not found:
            self._note(path, sig, kind, None)
            raise RuntimeError("nothing wrong with this file any more")
        if not found.get("fix"):
            raise RuntimeError("this fault can't be fixed automatically")
        os.makedirs(self.work, exist_ok=True)
        ext = os.path.splitext(path)[1]
        new = os.path.join(self.work, "repair" + ext.lower())
        need = sig[0] * (5 if kind == "picture" else 1.1) + (1 << 30)
        if shutil.disk_usage(self.work).free < need:
            raise RuntimeError("needs %d GB of free space for the working copy" % (need / 1e9 + 1))
        try:
            subs = self._build_sound(path, new, found) if kind == "sound" else self._build_picture(path, new, found)
            if self._sig(path) != sig:
                raise RuntimeError("the file changed in the meantime")
            self._swap(path, new, sig, subs)
        finally:
            try:
                os.remove(new)
            except OSError:
                pass
        with self._lock:
            old = self._seen.pop(path, {})
        for k in KINDS:                     # the other check's answer still holds for the new file
            if k == kind:
                self._note(path, self._sig(path), k, None)
            elif k in old:
                self._note(path, self._sig(path), k, old[k])
        self._save()
        self.on_fixed(path)

    def _build_picture(self, path, new, found):
        dur, v, a = self._probe(path)
        n, _, d = (v.get("avg_frame_rate") or "30/1").partition("/")
        fps = float(n) / float(d or 1) if float(d or 1) else 30.0
        mode = "send_field" if fps < 31 else "send_frame"
        self.P["line"] = "Rewriting the picture"
        self._run([self.ffmpeg, "-hide_banner", "-nostdin", "-v", "error", "-y", "-progress", "-", "-i", path,
                   "-map", "0:V:0", "-map", "0:a?", "-vf",
                   "bwdif=mode=%s:parity=%s:deint=all" % (mode, found["order"])] + self._encoder() +
                  ["-g", "120", "-pix_fmt", "yuv420p", "-c:a", "copy"] +
                  (["-movflags", "+faststart"] if path.lower().endswith(MP4) else []) + [new], seconds=dur)
        self.P["line"] = "Checking the new file"
        got, nv, na = self._probe(new)
        if abs(got - dur) > 1.5 or not nv or bool(a) != bool(na):
            raise RuntimeError("the new file isn't complete (%s instead of %s)" % (_clock(got), _clock(dur)))
        if self.look_at(new, got)[0]:
            raise RuntimeError("the stripes are still there")
        return {}

    def _build_sound(self, path, new, found):
        was = mp4index.tracks(path)
        v, a = was["video"], was["audio"]
        runs, frame = _stretches(a)
        _dur, _v, probe = self._probe(path)
        decoded = int(probe["sample_rate"])
        self.P["line"] = "Rewriting the sound"
        if found["what"] == "hole":
            graph = "[1:a:0]aresample=async=1:first_pts=0[a]"
            edits = []
        else:
            graph = sound_filter(found["pieces"], frame * decoded, start=a["start"], decoded=decoded)
            edits = ["-ignore_editlist", "1"]        # it was worked out from the wrong lengths too
        self._run([self.ffmpeg, "-hide_banner", "-nostdin", "-v", "error", "-y", "-progress", "-", "-i", path,
                   "-vn"] + edits + ["-i", path, "-filter_complex", graph, "-map", "0:V:0", "-map", "[a]", "-c:v", "copy",
                   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", new], seconds=v["length"])
        self.P["line"] = "Checking the new file"
        now = mp4index.tracks(new)
        nv, na = now["video"], now["audio"]
        if not nv or not na or nv["frames"] != v["frames"] or nv["damage"] or na["damage"]:
            raise RuntimeError("the new file isn't complete")
        if abs(na["length"] - nv["length"]) > max(5.0 if found["what"] == "hole" else 1.5, 0.0005 * nv["length"]):
            raise RuntimeError("the new sound is %.1f s off the picture" % (na["length"] - nv["length"]))
        subs = {}
        if found["what"] == "rate":
            facts = dict(found, label=a["rate"], holes=[h for _, h in runs])
            stem = os.path.splitext(path)[0]
            for end in (".ja.srt", ".en.srt"):
                try:
                    with open(stem + end, encoding="utf-8-sig") as f:
                        text = f.read()
                except (OSError, UnicodeDecodeError):
                    continue
                moved = retime(text, facts, frame)
                if moved != text:
                    subs[stem + end] = moved
        return subs

    def _swap(self, path, new, sig, subs):
        """The new file goes next to the old one under a name nothing scans, then the two change
        places. The original is only moved, never overwritten."""
        self.P.update(line="Putting it in place", pct=0)
        part = path + ".vault-part"
        size = os.path.getsize(new)
        if shutil.disk_usage(os.path.dirname(path)).free < size + (1 << 28):
            raise RuntimeError("not enough free space in the library")
        try:
            with open(new, "rb") as src, open(part, "wb") as dst:
                done = 0
                while True:
                    if self._stop.is_set():
                        raise Cancelled()
                    b = src.read(8 << 20)
                    if not b:
                        break
                    dst.write(b)
                    done += len(b)
                    self.P["pct"] = min(99, int(done * 100 / size))
            if os.path.getsize(part) != size:
                raise RuntimeError("the copy into the library isn't complete")
            os.utime(part, (sig[1], sig[1]))          # keeps its place in "recently added"
            moved, err = self.trash([path])
            if err:
                raise RuntimeError(err)
            try:
                os.rename(part, path)
            except OSError:
                if moved and not os.path.exists(path):
                    os.rename(moved[0], path)         # put the original back
                raise
        finally:
            if os.path.exists(part):
                try:
                    os.remove(part)
                except OSError:
                    pass
        for srt, text in subs.items():
            try:
                keep = os.path.join(os.path.dirname(moved[0]), os.path.basename(srt))
                if os.path.exists(keep):
                    keep = os.path.join(os.path.dirname(keep), time.strftime("%Y%m%d-%H%M%S-") + os.path.basename(srt))
                shutil.copyfile(srt, keep)
                with open(srt, "w", encoding="utf-8") as f:
                    f.write(text)
            except OSError as e:
                self.P["errors"].append("%s: %s" % (os.path.basename(srt), e))
