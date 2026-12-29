"""full song (mp3) -> song.wav, song.mp3, soundtrack.wav: exactly 120 s, cut on whole beats, for the user's timing table.

uv run scripts/edit_song.py [path to the full song]. The full song itself is never changed.
Also writes song_edit.json: which parts of the full song stand where (used to place the lyric lines).
"""
import json
import subprocess
import sys

import librosa
import numpy as np
import soundfile as sf

SRC = sys.argv[1] if len(sys.argv) > 1 else "build/full.mp3"
SR, BEAT, LENGTH = 48000, 0.6896, 120.0      # beat length measured in the full song: 87.0 BPM
CUTS = [("intro", 7.5, 4), ("verse 1, line 6", 26.95, 4), ("chorus 1, lines 2-3", 40.6, 16), ("chorus 2, lines 2-3", 84.8, 16)]
HOLD = (127.9, 2)                            # after "1,200": the silence is held for 2 more beats
y = librosa.load(SRC, sr=SR, mono=False)[0].T
m = y.mean(1)
hop = 480
S = np.abs(librosa.stft(m, n_fft=2048, hop_length=hop))
f = librosa.fft_frequencies(sr=SR)
loud = np.log(S[(f > 200) & (f < 4000)].sum(0) + 1e-3)
M = np.log(librosa.feature.melspectrogram(S=S**2, sr=SR, n_mels=48) + 1e-3)
parts, at, x = [], 0.0, int(0.02 * SR)
for name, near, beats in CUTS:
    gap = beats * BEAT
    best = None
    for t in np.arange(near - 0.75, near + 0.75, 0.01):   # both sides quiet and alike
        i, j, w = int(t * SR / hop), int((t + gap) * SR / hop), 8
        cost = np.abs(M[:, i - w:i + w] - M[:, j - w:j + w]).mean() + 0.6 * (loud[i - 4:i + 5].mean() + loud[j - 4:j + 5].mean()) / 2
        best = min(best or (9e9, 0), (cost, t))
    a, b = int(best[1] * SR), int((best[1] + gap) * SR)
    # fine shift, up to 8 ms, where the two waves fit best
    k = max(range(-384, 385, 8), key=lambda k: float(m[a - x:a + x] @ m[b + k - x:b + k + x]))
    parts.append((at, a, b + k))
    print(f"cut {name}: {a / SR:.2f} -> {(b + k) / SR:.2f} s ({beats} beats, {k / SR * 1000:+.1f} ms)")
    at = b + k
    parts[-1] = (int(parts[-1][0]), a)
h = int(HOLD[0] * SR)
parts += [(int(at), h), (h, len(m))]
ramp = np.linspace(0, 1, 2 * x)[:, None]
out, table = y[parts[0][0]:parts[0][1]].copy(), [dict(src=0.0, end=parts[0][1] / SR, at=0.0)]
for n, (a, b) in enumerate(parts[1:], 1):
    if n == len(parts) - 1:                  # the held silence
        g = int(0.25 * SR)
        out[-g:] *= np.linspace(1, 0, g)[:, None]
        table.append(dict(src=a / SR, end=b / SR, at=len(out) / SR + HOLD[1] * BEAT))
        piece = y[a:b].copy()
        piece[:x] *= np.linspace(0, 1, x)[:, None]
        out = np.vstack([out, np.zeros((round(HOLD[1] * BEAT * SR), 2)), piece])
        continue
    table.append(dict(src=a / SR, end=b / SR, at=len(out) / SR))
    e = parts[n - 1][1]                      # crossfade of 40 ms centred on the cut
    out[-x:] = out[-x:] * np.cos(ramp[:x] * np.pi / 2) + y[a - x:a] * np.sin(ramp[:x] * np.pi / 2)
    head = y[a:b].copy()
    head[:x] = head[:x] * np.sin(ramp[x:] * np.pi / 2) + y[e:e + x] * np.cos(ramp[x:] * np.pi / 2)
    out = np.vstack([out, head])
out = out[:round(LENGTH * SR)]
g = int(1.5 * SR)
out[-g:] *= np.cos(np.linspace(0, np.pi / 2, g))[:, None]
out *= min(1, 0.95 / np.abs(out).max())
sf.write("song.wav", out, SR, subtype="PCM_16")
sf.write("soundtrack.wav", out, SR, subtype="PCM_16")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "song.wav", "-b:a", "192k", "song.mp3"], check=True)
json.dump(table, open("song_edit.json", "w"), indent=1)
print(f"song.wav: {len(out) / SR} s", [{k: round(v, 2) for k, v in r.items()} for r in table])
