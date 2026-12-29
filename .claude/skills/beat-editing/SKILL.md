---
name: beat-editing
description: Places clips on beats and builds the film from timeline.json
---
1. make_timeline.py writes timeline.json: slots {id,start,end,clip,clip_in,transition,why} on beats from beats.json, plus layers. build.py reads ONLY data files; no clip names or times in code.
2. Start with two clips, then all. Compute frames from the song start.
3. One special transition where the drop becomes the outro. It needs extra material from the clip so the length does not change.
4. Layers and captions come from text_layers.json, and enter and leave on beats.
5. One command: `uv run scripts/build.py`. rough.mp4 is cuts only; final.mp4 has everything. Picture length equals song length within 2 frames.
