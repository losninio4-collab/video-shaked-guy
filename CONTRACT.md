# Contract between agents (single source of truth)

Topic: cost of living (יוקר המחיה). Story: someone saves for a 900 guitar, and the price is 1,200 by the time the cow bank is full. Emotion: hope, excitement, a sudden stop, quiet. The SONG is the leading track.
Song: "הלב שנשאר בקופה", supplied by the user with its lyrics and a timing table. Shortened from 2:28 to exactly 120 s.
Video standard: 1280x720, 30 fps, H.264 yuv420p, clips silent. Final audio AAC 48 kHz.
Tempo requested 85 BPM, measured 87.0. The film follows the measured beats. After the stop at 1:34 the beats are a computed continuation.

| part | table | mood |
|---|---|---|
| intro | 0:00 | slow, shop window |
| verse1 | 0:08 | story, 900 tag, cow bank, months |
| chorus1 | 0:28 | the dream of playing, coins |
| verse2 | 0:42 | ice cream, pizza, coffee, games, months |
| chorus2 | 1:02 | fast cuts |
| bridge | 1:16 | run, count 300-600-900, counter |
| drop | 1:34 | stop, slow zoom on the 1,200 tag |
| outro | 1:42 | the guitar stays behind the glass, fade out at 2:00 |

Every part starts on the beat nearest to the table. Lyrics: 30 sung lines in lyrics.txt, one caption each.

Rules
- Frame of a cut = round(beat_time_from_song_start * 30). Never accumulate rounded lengths.
- ffmpeg here has NO drawtext/subtitles filters: draw text with Pillow + python-bidi into PNG, then overlay.
  Hebrew font: /System/Library/Fonts/SFHebrew.ttf or /System/Library/Fonts/Supplemental/Arial Bold.ttf (check glyphs render).
- Run Python with `uv run scripts/x.py` from the project root. Scripts print ONE summary line.
- Network: only the generic User-Agent `course-project/1.0`. Never any personal detail.
- Nothing is downloaded into clips/ before a human approved it in sources.csv (approved_by column).
- Never invent facts for the report: no claims that the student did, chose, sang or edited something they did not. Mark such places `להשלמה אישית`.
- Do not commit; the orchestrator commits. Touch only the files you own.

Files and owners
- writer: brief.md, lyrics.txt, style.md
- composer: scripts/edit_song.py -> song.wav, song.mp3, soundtrack.wav, song_edit.json, song_structure.json {bpm,duration,sections:[{name,start,end,wanted}],lines:[{n,section,start,end}]}
- beat-analyst: scripts/find_beats.py -> beats.json {bpm_requested,bpm,first_beat,duration,beats:[s],downbeats:[s]}, artifacts/beats.png, build/click_check.wav
- shot-scout: shotlist.json, clips.csv
- clip-fetcher: instructions.md, scripts/normalize.py, sources.csv {file,title,url,author,license,license_url,approved_by}, clips/, clips_norm/
- editor: timeline.json, scripts/make_timeline.py, scripts/build.py -> rough.mp4, final.mp4, artifacts/timeline.png, artifacts/layers.png
- text-designer: scripts/render_text.py, lyrics.srt, assets/ (title, captions, window, price tags, months, counted money), text_layers.json, artifacts/title_frames.png
- qa: check_project.py, artifacts/check_output.txt, artifacts/swap_before_after.png
- reporter: README.md
