"""Reads the index (moov box) of an .mp4 / .m4v / .mov: how many frames each track has, how long
they last and where they lie. A few MB per movie, so a whole library is checked in minutes, where
decoding it would take days. Nothing here writes."""
import os
import struct

MAX_MOOV = 256 << 20


class BadIndex(Exception):
    """The index itself is broken or missing."""


class OtherType(BadIndex):
    """Not an mp4 inside, whatever the name says; .kind is "MPEG-TS", "Matroska" or ""."""
    def __init__(self, kind):
        BadIndex.__init__(self, "not an mp4 file inside" + (" but %s" % kind if kind else ""))
        self.kind = kind


def _boxes(buf, pos, end):
    while pos + 8 <= end:
        size, kind = struct.unpack_from(">I4s", buf, pos)
        head = 8
        if size == 1 and pos + 16 <= end:
            size, head = struct.unpack_from(">Q", buf, pos + 8)[0], 16
        elif size == 0:
            size = end - pos
        if size < head or pos + size > end:
            raise BadIndex("a box in the index has an impossible size")
        yield kind, pos + head, pos + size
        pos += size


def _find(buf, pos, end, *path):
    for want in path:
        for kind, a, b in _boxes(buf, pos, end):
            if kind == want:
                pos, end = a, b
                break
        else:
            return None
    return pos, end


def read_moov(path):
    size = os.path.getsize(path)
    moov = None
    with open(path, "rb") as f:
        pos = 0
        while pos + 8 <= size:
            f.seek(pos)
            h = f.read(16)
            n, kind = struct.unpack(">I4s", h[:8])
            head = 8
            if n == 1:
                n, head = struct.unpack(">Q", h[8:16])[0], 16
            elif n == 0:
                n = size - pos
            if pos == 0 and not kind.isalnum() and not kind.strip().isalnum():
                raise OtherType("Matroska" if h[:4] == b"\x1a\x45\xdf\xa3" else "MPEG-TS" if h[:1] == b"G" else "")
            if n < head:
                raise BadIndex("the file's structure is broken")
            if kind == b"moov":
                if n > MAX_MOOV or pos + n > size:
                    raise BadIndex("the index is cut off")
                f.seek(pos + head)
                moov = f.read(n - head)
            if pos == 0 and kind not in (b"ftyp", b"free", b"skip", b"wide", b"mdat", b"moov", b"pnot", b"uuid"):
                raise OtherType("Matroska" if h[:4] == b"\x1a\x45\xdf\xa3" else "MPEG-TS" if h[:1] == b"G" else "")
            if pos + n > size and (kind == b"mdat" or moov is None):
                raise BadIndex("the file is cut off (%d MB missing)" % ((pos + n - size) >> 20))
            if moov is not None and kind == b"mdat":
                break
            pos += n
    if moov is not None:
        return moov
    raise BadIndex("the file has no index")


def _table(buf, at, end, fmt, n):
    size = struct.calcsize(">" + fmt)
    if at + n * size > end:
        raise BadIndex("a table in the index is cut off")
    return struct.iter_unpack(">" + fmt, buf[at:at + n * size])


def _track(buf, a, b):
    hd = _find(buf, a, b, b"mdia", b"hdlr")
    md = _find(buf, a, b, b"mdia", b"mdhd")
    st = _find(buf, a, b, b"mdia", b"minf", b"stbl")
    if not (hd and md and st):
        return None
    t = {"kind": bytes(buf[hd[0] + 8:hd[0] + 12]).decode("latin-1"),
         "scale": struct.unpack_from(">I", buf, md[0] + (20 if buf[md[0]] == 1 else 12))[0]}
    if t["kind"] not in ("vide", "soun") or not t["scale"]:
        return None
    box = {k: (x, y) for k, x, y in _boxes(buf, *st)}
    if b"stsd" not in box or b"stts" not in box:
        return None
    x, y = box[b"stsd"]
    t["formats"] = [k.decode("latin-1") for k, _, _ in _boxes(buf, x + 8, y)]
    if t["kind"] == "soun" and x + 8 + 36 <= y:
        t["rate"] = struct.unpack_from(">I", buf, x + 8 + 32)[0] >> 16
    x, y = box[b"stts"]
    t["stts"] = list(_table(buf, x + 8, y, "II", struct.unpack_from(">I", buf, x + 4)[0]))
    t["frames"] = sum(n for n, _ in t["stts"])
    t["length"] = sum(n * d for n, d in t["stts"]) / t["scale"]
    t["start"] = _start(buf, a, b, t["scale"])
    t["_box"] = box
    return t


def _start(buf, a, b, scale):
    """Seconds the track starts late (an empty edit) or skips at its start (negative)."""
    e = _find(buf, a, b, b"edts", b"elst")
    if not e:
        return 0.0
    v, n = buf[e[0]], struct.unpack_from(">I", buf, e[0] + 4)[0]
    late, skip = 0, 0
    for dur, media, _r in _table(buf, e[0] + 8, e[1], "QqI" if v == 1 else "IiI", min(n, 4)):
        if media == -1:
            late += dur
        else:
            skip = media
            break
    return late / _movie_scale(buf) - skip / scale


def _movie_scale(buf):
    m = _find(buf, 0, len(buf), b"mvhd")
    return (struct.unpack_from(">I", buf, m[0] + (20 if buf[m[0]] == 1 else 12))[0] if m else 0) or 1000


def tracks(path):
    """{"video": track or None, "audio": track or None}; the first of each, as players pick them."""
    buf = read_moov(path)
    out = {"video": None, "audio": None}
    size = os.path.getsize(path)
    if _find(buf, 0, len(buf), b"mvex"):
        return dict(out, fragmented=True)           # frames are listed elsewhere: nothing to say
    for kind, a, b in _boxes(buf, 0, len(buf)):
        if kind != b"trak":
            continue
        t = _track(buf, a, b)
        if not t:
            continue
        k = "video" if t["kind"] == "vide" else "audio"
        if out[k] is None and not (k == "video" and t["formats"] in (["jpeg"], ["png "])):
            t["damage"] = _damage(buf, t.pop("_box"), t, size)
            out[k] = t
    return out


def _damage(buf, box, t, size):
    """What is wrong with where the frames lie: positions outside the file, frames of absurd size."""
    if b"stsz" in box:
        x, y = box[b"stsz"]
        same, n = struct.unpack_from(">II", buf, x + 4)
        if n != t["frames"]:
            return "the index lists %d frames in one place and %d in another" % (t["frames"], n)
        if not same:
            top = 4 << 20 if t["kind"] == "soun" else 64 << 20
            bad = sum(1 for (s,) in _table(buf, x + 12, y, "I", n) if s > top)
            if bad:
                return "%d frames with an impossible size" % bad
    for name, fmt in ((b"stco", "I"), (b"co64", "Q")):
        if name in box:
            x, y = box[name]
            pos = [p for (p,) in _table(buf, x + 8, y, fmt, struct.unpack_from(">I", buf, x + 4)[0])]
            out = sum(1 for p in pos if p >= size)
            if out:
                return "%d of %d blocks lie behind the end of the file" % (out, len(pos))
            back = sum(1 for p, q in zip(pos, pos[1:]) if q <= p)
            if back:
                return "%d of %d blocks are out of order" % (back, len(pos))
    return ""
