"""Checks the finished films, not the plans. Prints PASS/FAIL per item and one final line; exit code 1 on failure."""
import csv
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import soundfile as sf

FPS, LIMIT = 30, 2  # frames; the brief allows a deviation of up to 2
results = []


def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}".rstrip())


def frames(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=160:90", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, 90, 160, 3).astype(np.int16)


def cuts(v):
    """A cut is one frame whose change stands far above the frames around it."""
    d = np.abs(np.diff(v, axis=0)).mean((1, 2, 3))
    return [i + 1 for i in range(len(d)) if d[i] > 5 and d[i] == d[max(0, i - 3):i + 4].max()
            and d[i] > 3 * np.median(np.r_[d[max(0, i - 6):i], d[i + 1:i + 7]])]


def streams(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,duration",
                        "-of", "json", path], capture_output=True, text=True, check=True)
    return {s["codec_type"]: s for s in json.loads(r.stdout)["streams"]}


T = json.loads(Path("timeline.json").read_text(encoding="utf-8"))
B = json.loads(Path("beats.json").read_text())
layers = json.loads(Path("text_layers.json").read_text(encoding="utf-8"))["layers"]
readme = Path("README.md").read_text(encoding="utf-8")
sources = list(csv.DictReader(open("sources.csv", encoding="utf-8-sig")))
beat_f = [round(b * FPS) for b in B["beats"]]
song = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", T["song"]],
                            capture_output=True, text=True, check=True).stdout)
with ThreadPoolExecutor(2) as pool:
    rough, final = pool.map(frames, ["rough.mp4", "final.mp4"])

for name, v in (("rough.mp4", rough), ("final.mp4", final)):
    s = streams(name)
    x = s["video"]
    check(f"{name} format", (x["codec_name"], x["width"], x["height"], x["r_frame_rate"]) == ("h264", 1280, 720, "30/1")
          and s["audio"]["codec_name"] == "aac", f"{x['width']}x{x['height']} {x['r_frame_rate']} {x['codec_name']}")
    check(f"{name} picture length = song length", abs(len(v) - song * FPS) <= LIMIT, f"{len(v)} frames, song {song * FPS:.0f}")
    found = cuts(v)
    if name == "final.mp4":  # a caption that appears or leaves is not a cut; the pictures alone are checked in rough.mp4
        words = {round(l[k] * FPS) for l in layers if l.get("kind") == "caption" for k in ("start", "end")}
        found = [c for c in found if min(abs(c - w) for w in words) > 1 or min(abs(c - b) for b in beat_f) <= LIMIT]
    off = [min(abs(c - b) for b in beat_f) for c in found]
    check(f"{name} every cut found is on a beat", found and max(off) <= LIMIT, f"{len(found)} cuts, worst {max(off, default=-1)} frames")
    planned = [round(s["start"] * FPS) for s in T["slots"][1:] if name == "rough.mp4" or s["transition"] == "cut"]
    lost = [p for p in planned if min((abs(p - c) for c in found), default=99) > LIMIT]
    check(f"{name} every planned cut is visible", not lost, f"{len(planned) - len(lost)}/{len(planned)} {lost or ''}")

check("length exactly 120 s, as the user asked", abs(song - 120) < .02, f"{song:.1f} s")
if not 30 <= song <= 60:
    print(f"NOTE  the course brief asks for 30-60 s; this film is {song:.1f} s")
special = [s for s in T["slots"] if s["transition"] != "cut"]
diff = np.abs(final - rough).mean((1, 2, 3))
at = [round(s["start"] * FPS) - round(s["transition_s"] * FPS) // 2 for s in special]
check("1-3 special transitions, visible", 1 <= len(special) <= 3 and all(diff[f] > 1 for f in at), f"{len(special)}")


def visible(layer):
    a, b = round(layer["start"] * FPS), round(layer["end"] * FPS)
    x, y, (w, h) = layer["x"] // 8, layer["y"] // 8, layer["size"]
    box = np.s_[(a + b) // 2, y:y + h // 8, x:x + w // 8]
    return np.abs(final[box] - rough[box]).mean() > 5


for kind, label, need in ((None, "layer", 1), ("title", "moving title", 1), ("caption", "captions", 10)):
    group = [l for l in layers if l.get("kind") == kind]
    check(f"{label} visible in final.mp4", len(group) >= need and all(map(visible, group)), f"{len(group)}")
music, track = (sf.read(T[k], dtype="float32")[0] for k in ("song", "audio"))
check("the sound is the song", len(music) == len(track) and np.abs(music - track).max() < .001)
S = json.loads(Path("song_structure.json").read_text())
starts = [x["start"] for x in T["slots"]]
late = max(abs(min(starts, key=lambda t: abs(t - x["start"])) - x["wanted"]) for x in S["sections"])
check("every part starts on the beat nearest to the user's table", late <= 30 / S["bpm"] + .01, f"worst {late:.2f} s, half a beat is {30 / S['bpm']:.2f} s")
srt = re.findall(r"-->.*\n(.+)", Path("lyrics.srt").read_text(encoding="utf-8"))
lyr = [l.strip() for l in Path("lyrics.txt").read_text(encoding="utf-8").splitlines() if l.strip() and l[0] != "["]
check("captions = lyrics", [s.strip("\u200f ") for s in srt] == lyr, f"{len(srt)} lines")
clips = sorted(p.name for p in Path("clips").glob("*.mp4"))
check("8+ clips, one row each in sources.csv", len(clips) >= 8 and clips == sorted(r["file"] for r in sources), f"{len(clips)} files")
check("every source row is complete", all(all(r.values()) for r in sources))
used = {Path(s["clip"]).name for s in T["slots"]}
check("8+ clips used in the film", len(used) >= 8, f"{len(used)}")
check("every clip has a credit in README.md", all(r["url"] in readme and r["author"] in readme for r in sources))
check("no TODO left in README.md", "TODO" not in readme)
print(f"{'READY' if all(results) else 'NOT READY'}: {sum(results)}/{len(results)} passed")
sys.exit(not all(results))
