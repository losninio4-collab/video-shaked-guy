# הלב שנשאר בקופה

סרטון של 2:00 דקות על יוקר המחיה, לפי שיר על מי שחוסך לגיטרה. העבודה נעשתה עם סוכן: הסוכן כתב את הסקריפטים והציע, והתוכנה במחשב בנתה את הסרט.

**האורך חורג מהמשימה:** במשימה כתוב 30–60 שניות. האורך נקבע לבקשת המשתמש.

**הסרט המוכן:** [final.mp4](final.mp4)

## 1. הרעיון והערוץ המוביל

- **הסיפור:** מישהו חוסך חודשים לגיטרה של 900 שקל. כשהקופה מלאה, המחיר כבר 1,200. הגיטרה נשארת מאחורי הזכוכית.
- **השראה:** הסרטון [A Small Boy with a Big Dream](https://www.youtube.com/watch?v=36gfByvl4Zw). אין כאן צילומים, דמויות או מוזיקה ממנו.
- **הערוץ המוביל:** השיר. התמונות, השכבות והכתוביות מתוזמנות אליו.
- אחרי הסרט הצופה ירגיש שכסף שנח בקופה לא תמיד נשאר שווה אותו דבר.
- המחירים בסיפור מומצאים.

## 2. השיר: מילים וסגנון

```
[verse1]
בחלון של החנות היא עמדה שם בשקט,
גיטרה יפה מעץ אלון מבהיקה.
על הפתק כתוב: "תשע מאות שקל",
ומאז השריקה שלו הפכה למנגינה.
הוא הוריד מהמדף את פרת הכסף,
ובמשך חודשים, מטבע אחרי מטבע,
השחיל פנימה את כל החסכונות הקטנים.

[chorus1]
כי הוא רצה לנגן את כל השירים שבלב,
עוד קצת והגיטרה תהיה שלו לגמרי.

[verse2]
בדרך הביתה, שמש קופחת,
הגלידרייה קוראת לו עם שני כדורים.
הריח של הפיצה עוטף את הרחוב,
אבל הוא אומר לעצמו: "עדיף מיתרים".
ויתר על קפה עם חברים בשכונה,
על משחקים חדשים שכולם קונים.
חודש ועוד חודש, הפרה כבר כבדה,
והחלומות שלו לאט מתמלאים.

[chorus2]
כי הוא רצה לנגן את כל השירים שבלב,
עוד קצת והגיטרה תהיה שלו לגמרי.

[bridge]
ואז הגיע הבוקר, פתח את הפרה,
ורץ לחנות עם חיוך ענקי.
סופר על הדלפק – בדיוק תשע מאות!
ומושיט את היד למוכר החייכני.
המוכר מסתכל, קצת נבוך, ואומר:
"ילד, המחיר השתנה, אני ממש מצטער.

[drop]
עכשיו היא עולה אלף ומאתיים שקלים..."

[outro]
והגיטרה נשארה שם, מאחורי הזכוכית,
והוא למד שיעור שקט –
שהכסף שנח בפרה,
לא תמיד נשאר אותו דבר.
```

- **המקור:** הקובץ `הלב_שנשאר_בקופה.mp3`, שהמשתמש סיפק יחד עם המילים. הכלי שבו נוצר השיר לא תועד.
- **הקיצור:** השיר המלא נמשך 2:28. הסקריפט `scripts/edit_song.py` חתך אותו ל-2:00, במספר שלם של פעימות.
- **מה ירד:** פעימות בפתיחה, השורה "זו שליוותה אותו כבר שנים", ושתי השורות האמצעיות של הפזמון, בשתי הפעמים.
- **מה נוסף:** שתי פעימות של שקט אחרי "אלף ומאתיים שקלים".

## 3. הקצב: ביקשתי מול נמדד

![גל הקול עם הפעימות](artifacts/beats.png)

- **ביקשתי:** 85 פעימות בדקה. **נמדד:** 87.0. הסרט עובד לפי הקצב שנמדד.
- הקצב יציב עד 1:34. אחרי העצירה השיר כמעט בלי תופים, ולכן הפעימות שם הן המשך מחושב של אותו קצב.

## 4. מנושא לתמונות, וקרדיטים

| שורה | מה רואים | קטעים |
|---|---|---|
| בחלון של החנות היא עמדה שם בשקט, | בחלון של החנות | 11 |
| גיטרה יפה מעץ אלון מבהיקה. | גיטרה מעץ מבהיק | 26 |
| על הפתק כתוב: "תשע מאות שקל", | הפתק: 900 | 11 |
| ומאז השריקה שלו הפכה למנגינה. | הולך ושורק | 19 |
| הוא הוריד מהמדף את פרת הכסף, | פרת הכסף | 02 |
| ובמשך חודשים, מטבע אחרי מטבע, | חודש 1, חודש 2 | 32, 18 |
| השחיל פנימה את כל החסכונות הקטנים. | חודש 3: מטבע, ילד רץ עם גיטרה | 02, 22 |
| כי הוא רצה לנגן את כל השירים שבלב, | ילד רץ עם גיטרה, נגינה בחוץ, על הבמה, ידיים על הגיטרה | 22, 25, 23, 13 |
| עוד קצת והגיטרה תהיה שלו לגמרי. | עם חברים, אצבעות על המיתרים, כל אגורה, הגיטרה תהיה שלו | 21, 27, 17, 12 |
| בדרך הביתה, שמש קופחת, | הגיטרה תהיה שלו, השמש בדרך | 12, 28 |
| הגלידרייה קוראת לו עם שני כדורים. | השמש בדרך, גלידה | 28, 14 |
| הריח של הפיצה עוטף את הרחוב, | פיצה בתנור, פיצה | 29, 16 |
| אבל הוא אומר לעצמו: "עדיף מיתרים". | עדיף מיתרים, עדיף מיתרים, מקרוב | 27, 26 |
| ויתר על קפה עם חברים בשכונה, | כוסות קפה, קפה נמזג | 30, 15 |
| על משחקים חדשים שכולם קונים. | משחקים | 31 |
| חודש ועוד חודש, הפרה כבר כבדה, | חודש 4: הפרה כבדה, חודש 5 | 02, 32 |
| והחלומות שלו לאט מתמלאים. | חודש 6 | 18 |
| כי הוא רצה לנגן את כל השירים שבלב, | לנגן, ליד המדורה, היד פורטת, נגינה חזקה | 13, 21, 25, 26 |
| עוד קצת והגיטרה תהיה שלו לגמרי. | המיתרים, ערמת מטבעות, עוד קצת, הילד והגיטרה, הבוקר הגיע | 12, 17, 27, 22, 38 |
| ואז הגיע הבוקר, פתח את הפרה, | הבוקר הגיע, הפרה מלאה, רץ לחנות | 38, 02, 33 |
| ורץ לחנות עם חיוך ענקי. | רגליים רצות, רץ מהר | 19, 33 |
| סופר על הדלפק – בדיוק תשע מאות! | סופר: 300, סופר: 600 | 17, 34 |
| ומושיט את היד למוכר החייכני. | סופר: 900, הדלפק | 34, 04 |
| המוכר מסתכל, קצת נבוך, ואומר: | המוכר | 35 |
| "ילד, המחיר השתנה, אני ממש מצטער. | ידיים ליד הקופה, המוכר מקרוב | 04, 35 |
| עכשיו היא עולה אלף ומאתיים שקלים..." | עצירה: 1,200 | 11 |
| והגיטרה נשארה שם, מאחורי הזכוכית, | מאחורי הזכוכית | 11 |
| והוא למד שיעור שקט – | החנות נסגרת | 37 |
| שהכסף שנח בפרה, | הכסף שנח בפרה | 02 |
| לא תמיד נשאר אותו דבר. | הולך משם, בשקט, ממשיך הלאה מול האור | 20, 38 |

- **גיוון:** 29 קטעים שונים, ורובם מופיעים פעם או פעמיים. הפרה והגיטרה שבחלון חוזרות חמש פעמים, כי השיר חוזר אליהן.
- **מה אין בצילומים:** אין חנות גיטרות אמיתית, והאנשים בקטעים שונים זה מזה. את החנות מראים בעזרת מסגרת של חלון. השטרות בספירה הם דולרים, אף שהסיפור בשקלים.
- **מה נפסל:** קטע של קהל בהופעה, כי האורות בו מהבהבים חזק.

### קרדיטים

כל הקטעים מיוטיוב, ומסומנים שם ברישיון CC BY. "יוצר" הוא שם הערוץ.  
שינויים שנעשו: נגזרו רק השניות שצריך, הגודל והקצב אוחדו, הקול הוסר, ונוספו שכבות.

1. `02.mp4`: [Save money concept, hand putting coins into money-box. Free HD video footage](https://www.youtube.com/watch?v=uCRPKWO0t9E)  
   יוצר: Unripe Content. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
2. `11.mp4`: [Close-Up Video of Guitar - Free Stock Creative Commons Video](https://www.youtube.com/watch?v=UeiI0T4YwFQ)  
   יוצר: Freestocks. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
3. `12.mp4`: [Closeup Playing Guitar   Full HD   Royalty Free Stock Footage 1080p](https://www.youtube.com/watch?v=jN6duwIvyB0)  
   יוצר: CUT VIDEO - Free Stock Footage's. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
4. `13.mp4`: [Acoustic Guitar Player - Free HD Stock Video Footage](https://www.youtube.com/watch?v=JPu2XQ7X5wI)  
   יוצר: Videezy. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
5. `14.mp4`: [4K Video Ultra HD Hand holding melting colorful ice cream cone FREE Stock Footage](https://www.youtube.com/watch?v=pYwYHWVwIAo)  
   יוצר: APOZH - Clips revers. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
6. `15.mp4`: [Free Stock Footage Coffee / Coffee Pouring / Coffee Bar - Royalty Free Videos - #Shorts](https://www.youtube.com/watch?v=mCcUgiBCyl4)  
   יוצר: Royalty Free Music & Videos. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
7. `16.mp4`: [Tasty Pizza Slices   Full HD   Royalty Free Stock Footage 1080p](https://www.youtube.com/watch?v=-TZE6-lnnrk)  
   יוצר: CUT VIDEO - Free Stock Footage's. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
8. `17.mp4`: [A Classic Arcade Game Machine - Free Stock Creative Commons Video](https://www.youtube.com/watch?v=xoYDHRBgkfY)  
   יוצר: Freestocks. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
9. `18.mp4`: [Close-Up Video Of Clock Ticking - Free Stock Creative Commons Video](https://www.youtube.com/watch?v=HoO5XBIeu4g)  
   יוצר: Freestocks. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
10. `19.mp4`: [Walking Feet Low Angle - Free Royalty Footage](https://www.youtube.com/watch?v=ttrHQstNeG0)  
   יוצר: footageisland. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
11. `20.mp4`: [Night Veiw Of Street , Man Walking In Street Light, Royalty Free Videos - #Shorts](https://www.youtube.com/watch?v=5txTrY_57yA)  
   יוצר: Royalty Free Music & Videos. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
12. `21.mp4`: [Cozy Campfire Night: Enjoying a Warm Drink with Friends [4K FULL HD]](https://www.youtube.com/watch?v=QIvTJc-MoMs)  
   יוצר: Insight Island. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
13. `04.mp4`: [Supermarkets Cashier 01 / Free Stock Footage (1080p)](https://www.youtube.com/watch?v=xHd8r8l74nU)  
   יוצר: 101GreenLight TV. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
14. `22.mp4`: [Kid Running in the Field Holding a Guitar](https://www.youtube.com/watch?v=GVaAq-B322E)  
   יוצר: GDK Stock Video. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
15. `23.mp4`: [Rock On! - Copyright Free Video Footage](https://www.youtube.com/watch?v=dzlszAvDjvM)  
   יוצר: Copyright Free Video Footage. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
16. `25.mp4`: [Playing acoustic guitar. Free HD video footage](https://www.youtube.com/watch?v=eh_WzSI_vV0)  
   יוצר: Unripe Content. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
17. `26.mp4`: [Guitar playing Free Stock Video](https://www.youtube.com/watch?v=In6uMhOMR5I)  
   יוצר: Chillax. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
18. `27.mp4`: [Stock Footage -  Playing Guitar](https://www.youtube.com/watch?v=LGv0naGgfac)  
   יוצר: I’m Hungry, Okaaay!. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
19. `28.mp4`: [Sun Shining Through Trees - Free Stock Creative Commons Video](https://www.youtube.com/watch?v=8S3NuPjKMbk)  
   יוצר: Freestocks. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
20. `29.mp4`: [Baking wood fired pizza. Free HD video footage](https://www.youtube.com/watch?v=f5gTSIrZjFM)  
   יוצר: Unripe Content. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
21. `30.mp4`: [Man drinking Coffee in a Cafe - Free Stock Video Download - Free Stock Video Footage](https://www.youtube.com/watch?v=nk8iEu9JBEg)  
   יוצר: Videvo. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
22. `31.mp4`: [Person Holding Game Controller - Free Stock Footage - No Copyright - 4K](https://www.youtube.com/watch?v=SUrWAinfW1k)  
   יוצר: Royalty Free Content. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
23. `32.mp4`: [Sunrise Clouds Timelapse 4K – Free Background Video (No Copyright) Ep.2](https://www.youtube.com/watch?v=tdmQ6PllHHE)  
   יוצר: SkyTimelapse. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
24. `33.mp4`: [Running  Video - Free HD Video - No Copyright.](https://www.youtube.com/watch?v=se1RDOPvA8Q)  
   יוצר: Free Copyright Videos. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
25. `34.mp4`: [counting money stock footage](https://www.youtube.com/watch?v=JW1tarBjUVY)  
   יוצר: Free Stock Footage. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
26. `35.mp4`: [Shopkeeper Reviewing Equipment Stock in a Store · Free HD Footage](https://www.youtube.com/watch?v=BwEaWPfo7CE)  
   יוצר: Anna Frank. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
27. `36.mp4`: [4K Free Stock Footage – Rain Drops on Window with Blue Light - Relaxing Aesthetic B-Roll](https://www.youtube.com/watch?v=EBNA3xw40kE)  
   יוצר: Free Stock Footage. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
28. `37.mp4`: [Closed Sign 01 / Free Stock Footage](https://www.youtube.com/watch?v=5u22Mp3ufrE)  
   יוצר: 101GreenLight TV. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).
29. `38.mp4`: [Man walk at Sunset in Clouds - Free Stock Video - Free Render Footage - 4K Video](https://www.youtube.com/watch?v=j47Ajh0ErDU)  
   יוצר: Free Render Footage. רישיון: [CC BY](https://creativecommons.org/licenses/by/4.0/).

## 5. ציר הזמן

![ציר הזמן מתחת לפעימות](artifacts/timeline.png)

| חלק | בטבלה | בסרט (שניות) | משבצות |
|---|---|---|---|
| פתיחה | 0:00 | 0.00 | 2 |
| בית 1 | 0:08 | 7.66 | 8 |
| פזמון 1 | 0:28 | 28.34 | 8 |
| בית 2 | 0:42 | 42.13 | 12 |
| פזמון 2 | 1:02 | 62.13 | 10 |
| גשר: לחנות | 1:16 | 75.91 | 10 |
| העצירה | 1:34 | 93.84 | 2 |
| סיום | 1:42 | 102.11 | 5 |

- 57 משבצות מתוך 29 קטעים. כל חלק מתחיל בפעימה הקרובה ביותר לזמן שבטבלה.
- השירה עצמה לא תמיד מתחילה בדיוק עם החלק. הגשר, למשל, מושר כבר מ-1:14.

כדי להחליף קטע משנים שורה ב-`timeline.json` ובונים מחדש:

```bash
uv run scripts/build.py
```

## 6. שכבות, מעבר וטקסט

![וידאו, שכבות, ושניהם יחד](artifacts/layers.png)

- **המעבר:** המסה אחת, אל הסיום מאחורי הזכוכית.
- **השכבות:** חלון ראווה, תווית מחיר, דפי חודשים, וספירת הכסף: 300, 600, 900.
- **ברגע העצירה:** התווית מתחלפת ל-1,200 ומתקרבת לאט.

### כתוביות

שלוש השורות הראשונות מתוך `lyrics.srt`:

```
1
00:00:09,400 --> 00:00:12,300
‏בחלון של החנות היא עמדה שם בשקט,‏

2
00:00:12,400 --> 00:00:15,200
‏גיטרה יפה מעץ אלון מבהיקה.‏

3
00:00:15,350 --> 00:00:17,800
‏על הפתק כתוב: "תשע מאות שקל",‏
```

- **התזמון:** המחשב השווה את המילים לשירה ומצא מתי כל שורה מתחילה. זו מדידה של מחשב, ולא תועדה בדיקה באוזן.
- **ההחלטה:** כתוביות צרובות בתמונה. כך רואים אותן בכל נגן, אבל אי אפשר לכבות אותן.

### כותרת הפתיחה

![לפני, באמצע הכניסה, במנוחה](artifacts/title_frames.png)

- נכנסת מימין על פעימה, ונעלמת לפני השורה הראשונה.

## 7. הוכחת סנכרון

הבדיקה קוראת את הסרטים הגמורים, לא את התוכנית:

```bash
uv run check_project.py
```

```
PASS  rough.mp4 picture length = song length  3600 frames, song 3600
PASS  rough.mp4 every cut found is on a beat  56 cuts, worst 0 frames
PASS  final.mp4 picture length = song length  3600 frames, song 3600
PASS  final.mp4 every cut found is on a beat  56 cuts, worst 0 frames
PASS  length exactly 120 s, as the user asked  120.0 s
NOTE  the course brief asks for 30-60 s; this film is 120.0 s
PASS  every part starts on the beat nearest to the user's table  worst 0.34 s, half a beat is 0.34 s
READY: 21/21 passed
```

ערכת הפתיחה של השיעור לא הייתה זמינה, ולכן סקריפט הבדיקה נכתב בפרויקט ואינו הסקריפט של הקורס.

### החלפת קטע אחד

![למעלה: הסרט. למטה: הניסוי](artifacts/swap_before_after.png)

- ניסוי: במשבצת 54 הוחלף קטע `37.mp4` בקטע `13.mp4`. אחרי הניסוי הוחזר הקטע המקורי.
- השתנתה שורה אחת ב-`timeline.json`. הקוד לא השתנה.
- רק פריימים 3270 עד 3352 השתנו. אלה בדיוק הפריימים של משבצת 54.

## 8. יומן טוקנים

| מה ביקשתי | מה יצא | בקשות | טוקנים שנכתבו | טוקנים חדשים שנקראו |
|---|---|---|---|---|
| סרט של 2:00 לפי השיר, המילים וטבלת הזמנים | הסרט, 30 כתוביות והשכבות | 4 | 49,162 | 160,450 |
| תמונות מגוונות, לפי השיר | 29 קטעים שונים | 2 | 22,591 | 60,714 |

- המספרים נלקחו מיומן השיחה עם הסוכן.
- הסוכן גם קרא שוב ושוב את אותה שיחה מהזיכרון המהיר: 9,653,091 טוקנים בשני השלבים יחד. לכן שיחה ארוכה עולה יותר, גם כשהבקשה קצרה.

## 9. איך מריצים מחדש

צריך: ffmpeg, git, uv. קטעי המקור והשיר המלא לא נמצאים במאגר. הסרט המוכן נמצא: `final.mp4`.

1. בודקים את הסביבה. השורה האחרונה צריכה להיות READY:

```bash
uv run check_env.py
```

2. מביאים את הקטעים לפי שלב 4 ב-`instructions.md`.
3. מכינים את השיר, מתוך הקובץ המלא:

```bash
uv run scripts/edit_song.py ~/Downloads/הלב_שנשאר_בקופה.mp3
uv run scripts/find_beats.py --requested 85 --until 93
```

4. בונים הכול:

```bash
uv run scripts/normalize.py
uv run scripts/render_text.py
uv run scripts/build.py
uv run check_project.py
```

הסרט המוכן הוא `final.mp4`.

## 10. מה למדנו

1. כתובית עובדת רק כשרואים בתמונה את מה שהיא אומרת, ולכן התמונות בסרט נבחרו לפי השורות בשיר.
2. צריך למדוד ולא להניח: ביקשנו 85 פעימות בדקה, בשיר נמדדו 87, והחיתוכים מדויקים כי הם יושבים על הפעימות שנמדדו.
3. מחשב יכול לבדוק שהחיתוכים על הקצב, אבל רק אדם שצופה מרגיש אם התמונות מתאימות לשיר ואם הן חוזרות על עצמן יותר מדי.

הסוכן ניסח את המשפטים, לפי ההערות וההחלטות שלנו לאורך העבודה.
