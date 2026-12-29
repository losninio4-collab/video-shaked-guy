"""timeline.json -> rough.mp4 (cuts only); + text_layers.json -> final.mp4 (transition and layers).
Also artifacts/timeline.png and artifacts/layers.png. The song is the only sound.

`uv run scripts/build.py [N]`: N builds only the first N slots into build/test.mp4.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import soundfile as sf

T = json.loads(Path("timeline.json").read_text(encoding="utf-8"))
FPS, (W, H) = T["fps"], T["size"]
beats = json.loads(Path(T["beats"]).read_text())["beats"]
allowed = {0} | {round(b * FPS) for b in beats} | {round(T["duration"] * FPS)}
n = int(sys.argv[1]) if len(sys.argv) > 1 else None
slots = T["slots"][:n]


def probe(path, entry, *extra):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", *extra, "-show_entries", entry,
                        "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return r.stdout.strip().strip(",")


length = {c: int(probe(c, "stream=nb_frames")) for c in {s["clip"] for s in slots}}
args, filters, dissolves, prev = [], [], [], 0
for i, s in enumerate(slots):
    a, b = round(s["start"] * FPS), round(s["end"] * FPS)  # frames counted from the song start
    first = round(s["clip_in"] * FPS)
    if a != prev or b <= a:
        sys.exit(f"slot {s['id']}: gap or overlap at frame {a}, expected {prev}")
    if a not in allowed or b not in allowed:
        sys.exit(f"slot {s['id']}: not on a beat")
    if s["transition"] not in ("cut", "dissolve"):
        sys.exit(f"slot {s['id']}: unknown transition {s['transition']}")
    if first + b - a > length[s["clip"]]:
        sys.exit(f"slot {s['id']}: {s['clip']} too short, needs {first + b - a} frames, has {length[s['clip']]}")
    prev = b
    z, (fx, fy) = s.get("zoom", 1), s.get("focus", [0.5, 0.5])
    args += ["-i", s["clip"]]
    look = (("reverse," if s.get("reverse") else "") + f"setpts=PTS-STARTPTS,crop=iw/{z}:ih/{z}:(iw-ow)*{fx}:(ih-oh)*{fy},"
            f"scale={W}:{H}:flags=lanczos,setsar=1")
    if s.get("push"):  # a slow move in, from 1 to push
        g = f"(1+{s['push'] - 1:.4f}*n/{b - a})"
        look += f",scale=w='2*trunc({W}*{g}/2)':h='2*trunc({H}*{g}/2)':eval=frame:flags=bicubic,crop={W}:{H}"
    filters.append(f"[{i}:v]trim=start_frame={first}:end_frame={first + b - a},{look}[v{i}]")
    if s["transition"] == "dissolve":
        # Extra material: the frames just before clip_in fade in over the end of the previous slot,
        # so the new picture is complete exactly on the beat and no time is lost.
        d = round(s["transition_s"] * FPS)
        if i == 0 or s.get("reverse") or d > first or a - d not in allowed:
            sys.exit(f"slot {s['id']}: dissolve needs {d} spare frames before clip_in and a start on a beat")
        dissolves.append((len(args) // 2, s["clip"], first, d, a, look))
graph = ";".join(filters) + ";" + "".join(f"[v{i}]" for i in range(len(slots))) + f"concat=n={len(slots)}:v=1:a=0"


def render(out, inputs, graph):
    """The last input is the song. Returns the number of frames really in the file."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-i", T.get("audio", T["song"]), "-filter_complex", graph,
                    "-map", "[v]", "-map", f"{inputs.count('-i')}:a", "-t", str(prev / FPS), "-r", str(FPS),
                    "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    return int(probe(out, "stream=nb_read_frames", "-count_frames"))


out = "build/test.mp4" if n else "rough.mp4"
pool = ThreadPoolExecutor(2)  # both films are rendered at the same time
first_film = pool.submit(render, out, args, graph + "[v]")

if not n:
    layers = json.loads(Path("text_layers.json").read_text(encoding="utf-8"))["layers"]
    inputs, full, k = list(args), graph + "[m0]", 0
    for _, clip, first, d, a, look in dissolves:
        x = inputs.count("-i")
        inputs += ["-i", clip]
        full += (f";[{x}:v]trim=start_frame={first - d}:end_frame={first},{look},format=yuva420p,"
                 f"fade=in:0:{d}:alpha=1,setpts=PTS+{a - d}/{FPS}/TB[x{x}]"
                 f";[m{k}][x{x}]overlay=eof_action=pass:enable='between(n,{a - d},{a - 1})'[m{k + 1}]")
        k += 1
    for L in layers:
        a, b = round(L["start"] * FPS), round(L["end"] * FPS)
        # captions follow the singing (lyrics.srt); every other layer must sit on beats
        if L.get("kind") != "caption" and (a not in allowed or b not in allowed):
            sys.exit(f"layer {L['id']}: not on a beat")
        if L["in"] not in ("slide_down", "slide_left", "cut") or L["out"] not in ("fade", "cut") or b <= a:
            sys.exit(f"layer {L['id']}: unknown motion")
        x = inputs.count("-i")
        fade, x_at, y_at = "", str(L["x"]), str(L["y"])
        if L["out"] == "fade":
            o_f = round(L["out_s"] * FPS)
            fade = f"fade=out:{b - a - o_f}:{o_f}:alpha=1,"
        if L["in"] == "slide_left":  # from outside the right edge to x, slowing down
            x_at = f"{L['x']}+(W-{L['x']})*pow(1-min((n-{a}+1)/{round(L['in_s'] * FPS)},1),3)"
        if L["in"] == "slide_down":
            y_at = f"{L['y']}-(h+{L['y']})*pow(1-min((n-{a}+1)/{round(L['in_s'] * FPS)},1),3)"
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", str((b - a) / FPS), "-i", L["file"]]
        size = f"{L['size'][0]}:{L['size'][1]}:flags=lanczos"
        if L.get("grow"):  # slowly larger, hanging from the same point at the top
            g = f"(1+{L['grow'] - 1:.4f}*n/{b - a})"
            size = f"w='2*trunc({L['size'][0]}*{g}/2)':h='2*trunc({L['size'][1]}*{g}/2)':eval=frame:flags=bicubic"
            x_at = f"{L['x'] + L['size'][0] / 2}-w/2"
        full += (f";[{x}:v]format=rgba,colorchannelmixer=aa={L['opacity']},{fade}setpts=PTS+{a}/{FPS}/TB,scale={size}[x{x}]"
                 f";[m{k}][x{x}]overlay=x='{x_at}':y='{y_at}'"
                 f":eof_action=pass:enable='between(n,{a},{b - 1})'[m{k + 1}]")
        k += 1
    done = render("final.mp4", inputs, full + f";[m{k}]" + (f"fade=out:{prev - round(T['fade_out_s'] * FPS)}:{round(T['fade_out_s'] * FPS)}" if T.get("fade_out_s") else "null") + "[v]")

    got = first_film.result()
    y, sr = sf.read(T["song"])
    y = (y if y.ndim == 1 else y.mean(1))[::200]
    clips = sorted({s["clip"] for s in slots})
    fig, (p, q) = plt.subplots(2, 1, figsize=(26, 5), sharex=True, height_ratios=[1, 1.2])
    for s in slots:
        p.barh(0, s["end"] - s["start"], left=s["start"], color=plt.cm.tab20(clips.index(s["clip"]) % 20), edgecolor="white")
        p.text((s["start"] + s["end"]) / 2, 0, Path(s["clip"]).stem, ha="center", va="center", fontsize=9, color="white")
        q.axvline(s["start"], color="crimson", lw=1.6)
        if s is slots[0] or s["section"] != slots[slots.index(s) - 1]["section"]:
            p.text(s["start"], 0.46, s["section"], fontsize=11, weight="bold")
    for *_, d, a, _ in dissolves:
        p.axvspan((a - d) / FPS, a / FPS, color="black", alpha=0.45)
        p.annotate("dissolve", (a / FPS, 0.42), (a / FPS + 7, 0.5), fontsize=10, arrowprops=dict(arrowstyle="->"))
    for L in layers:
        if L.get("kind") == "caption":
            q.axvspan(L["start"], L["end"], ymin=0.93, ymax=0.99, color="seagreen")
            continue
        p.axvspan(L["start"], L["end"], ymin=0.02, ymax=0.12, color="gold")
        p.text(L["start"] + 0.1, -0.37, "layer: " + L["id"], fontsize=9, va="center")
    q.plot([k * 200 / sr for k in range(len(y))], y, color="#94A3B8", lw=0.5)
    q.vlines(beats, -1, -0.8, color="#7C3AED", lw=1)
    p.set(yticks=[], ylim=(-0.42, 0.65), title="Clips (number = file) above the song")
    q.set(yticks=[], ylim=(-1, 1), xlim=(0, T["duration"]), xlabel="seconds   |   red = cut, purple = beat, green = caption")
    fig.tight_layout()
    Path("artifacts").mkdir(exist_ok=True)
    fig.savefig("artifacts/timeline.png", dpi=90)
    if layers:  # the stack: video, layer, both
        first = next((l for l in layers if "kind" not in l), layers[0])
        f = round((first["start"] + first.get("in_s", 0)) * FPS) + 6
        shown = [l for l in layers if l["start"] <= f / FPS < l["end"]]
        pics = [x for l in shown for x in ("-i", l["file"])]
        stack = f"color=c=0x334155:s={W}x{H}[c0]"
        for k, l in enumerate(shown):
            stack += (f";[{k + 2}:v]scale={l['size'][0]}:{l['size'][1]}[l{k}]"
                      f";[c{k}][l{k}]overlay={l['x']}:{l['y']}[c{k + 1}]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(f / FPS), "-i", "rough.mp4", "-ss", str(f / FPS),
                        "-i", "final.mp4", *pics, "-filter_complex",
                        f"{stack};[0:v][c{len(shown)}][1:v]hstack=3,scale=1920:-2",
                        "-frames:v", "1", "artifacts/layers.png"], check=True)
    for L in [l for l in layers if l.get("kind") == "title"][:1]:  # before, during the entrance, at rest
        a, m = round(L["start"] * FPS), round(L["in_s"] * FPS)
        pick = "+".join(f"eq(n,{f})" for f in (a - 1, a + m // 4, a + m + 15))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "final.mp4", "-vf",
                        f"select='{pick}',scale=640:-2,tile=3x1", "-frames:v", "1", "artifacts/title_frames.png"], check=True)
    print(f"final.mp4: {len(dissolves)} transition, {sum('kind' not in l for l in layers)} layer, {sum(l.get('kind') == 'title' for l in layers)} title, "
          f"{sum(l.get('kind') == 'caption' for l in layers)} captions, {done} frames, expected {prev}")
got = first_film.result()
print(f"{out}: {len(slots)} slots, {got} frames, expected {prev}, {got / FPS:.2f} s")
