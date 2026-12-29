---
name: shot-planning
description: Turns lyrics into filmable shots and finds openly licensed candidates, then stops
---
1. shotlist.json: per lyric line: section, line, what we see, shot size (wide/medium/close/detail), English search words. No two neighbours of the same size. Strong pictures saved for the chorus. Compute how many slots and clips are needed.
2. Search YouTube with the Creative Commons filter for real footage under CC BY. Read the license on the source page, never guess. Prefer width >= 1280, landscape, no logos, no children in focus, no identifiable person shown in a bad light.
3. LOOK at each candidate: view its thumbnail.
4. clips.csv: file,title,URL,start,end,license,why it fits.
5. STOP. Downloading video files is forbidden. A human approves first.
