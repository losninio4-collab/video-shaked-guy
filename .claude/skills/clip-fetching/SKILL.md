---
name: clip-fetching
description: Downloads only approved clips and brings them to one standard
---
1. Refuse any row without approved_by. Fetch only the seconds needed (ffmpeg -ss/-t on the URL) into clips/.
2. scripts/normalize.py: 1280x720 by fill-crop, 30 fps, no audio, into clips_norm/.
3. Look at a contact sheet of every clip. Report black bars, titles burned in, shaky or useless seconds.
4. Number of files in clips/ equals number of rows in sources.csv.
