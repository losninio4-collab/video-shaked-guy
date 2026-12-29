"""beats.json + song_structure.json -> timeline.json (first draft). After that, edit timeline.json by hand."""
import json
import sys
from pathlib import Path

out = Path("timeline.json")
if out.exists() and "--force" not in sys.argv:
    sys.exit("timeline.json exists; use --force to overwrite it")
B = json.loads(Path("beats.json").read_text())
sections = json.loads(Path("song_structure.json").read_text())["sections"]
edges = B["beats"] + [B["duration"]]
C = [0.5, 0.5]
COIN = [0.35, 0]
# section -> [(beats, clip, clip_in seconds, zoom, focus, why)]; "-" before a clip name plays it backwards
PLAN = {
    "intro": [(4, "28", 0, 1, C, "אור ראשון של בוקר"), (7, "11", 0, 1, C, "חלון הראווה: הגיטרה מתבהרת")],
    "verse1": [
        (7, "11", 3, 1.5, [0.55, 0.6], "בחלון של החנות"), (4, "26", 0, 1, C, "גיטרה מעץ מבהיק"),
        (4, "11", 5.2, 1, C, "הפתק: 900"), (4, "19", 0, 1, C, "הולך ושורק"), (5, "02", 0, 1, C, "פרת הכסף"),
        (2, "32", 0, 1, C, "חודש 1"), (2, "18", 0, 1, C, "חודש 2"), (2, "02", 0.8, 2.2, COIN, "חודש 3: מטבע")],
    "chorus1": [
        (4, "22", 0, 1, C, "ילד רץ עם גיטרה"), (2, "25", 0, 1, C, "נגינה בחוץ"), (2, "23", 2.4, 1, C, "על הבמה"),
        (2, "13", 0, 1, C, "ידיים על הגיטרה"), (2, "21", 2.6, 1, C, "עם חברים"), (2, "27", 0, 1, C, "אצבעות על המיתרים"),
        (2, "17", 0, 1, C, "כל אגורה"), (4, "12", 0, 1, C, "הגיטרה תהיה שלו")],
    "verse2": [
        (3, "28", 4, 1.4, [0.7, 0.3], "השמש בדרך"), (4, "14", 0, 1, C, "גלידה"),
        (2, "29", 5, 1, C, "פיצה בתנור"), (2, "16", 0, 1, C, "פיצה"),
        (2, "27", 6.5, 1, C, "עדיף מיתרים"), (2, "26", 6, 1.6, [0.7, 0.4], "עדיף מיתרים, מקרוב"),
        (2, "30", 1.5, 1, C, "כוסות קפה"), (2, "15", 0, 1, C, "קפה נמזג"), (4, "31", 0, 1, C, "משחקים"),
        (2, "02", 0.6, 1.6, COIN, "חודש 4: הפרה כבדה"), (2, "32", 6, 1.3, [0.2, 0.5], "חודש 5"), (2, "18", 5, 2, [0.45, 0.55], "חודש 6")],
    "chorus2": [
        (2, "13", 5, 1, C, "לנגן"), (2, "21", 5, 1.5, [0.6, 0.9], "ליד המדורה"), (2, "25", 6, 1.7, [0.4, 0.4], "היד פורטת"),
        (2, "26", 3, 1, C, "נגינה חזקה"), (2, "12", 5, 1.6, [0.4, 0.5], "המיתרים"), (2, "17", 4, 2, [0.4, 1], "ערמת מטבעות"),
        (2, "27", 3, 1.3, C, "עוד קצת"), (2, "22", 0.2, 1.35, [0.3, 0.7], "הילד והגיטרה"),
        (2, "38", 0, 1, C, "הבוקר הגיע"), (2, "02", 3.4, 1.4, [0.7, 0.4], "הפרה מלאה")],
    "bridge": [
        (2, "33", 0, 1, C, "רץ לחנות"), (1, "19", 2.2, 1.4, [0.5, 1], "רגליים רצות"), (2, "33", 4, 1.4, [0.7, 0.5], "רץ מהר"),
        (2, "17", 6, 1.8, [0.6, 0.2], "סופר: 300"), (2, "34", 1, 1, C, "סופר: 600"), (2, "34", 5.5, 1.4, [0.5, 0.5], "סופר: 900"),
        (3, "04", 0, 1, C, "הדלפק"), (4, "35", 0, 1, C, "המוכר"),
        (4, "04", 3.2, 1.5, [0.3, 0.6], "ידיים ליד הקופה"), (4, "35", 5, 1.8, [0.7, 0.2], "המוכר מקרוב")],
    "drop": [(8, "11", 2.4, 1, C, "עצירה: 1,200", 1.2), (4, "36", 4.45, 1, C, "גשם על הזכוכית")],
    "outro": [
        (10, "11", 1, 1, C, "מאחורי הזכוכית"), (4, "37", 0, 1, C, "החנות נסגרת"),
        (4, "02", 3.2, 1, C, "הכסף שנח בפרה"), (4, "20", 0.6, 1, C, "הולך משם, בשקט"), (4, "38", 3, 1, C, "ממשיך הלאה מול האור", 1.1)],
}
# section -> special transition into its first slot, in beats; it ends exactly on the cut beat
TRANSITION = {"outro": ("dissolve", 1)}
edges[0] = 0.0
near = lambda t: min(range(len(edges)), key=lambda i: abs(edges[i] - t))
slots = []
for s in sections:
    i, b = near(s["start"]), near(s["end"])
    if b - i != sum(x[0] for x in PLAN[s["name"]]):
        sys.exit(f"section {s['name']}: {b - i} beats, plan covers {sum(x[0] for x in PLAN[s['name']])}")
    for k, (n, clip, cin, zoom, focus, why, *push) in enumerate(PLAN[s["name"]]):
        slot = dict(id=len(slots) + 1, section=s["name"], start=edges[i], end=edges[i + n], clip=f"clips_norm/{clip.lstrip('-')}.mp4",
                    clip_in=cin, zoom=zoom, focus=focus, transition="cut", why=why)
        if push:
            slot["push"] = push[0]
        if clip[0] == "-":
            slot["reverse"] = True
        if k == 0 and s["name"] in TRANSITION:
            slot["transition"], n_beats = TRANSITION[s["name"]]
            slot["transition_s"] = round((round(edges[i] * 30) - round(edges[i - n_beats] * 30)) / 30, 4)
        slots.append(slot)
        i += n
head = dict(song=B["song"], audio="soundtrack.wav", fade_out_s=1.5, fps=30, size=[1280, 720], duration=B["duration"], beats="beats.json")
body = ",\n".join("  " + json.dumps(s, ensure_ascii=False) for s in slots)
out.write_text(json.dumps(head, ensure_ascii=False)[:-1] + ',\n "slots": [\n' + body + "\n ]}\n", encoding="utf-8")
print(f"timeline.json: {len(slots)} slots, {len({s['clip'] for s in slots})} clips, {slots[-1]['end']} s")
