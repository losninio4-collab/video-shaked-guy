# שלב 7: מביאים קטעים, עם רישיון

**מקור:** שקפים 39 ו-32, וגם 4, 24, 25, 29. מה שלא כתוב במצגת מסומן "הנחה".

**מטרה:** לפחות 8 קטעים קצרים בתיקיית `clips/`, ולכל אחד מקור ורישיון.

## קלט
- `brief.md` ו-`lyrics.txt`: הנושא הוא יוקר המחיה, ויש 30 שורות שיר.
- `clips.csv`: רשימת הקטעים המוצעים.
- הנחה: 5–9 שניות לקטע. קטע אחד יכול לשמש כמה שורות.

## שלבים
1. מחפשים ביוטיוב באנגלית, עם מסנן Creative Commons. מחפשים דברים שרואים, לא רגשות.
2. פותחים כל דף מקור ורואים את הרישיון בעיניים. בודקים גם: יש אדם שלא הסכים? ילד?
3. **עוצרים.** אדם עובר על `clips.csv` ומאשר. שורה שלא אושרה נמחקת. בלי אישור לא מורידים.
4. מורידים רק את השניות שצריך, מתוך תיקיית הפרויקט:

```bash
cd ~/AI-Course/L10 && python3 - <<'PY'
import csv, subprocess
rows = list(csv.DictReader(open("clips.csv", encoding="utf-8-sig")))
bad = [n for n, r in enumerate(rows, 1) if subprocess.run(["uvx", "yt-dlp", "-q", "--no-warnings",
    "-f", "bv[vcodec^=avc1][height<=1080]", "--download-sections", f"*{r['start']}-{r['end']}",
    "--force-keyframes-at-cuts", "-o", "clips/" + r["file"].replace(".mp4", ".%(ext)s"), r["URL"]]).returncode]
print(f"ok {len(rows)-len(bad)}/{len(rows)} failed {bad}")
PY
```

5. בודקים כל קובץ. הסוכן קורא מספרים ולא צופה בסרט:

```bash
for f in clips/*.mp4; do echo "$f $(ffprobe -v error -select_streams v:0 \
-show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of csv=p=0 "$f" | xargs)"; done
```

6. ממלאים `sources.csv`: קטע, קישור, יוצר, רישיון, מי אישר. מעתיקים את הקרדיטים ל-`README.md`.

## פלט
- קבצים ב-`clips/`, בשמות שבעמודה `file`. הנחה: MP4, H.264, בלי קול, עד 1080p.
- `sources.csv` מלא, ורשימת קרדיטים ב-`README.md`.
- יישור לגודל ול-fps אחיד שייך לשלב 8, לא לכאן.

## בדיקת סיום
- [ ] יש לפחות 8 קבצים ב-`clips/`.
- [ ] מספר הקבצים שווה למספר השורות ב-`sources.csv`.
- [ ] הנחה: אורך כל קטע שווה ל-end פחות start, עד 0.1 שנייה.
- [ ] כל רישיון נבדק בדף המקור, וכל שורה אושרה.
- [ ] קטעי המקור לא עולים ל-Git.

**נכשלה הורדה?** בודקים את תאריך הגרסה: `uvx yt-dlp --version`. עדיין נכשל? רושמים ומחליפים קטע.
