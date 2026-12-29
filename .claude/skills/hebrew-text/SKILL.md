---
name: hebrew-text
description: Draws Hebrew captions, a moving title and the story layers
---
1. lyrics.srt: each line enters when its singing starts; RTL marks (U+200F) around lines so punctuation sits left.
2. render_text.py draws PNGs with Pillow + python-bidi: white text, dark outline or half transparent box, readable on bright sky. Look at the PNGs: not reversed, no boxes.
3. Title: enters on a beat within one beat, rests long enough to be read aloud twice, leaves quietly. Motion as a formula of time.
4. text_layers.json: file, x, y, size, opacity, start, end, motion. Layers must not cover captions.
