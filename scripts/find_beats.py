"""Measure tempo and beat times from a song's audio.

uv run scripts/find_beats.py [song.wav|song.mp3] [--requested 100]
Writes beats.json, artifacts/beats.png, build/click_check.wav in the project root.
song_structure.json is only used for section names and a comparison at the end.
"""
import argparse
import json
from pathlib import Path

import librosa
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfiltfilt

ROOT = Path(__file__).resolve().parent.parent
STEP = 0.001       # attack curve resolution, seconds
MATCH = 0.070      # a librosa mark this close to a grid beat counts as detected
END_MARGIN = 0.05  # no beat in the last 50 ms


def attack_curves(y, sr):
    """Per band, how much louder the 10 ms after t are than the 10 ms before t (peaks at the attack)."""
    n = int(len(y) / sr / STEP)
    t = np.arange(n) * STEP
    curves = []
    for lo, hi in ((35, 160), (300, 3000), (5000, 0.45 * sr)):
        x = sosfiltfilt(butter(2, (lo, hi), "band", fs=sr, output="sos"), y)
        c = np.concatenate([[0], np.cumsum(x ** 2)])
        k, w = np.round(t * sr).astype(int), int(0.010 * sr)
        after = c[np.minimum(k + w, len(y))] - c[k]
        before = c[k] - c[np.maximum(k - w, 0)]
        floor = 1e-3 * np.percentile(after, 99) + 1e-12
        curves.append(np.maximum(np.log((after + floor) / (before + floor)), 0))
    return np.mean(curves, axis=0)


def near(curve, times, half):
    """Strongest attack within +-half seconds of each time: (time, strength)."""
    out = []
    for s in times:
        a = max(0, int(round((s - half) / STEP)))
        seg = curve[a:int(round((s + half) / STEP)) + 1]
        if len(seg):
            i = int(np.argmax(seg))
            out.append(((a + i) * STEP, seg[i]))
        else:
            out.append((s, 0.0))
    return np.array(out).reshape(-1, 2)


def line_fit(k, t):
    """Least squares t = first + k * period, dropping outliers."""
    keep = np.ones(len(k), bool)
    for _ in range(8):
        period, first = np.polyfit(k[keep], t[keep], 1)
        r = np.abs(t - (first + k * period))
        new = r <= max(0.006, 2.5 * np.median(r[keep]))
        if new.sum() < 8 or (new == keep).all():
            break
        keep = new
    return first, period, keep


def fit_grid(raw, curve, dur):
    """Regular grid from the raw marks, then moved onto the measured attacks."""
    period = np.median(np.diff(raw))
    k = np.concatenate([[0], np.cumsum(np.maximum(1, np.round(np.diff(raw) / period)))])
    first, period, _ = line_fit(k, raw)
    # librosa's marks are late as a group: find the common shift that hits the most attack energy
    shifts = np.arange(-0.060, 0.0601, STEP)
    score = [np.interp(first + s + k * period, np.arange(len(curve)) * STEP, curve).sum() for s in shifts]
    first += shifts[int(np.argmax(score))]
    for half in (0.025, 0.015):
        kk = np.arange(np.ceil(-first / period), np.floor((dur - first) / period) + 1)
        hit = near(curve, first + kk * period, half)
        strong = hit[:, 1] > 0.35 * np.percentile(hit[:, 1], 75)
        first_n, period_n, keep = line_fit(kk[strong], hit[strong, 0])
        resid = hit[strong, 0][keep] - (first_n + kk[strong][keep] * period_n)
        first, period = first_n, period_n
    return first, period, resid, int(strong.sum()), int(keep.sum())


def downbeat_phase(y, sr, beats, period):
    """Phase 0-3 where harmony changes and bass enters most; returns phase and the scores."""
    hop = 512
    chroma = librosa.feature.chroma_stft(y=y, sr=sr, hop_length=hop, n_fft=4096)
    low = sosfiltfilt(butter(2, 160, "low", fs=sr, output="sos"), y) ** 2

    def mean_chroma(a, b):
        i, j = librosa.time_to_frames([a, b], sr=sr, hop_length=hop)
        v = chroma[:, max(i, 0):max(j, i + 1)].mean(axis=1) if i < chroma.shape[1] else np.zeros(12)
        return v / (np.linalg.norm(v) + 1e-9)

    change, bass = np.zeros(len(beats)), np.zeros(len(beats))
    for i, b in enumerate(beats):
        if b > period and b + period < len(y) / sr:
            change[i] = 1 - mean_chroma(b - period, b) @ mean_chroma(b, b + period)
        bass[i] = low[int(b * sr):int((b + period / 2) * sr)].mean()
    z = lambda v: (v - v.mean()) / (v.std() + 1e-9)
    total = z(change) + 0.5 * z(bass)
    scores = [float(total[p::4].mean()) for p in range(4)]
    return int(np.argmax(scores)), scores


def write_clicks(path, song, beats, downbeats):
    y, sr = sf.read(song, always_2d=True)
    y = y * 0.5
    t = np.arange(int(0.03 * sr)) / sr
    down = set(downbeats)
    for b in beats:
        f = 2000 if b in down else 1200
        click = (0.45 if b in down else 0.28) * np.sin(2 * np.pi * f * t) * np.exp(-t * 150)
        i = int(round(b * sr))
        n = min(len(click), len(y) - i)
        y[i:i + n] += click[:n, None]
    peak = np.abs(y).max()
    sf.write(path, y / max(1.0, peak / 0.98), sr, subtype="PCM_16")


def plot(path, y, sr, dur, beats, downbeats, is_raw, sections, title):
    ink, muted, wave, beat_c, down_c = "#191919", "#666666", "#cfcfcf", "#257de0", "#f47230"
    rows = max(1, int(np.ceil(dur / 18)))
    span = dur / rows
    plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
    fig, axes = plt.subplots(rows, 1, figsize=(16, 2.6 * rows + 1.1), squeeze=False, facecolor="#ffffff")
    n = max(1, int(sr * 0.004))
    m = len(y) // n
    blocks = y[:m * n].reshape(m, n)
    tt = np.arange(m) * n / sr
    top = np.abs(y).max() or 1
    down = np.isin(beats, downbeats)
    for r, ax in enumerate(axes[:, 0]):
        a, b = r * span, (r + 1) * span
        ax.set_facecolor("#ffffff")
        ax.fill_between(tt, blocks.min(1) / top, blocks.max(1) / top, color=wave, lw=0)
        ax.vlines(beats[~down], -0.8, 0.8, color=beat_c, lw=1.2, label="beat")
        ax.vlines(beats[down], -1.05, 1.05, color=down_c, lw=2.6, label="downbeat (bar start)")
        ax.plot(beats[~is_raw], np.full((~is_raw).sum(), -1.2), "o", ms=6, mfc="none", mec=ink,
                label="filled in from the grid (librosa gave no mark)")
        for i, d in enumerate(downbeats):
            if a - 1e-6 <= d < b - 0.3:
                ax.text(d + 0.05, 1.1, str(i + 1), fontsize=9, color=muted, va="bottom")
        for s in sections:
            lo, hi = max(a, s["start"]), min(b, s["end"])
            if hi - lo > 0.6:
                ax.text((lo + hi) / 2, 1.42, s["name"], ha="center", va="bottom", fontsize=12,
                        weight="bold", color=ink)
                ax.plot([lo + 0.05, hi - 0.05], [1.4, 1.4], color=muted, lw=1.5, clip_on=False)
        ax.set_xlim(a - 0.1, b + 0.1)
        ax.set_ylim(-1.35, 1.36)
        ax.set_yticks([])
        ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(2))
        ax.tick_params(colors=muted)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(wave)
    axes[-1, 0].set_xlabel("seconds from song start (small numbers above the lines = bar number)", color=muted)
    h, lab = axes[0, 0].get_legend_handles_labels()
    fig.suptitle(title, x=0.02, y=0.99, ha="left", va="top", fontsize=14, color=ink)
    inch = fig.get_figheight()
    fig.legend(h, lab, loc="upper right", ncol=3, frameon=False, bbox_to_anchor=(0.99, 1 - 0.02 / inch), labelcolor=ink)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.4 / inch), h_pad=1.6)
    fig.savefig(path, dpi=110)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("song", nargs="?", default="song.wav")
    p.add_argument("--requested", type=float, default=100)
    p.add_argument("--until", type=float, help="fit the grid only on the first seconds, where the tempo is steady")
    args = p.parse_args()
    song = Path(args.song)
    if not song.exists():
        song = ROOT / args.song
    y, sr = librosa.load(song, sr=None, mono=True)
    dur = len(y) / sr

    y22 = librosa.resample(y, orig_sr=sr, target_sr=22050)
    bpm_raw, raw = librosa.beat.beat_track(y=y22, sr=22050, units="time")
    bpm_raw = float(np.atleast_1d(bpm_raw)[0])
    if len(raw) < 8:
        raise SystemExit(f"only {len(raw)} beats found in {song.name}: cannot fit a grid")

    # half / double tempo: the requested value only picks the octave, never the tempo itself
    octave, marks = 1.0, raw
    ratio = args.requested / (60 / np.median(np.diff(raw)))
    if 1.8 < ratio < 2.2:
        octave, marks = 2.0, np.sort(np.concatenate([raw, (raw[1:] + raw[:-1]) / 2]))
    elif 0.45 < ratio < 0.55:
        curve0 = librosa.onset.onset_strength(y=y22, sr=22050)
        f = np.minimum(librosa.time_to_frames(raw, sr=22050), len(curve0) - 1)
        octave, marks = 0.5, raw[int(curve0[f][1::2].mean() > curve0[f][::2].mean())::2]

    lim = min(dur, args.until or dur)
    curve = attack_curves(y[:int(lim * sr)], sr)
    first, period, resid, strong, used = fit_grid(marks[marks < lim], curve, lim)
    k0 = np.ceil((-0.030 - first) / period)      # an attack at 0.0 may measure a few ms early
    first = first + k0 * period
    beats = first + period * np.arange(int((dur - END_MARGIN - first) / period) + 1)
    beats = np.round(np.maximum(beats, 0), 4)
    dist = beats[:, None] - marks[None, :]
    is_raw = np.abs(dist).min(axis=1) <= MATCH
    offsets = -dist[np.arange(len(beats)), np.abs(dist).argmin(axis=1)][is_raw] * 1000
    phase, scores = downbeat_phase(y22, 22050, beats, period)
    downbeats = beats[phase::4]
    spread = float(np.percentile(np.abs(resid), 95) * 1000)
    steady = spread < 12 and used >= 0.6 * strong

    data = {
        "song": song.name, "bpm_requested": args.requested, "bpm": round(60 / period, 3),
        "first_beat": float(beats[0]), "duration": round(dur, 4),
        "bpm_raw": round(bpm_raw, 3), "raw_beats_found": len(raw),
        "raw_first_beat": round(float(raw[0]), 4), "raw_last_beat": round(float(raw[-1]), 4),
        "tempo_octave_fix": octave, "median_offset_ms": round(float(np.median(offsets)), 1),
        "beats_detected": int(is_raw.sum()), "beats_filled": int((~is_raw).sum()),
        "attacks_used_in_fit": used, "attack_spread_p95_ms": round(spread, 1), "steady_tempo": bool(steady),
        "downbeat_phase_scores": [round(s, 3) for s in scores],
        "beats": beats.tolist(), "downbeats": downbeats.tolist(),
        "beat_source": ["detected" if r else "filled" for r in is_raw],
    }

    # comparison only: nothing above this line has seen song_structure.json
    sections, check = [], ""
    ref = ROOT / "song_structure.json"
    if ref.exists():
        s = json.loads(ref.read_text())
        if abs(s.get("duration", -9) - dur) < 0.25:
            sections = s["sections"]
            true = np.arange(0, s["duration"] - END_MARGIN, 60 / s["bpm"])
            err = np.abs(beats[:, None] - true[None, :]).min(axis=1) * 1000
            bars = np.abs(downbeats[:, None] - true[None, ::4]).min(axis=1) * 1000
            data["check_against_structure"] = {
                "true_beats": len(true), "beats": len(beats), "max_error_ms": round(float(err.max()), 1),
                "mean_error_ms": round(float(err.mean()), 1), "downbeat_max_error_ms": round(float(bars.max()), 1)}
            check = f" | vs score: max {err.max():.1f} ms, {len(beats)}/{len(true)} beats, bars max {bars.max():.1f} ms"
    (ROOT / "artifacts").mkdir(exist_ok=True)
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "beats.json").write_text(json.dumps(data, indent=1) + "\n")
    write_clicks(ROOT / "build/click_check.wav", song, beats, downbeats)
    plot(ROOT / "artifacts/beats.png", y, sr, dur, beats, downbeats, is_raw, sections,
         f"{song.name}: {data['bpm']:.2f} BPM measured ({args.requested:g} requested), {len(beats)} beats")
    print(f"{song.name}: requested {args.requested:g}, raw {bpm_raw:.2f}, fitted {data['bpm']:.3f} BPM | "
          f"{data['beats_detected']} detected + {data['beats_filled']} filled | raw marks {data['median_offset_ms']:+.0f} ms"
          f"{'' if steady else ' | WARNING tempo not steady, check click_check.wav'}{check}")


if __name__ == "__main__":
    main()
