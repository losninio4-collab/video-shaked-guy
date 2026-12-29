---
name: sync-check
description: Proves synchronisation with numbers and tests the one-line swap
---
check_project.py reads the finished files, not the plans: detect real cuts in final.mp4 / rough.mp4, compare with beats, compare lengths, streams, captions, sources, credits. Print PASS/FAIL per item and one final line.
Then swap one clip only in timeline.json, rebuild, prove only that slot changed, save before/after picture.
Report failures as failures. Never loosen a threshold to pass.
