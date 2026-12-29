---
name: beat-detection
description: Measures tempo and beat times of the song and proves them
---
1. Use librosa beat tracking on the audio. Do not read the tempo from song_structure.json; that would not be a measurement.
2. Known faults: quiet intro is skipped, half or double tempo, marks about 30 ms late. Fit a regular grid to the detected beats and onsets, extend to the start and end, and report raw against corrected values.
3. Find the downbeat phase. Compare with song_structure.json only at the end, as a check.
4. artifacts/beats.png: waveform with beat marks, downbeats stronger, section names. build/click_check.wav: song plus clicks.
Must also work for another song (`uv run scripts/find_beats.py song.wav --requested 85 --until 93`: fit only the steady part).
