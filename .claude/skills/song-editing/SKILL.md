---
name: song-editing
description: Shortens the user's finished song to exactly 120 s on whole beats
---
1. scripts/edit_song.py reads the full song and never changes it. It cuts whole numbers of beats, where both sides are quiet and alike.
2. It writes song.wav, song.mp3, soundtrack.wav and song_edit.json (which part of the full song stands where).
3. song_structure.json holds the parts of the user's timing table and the start and end of every sung line.
4. Report every line that was cut. Verify that the length is 120.0 s and that nothing clips.
