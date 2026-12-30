# מחקר SEO – Free AI
עודכן: 2026-12-01. מתעדכן על ידי סוכן ה-SEO (`.claude/agents/seo.md`).

## מצב נוכחי
- האתר עוד לא מופיע בגוגל: חיפוש `site:free-ai.co.il` לא החזיר שום עמוד.
- לפני העבודה: לא היו sitemap, robots, canonical, תגיות שיתוף ונתונים מובנים, וב-4 עמודים חסרה כותרת H1. כל זה תוקן (`tools/seo/seo_build.py`).
- מה שנשאר: הרבה עמודים קצרים (פחות מ-250 מילים). זה מכוון לפי סגנון המדריך, ולכן מחזקים דרך מאמרים ולא דרך ניפוח הפרקים.
- הדומיין של האתר: https://free-ai.co.il (מוגדר ב-`BASE` ב-`seo_build.py`).

## צעד שרק בעל האתר יכול לעשות
- לרשום את האתר ב-Google Search Console ולשלוח את `https://free-ai.co.il/sitemap.xml`. בלי זה גוגל יכול לקחת שבועות לגלות את האתר.
- לאימות בשיטת "HTML tag", מוסיפים את הקוד שגוגל נותן לפונקציה `block()` ב-`seo_build.py`.

## תמונת השוק (חיפושים בעברית)
- **אין היום קורס חינמי בעברית לקלוד קוד.** זו ההזדמנות המרכזית שלנו.
- **מתחרים בעברית:**
  - מדריך אחד ב-Mako (Nexter).
  - סדרת מאמרים מתקדמת ב-HackerNoon (עברית).
  - תמלולי סרטונים ב-SozAI.
  - קורסים בתשלום ב-John Bryce ו-Flane (למפתחים).
- כל השאר באנגלית: Udemy, Coursera, DeepLearning.ai, DataCamp.
- רוב התוכן הקיים פונה למפתחים. לקהל "בלי לדעת לתכנת" כמעט אין תחרות.

## מה גוגל אומר על חיפוש עם AI (AI Overviews)
- גוגל מצהיר שאין טריק מיוחד ל-AI: SEO רגיל (עמוד נגיש, כותרות ברורות, תשובה קודם, אמינות) הוא מה שעובד.
- גוגל לא משתמש ב-`llms.txt`, אבל ייתכן שמנועים אחרים קוראים אותו. יצרנו אחד אוטומטית כי זה לא עולה כלום.
- נתונים מובנים עוזרים רק כשהם תואמים למה שכתוב בעמוד.

## מפת מילות מפתח (מילה ← העמוד שאחראי עליה)
| חיפוש | עמוד |
|---|---|
| קורס קלוד קוד בחינם / קורס Claude Code בעברית | /course |
| מה זה קלוד קוד / claude code מה זה / איך קלוד קוד עובד / איך נראה קלוד קוד | /article-what-is-claude-code |
| מדריך קלוד קוד / Claude Code למתחילים | /guide-1 |
| קלוד מול קלוד קוד / מה ההבדל בין Claude ל-Claude Code | /guide-2 (הכותרת כבר לא מכוונת ל"מה זה קלוד קוד") |
| איך פותחים חשבון קלוד | /guide-3 |
| התקנת קלוד קוד | /guide-4 |
| מה זה GitHub / פתיחת חשבון GitHub | /guide-5 |
| מה זה ריפו | /guide-6 |
| בחירת מודל בקלוד (Opus / Sonnet / Haiku) | /guide-9 |
| קלוד קוד מחיר / כמה עולה קלוד קוד / קלוד קוד בחינם / מחירון | /article-claude-code-price |
| מגבלות שימוש בקלוד / כמה נשאר מהמנוי | /guide-11 |
| מה זה MCP / mcp קלוד / claude mcp / mcp server / mcp מול סקיל | /article-what-is-mcp |
| קונקטורים בקלוד (איפה לוחצים) | /guide-13, /guide-17 |
| מה זה סקילים בקלוד / Claude Skills | /guide-14, /skills |
| סקילים מומלצים לקלוד / רשימת סקילים / claude skills | /article-claude-skills |
| פלאגינים לקלוד קוד | /guide-15 |
| איך לכתוב פרומפט לקלוד | /guide-18 |
| לבנות אתר בלי לדעת לתכנת | /guide-19, /guide-20 |
| גיבוי GitHub לגוגל דרייב | /article-github-backup |
| מה זה קלוד / claude ai / קלוד בעברית / קלוד איך מתחילים / האם קלוד בחינם | /article-what-is-claude |
| מה זה וייב קודינג / vibe coding מה זה / וייב קודינג קלוד / וייב קודינג בעברית | /article-vibe-coding |
| קלוד קוד או קרסר / קלוד קוד או קודקס / מה ההבדל בין קודקס לקלוד קוד / מה זה קרסר | /article-claude-code-vs-codex-cursor |
| קלוד קוד לא עובד / קלוד לא עובד / שגיאות בקלוד קוד (Overloaded, מגבלה, התחברות) | /article-claude-code-not-working |
| איך מעלים אתר לאוויר / איך להעלות אתר לאינטרנט בחינם / כמה עולה להעלות אתר / מה זה github pages | /article-website-online (המסלול עם 4CODE צעד אחרי צעד נשאר ב-/guide-20) |
| מה זה פרומפט / פרומפט מה זה / איך כותבים פרומפט טוב / איך לכתוב פרומפט נכון / פרומפט בעברית | /article-what-is-prompt (פרומפט לבניית אתר בקלוד קוד נשאר ב-/guide-18) |
| מה זה cowork / קלוד קוורק / מה ההבדל בין קלוד קוד לקלוד cowork / claude cowork free | /article-claude-code-vs-cowork |

## נתוני Google Keyword Planner (ישראל, 2026-11-18)
| ביטוי | חיפושים בחודש | תחרות | מגמה בשנה |
|---|---|---|---|
| claude | 100K–1M | נמוכה | +900% |
| claude code | 10K–100K | נמוכה | – |
| קלוד קוד | 10K–100K | נמוכה | +9,900% |
| קלוד | 10K–100K | נמוכה | +900% |
| claude ai | 10K–100K | נמוכה | – |
| claude skills | 1K–10K | נמוכה | – |
| vibe coding | 1K–10K | נמוכה | – |
| מה זה קלוד קוד | 100–1K | נמוכה | +900% |
| קלוד קוד בעברית | 100–1K | בינונית | חדש |
| קלוד קוד מחיר | 100–1K | נמוכה | חדש |
| קורס קלוד קוד | 100–1K | בינונית | חדש |
| וייב קודינג | 100–1K | נמוכה | +900% |
| פרומפט | 100–1K | נמוכה | – |
| קורס בינה מלאכותית | 100–1K | גבוהה | – |
| בניית אתר בחינם (וכל הווריאציות) | 10–1K | גבוהה | – |
| github מה זה | 10–100 | נמוכה | +900% |

מסקנות:
- "קלוד קוד" ו-"claude code" הם הלב: הרבה חיפושים, תחרות נמוכה ומגמה שמזנקת. כל העמודים המרכזיים מכוונים אליהם.
- "בניית אתר בחינם" שייך ל-Wix ודומיו: תחרות גבוהה ומעט חיפושים, ולכן לא נלחמים עליו.
- "קורס בינה מלאכותית" תחרותי. נכנסים אליו רק דרך "קורס קלוד קוד".

## כותרות שעודכנו לפי הנתונים
- /guide-2 (2026-11-18): "מה ההבדל בין קלוד לקלוד קוד? מתי משתמשים בכל אחד", כדי שלא יתחרה במאמר "מה זה קלוד קוד".
- /course: "קורס קלוד קוד (Claude Code) מאפס – בחינם ובעברית".
- /skills: "סקילים לקלוד (Claude Skills) בעברית – להורדה בחינם".
- כותרות הפרקים guide-2, 4, 5, 14 ו-16 שונו לפי מה שמחפשים (`GUIDE_TITLE` ב-`compact_site.py`).

## אשכולות זנב ארוך (מההשלמה של גוגל, 2026-11-18)
הרשימה הגולמית: `docs/seo/longtail-2026-11-18.md`.
| אשכול | ביטויים לדוגמה | עמוד |
|---|---|---|
| מחיר ומה בחינם | קלוד קוד בחינם, האם קלוד קוד חינמי, כמה עולה קלוד קוד לחודש, קלוד קוד מחירון, כמה עולה מנוי קלוד קוד | /article-claude-code-price (פורסם 2026-11-23) |
| הורדה והתקנה | קלוד קוד להורדה למחשב, קלוד קוד לווינדוס, איך להתקין קלוד קוד על המחשב, דסקטופ | /guide-4 (הכותרת עודכנה) |
| מה זה ואיך מתחילים | מה זה קלוד קוד, איך קלוד קוד עובד, איך להתחיל, איך לעבוד עם קלוד קוד | /article-what-is-claude-code (פורסם 2026-11-18) |
| השוואות | קלוד קוד או קודקס, קלוד קוד או קרסר, מה זה קרסר, מה זה קודקס | /article-claude-code-vs-codex-cursor (פורסם 2026-11-28); קלוד מול קלוד קוד נשאר ב-/guide-2 |
| ללמוד בעברית | קורס קלוד קוד בעברית, קורס חינמי, למתחילים, מומלץ, האם קלוד קוד עובד בעברית | /course + שאלות נפוצות בדף הבית |
| תקלות | קלוד קוד לא עובד, קלוד לא עובד, למה קלוד לא עובד לי, claude code error 529 | /article-claude-code-not-working (פורסם 2026-11-29) |
| וייב קודינג | מה זה וייב קודינג, קורס וייב קודינג, בעברית, וייב קודינג קלוד | /article-vibe-coding (פורסם 2026-11-25) |
| MCP | מה זה mcp, מה זה mcp server, mcp קלוד, claude mcp vs skills, claude mcp how to add | /article-what-is-mcp (פורסם 2026-11-29) |
| סקילים | סקילים קלוד, מה זה skills קלוד, סקילים מומלצים לקלוד, רשימת סקילים, איך מוסיפים סקילים | /guide-14 (מה זה) + /article-claude-skills (רשימה, פורסם 2026-11-25) + /skills |

## תור המאמרים (לפי סדר עדיפות, מעודכן לפי הנתונים)
1. ~~**מה זה קלוד קוד? הסבר פשוט למי שלא מתכנת.**~~ **פורסם 2026-11-18:** https://free-ai.co.il/article-what-is-claude-code (בריף: `docs/seo/brief-what-is-claude-code.md`). קישורים נכנסים: דף הבית, guide-1, guide-2, עמוד המאמרים.
2. ~~**כמה עולה קלוד קוד? ומה אפשר בחינם.**~~ **פורסם 2026-11-23:** https://free-ai.co.il/article-claude-code-price (בריף: `docs/seo/brief-claude-code-price.md`). קישורים נכנסים: /article-what-is-claude-code (מקטע המחיר), /guide-11, שאלות נפוצות בדף הבית, עמוד המאמרים.
3. ~~**מה זה וייב קודינג (Vibe Coding), ואיך עושים את זה עם קלוד קוד.**~~ **פורסם 2026-11-25:** https://free-ai.co.il/article-vibe-coding (בריף: `docs/seo/brief-vibe-coding.md`). קישורים נכנסים: /article-what-is-claude-code (מקטע "האם צריך לדעת לתכנת"), /guide-18, /guide-19, עמוד המאמרים.
4. ~~**10 סקילים שכדאי להתקין בקלוד (Claude Skills).**~~ **פורסם 2026-11-25:** https://free-ai.co.il/article-claude-skills (בריף: `docs/seo/brief-claude-skills.md`). קישורים נכנסים: /guide-14, /guide-16, /skills (שאלות נפוצות), עמוד המאמרים.
5. ~~**מה זה קלוד (Claude) ואיך מתחילים, בעברית.**~~ **פורסם 2026-11-26:** https://free-ai.co.il/article-what-is-claude (בריף: `docs/seo/brief-what-is-claude.md`). קישורים נכנסים: /guide-2, /guide-3, עמוד המאמרים.
6. ~~**פרומפט: מה זה ואיך כותבים פרומפט טוב לקלוד.**~~ **פורסם 2026-11-27:** https://free-ai.co.il/article-what-is-prompt (בריף: `docs/seo/brief-what-is-prompt.md`). קישורים נכנסים: /guide-18, /article-what-is-claude (צעד "כותבים בקשה ראשונה"), עמוד המאמרים.
7. ~~**קלוד קוד, קודקס או קרסר: מה ההבדל ומה מתאים למי שלא מתכנת.**~~ **פורסם 2026-11-28:** https://free-ai.co.il/article-claude-code-vs-codex-cursor (בריף: `docs/seo/brief-claude-code-vs-codex-cursor.md`). קישורים נכנסים: /article-what-is-claude-code (אחרי "איפה עובדים"), /article-claude-code-price, עמוד המאמרים.
8. ~~**קלוד קוד לא עובד? הבעיות הנפוצות ואיך פותרים אותן.**~~ **פורסם 2026-11-29:** https://free-ai.co.il/article-claude-code-not-working (בריף: `docs/seo/brief-claude-code-not-working.md`). קישורים נכנסים: /guide-4, /guide-11, /article-what-is-claude-code, עמוד המאמרים.
9. ~~**מה זה MCP, בעברית פשוטה.**~~ **פורסם 2026-11-29:** https://free-ai.co.il/article-what-is-mcp (בריף: `docs/seo/brief-what-is-mcp.md`). קישורים נכנסים: /guide-13, /article-claude-skills (שאלה על סקיל מול MCP), עמוד המאמרים.
10. ~~**איך מעלים אתר לאוויר עם קלוד קוד (בחינם).**~~ **פורסם 2026-11-30:** https://free-ai.co.il/article-website-online (בריף: `docs/seo/brief-website-online.md`). קישורים נכנסים: /guide-20, /guide-24, עמוד המאמרים.
11. ~~**מה ההבדל בין קלוד קוד לקלוד Cowork.**~~ **פורסם 2026-12-01:** https://free-ai.co.il/article-claude-code-vs-cowork (בריף: `docs/seo/brief-claude-code-vs-cowork.md`). קישורים נכנסים: /guide-2, /article-what-is-claude (מקטע "מה עושים איתו"), /article-what-is-claude-code ("איפה עובדים"), עמוד המאמרים.
12. ~~**קלוד קוד דוגמאות: 10 דברים שאפשר לבנות בלי לדעת לתכנת.**~~ **פורסם 2026-12-01:** https://free-ai.co.il/article-claude-code-examples (בריף: `docs/seo/brief-claude-code-examples.md`). קישורים נכנסים: /article-what-is-claude-code (מקטע הדוגמאות), /article-vibe-coding ("מה אפשר לבנות"), /guide-18, עמוד המאמרים.
13. ~~**קלוד קוד טיפים למתחילים.**~~ **פורסם 2026-12-02:** https://free-ai.co.il/article-claude-code-tips (בריף: `docs/seo/brief-claude-code-tips.md`). קישורים נכנסים: /article-claude-code-examples, /article-vibe-coding, /guide-18, עמוד המאמרים.
14. ~~**קלוד קוד או Base44: מה ההבדל.**~~ **פורסם 2026-12-03:** https://free-ai.co.il/article-claude-code-vs-base44 (בריף: `docs/seo/brief-claude-code-vs-base44.md`). קישורים נכנסים: /article-claude-code-vs-codex-cursor, /article-vibe-coding, עמוד המאמרים.
15. ~~**קלוד קוד אונליין: לעבוד מהדפדפן בלי להתקין.**~~ **פורסם 2026-12-03:** https://free-ai.co.il/article-claude-code-online (בריף: `docs/seo/brief-claude-code-online.md`). קישורים נכנסים: /article-what-is-claude-code, /article-claude-code-vs-base44, עמוד המאמרים.
16. ~~**מה זה CLAUDE.md.**~~ **פורסם 2026-12-04:** https://free-ai.co.il/article-claude-md ("claude md מה זה", "claude code memory"). קישורים נכנסים: /article-claude-code-tips (טיפ 7), שאלות נפוצות בדף הבית, עמוד המאמרים.
17. ~~**Hooks בקלוד קוד למי שלא מתכנת.**~~ **פורסם 2026-12-05:** https://free-ai.co.il/article-claude-code-hooks (בריף: `docs/seo/brief-claude-code-hooks.md`; "claude code hooks", 34 ביטויים באנגלית, 0 בעברית). קישורים נכנסים: /article-claude-md, /article-claude-code-examples, עמוד המאמרים.
18. ~~**קלוד קוד נגד קלוד בצ'אט ואפליקציית שולחן עבודה.**~~ **פורסם 2026-12-06:** https://free-ai.co.il/article-claude-code-vs-claude-chat (בריף: `docs/seo/brief-claude-code-vs-claude-chat.md`; longtail נכשל, הפרוקסי חוסם את גוגל). קישורים נכנסים: /article-claude-code-vs-cowork, /article-claude-code-online, עמוד המאמרים.
19. ~~**clear או compact: מתי מנקים שיחה בקלוד קוד.**~~ **פורסם 2026-12-09:** https://free-ai.co.il/article-claude-code-clear-compact (בריף: `docs/seo/brief-claude-code-clear-compact.md`; "claude code clear vs compact", 0 ביטויים בעברית). קישורים נכנסים: /article-claude-code-tips (טיפ 4), /article-claude-md, עמוד המאמרים.
20. ~~**Subagents בקלוד קוד: מה זה ואיך יוצרים.**~~ **פורסם 2026-12-10:** https://free-ai.co.il/article-claude-code-subagents (בריף: `docs/seo/brief-claude-code-subagents.md`; "claude code subagents", ביטוי אחד בעברית). קישורים נכנסים: /article-claude-code-clear-compact, /article-claude-code-hooks, עמוד המאמרים.
21. ~~**/init בקלוד קוד: יצירת CLAUDE.md לפרויקט קיים.**~~ **פורסם 2026-12-11:** https://free-ai.co.il/article-claude-code-init (בריף: `docs/seo/brief-claude-code-init.md`; "claude code init", 0 ביטויים בעברית). קישורים נכנסים: /article-claude-md, /article-claude-code-subagents, עמוד המאמרים.
22. ~~**חלון ההקשר (context window) ומה אומר 1M.**~~ **פורסם 2026-12-12:** https://free-ai.co.il/article-claude-context-window ("claude context window", "claude 1m context"; אין ביטויים בעברית). קישורים נכנסים: /article-claude-code-clear-compact, /article-claude-md, עמוד המאמרים.
23. **תור חדש לפי מה שמחפשים בגוגל (מחקר זנב ארוך 2026-12-12, הרשימה הגולמית: `docs/seo/longtail-2026-12-12.md`).** הנושאים הטכניים הקודמים (חלון הקשר, agent teams) ירדו מהתור: אין עליהם חיפושים בעברית.
24. ~~**מה זה סוכן AI, ואיך בונים אחד עם קלוד (בלי לתכנת).**~~ **פורסם 2026-12-13:** https://free-ai.co.il/article-what-is-ai-agent (בריף: `docs/seo/brief-what-is-ai-agent.md`; ראשי "מה זה סוכן ai", זנב: איך בונים סוכן ai, בקלוד, בעברית, בחינם, בוואטסאפ). קישורים נכנסים: /article-claude-code-subagents, /article-what-is-claude, עמוד המאמרים. הבא בתור: 25 (קלוד או ChatGPT).
25. ~~**קלוד או ChatGPT: מה ההבדל ומה לבחור.**~~ **פורסם 2026-12-14:** https://free-ai.co.il/article-claude-vs-chatgpt (בריף: `docs/seo/brief-claude-vs-chatgpt.md`; ראשי "קלוד או chatgpt", זנב: מה עדיף קלוד או chatgpt, claude vs chatgpt free/pricing). קישורים נכנסים: /article-what-is-claude, /article-claude-code-vs-codex-cursor, עמוד המאמרים. הבא בתור: 26 (בניית אתר עם AI).
26. ~~**בניית אתר עם AI בחינם ובעברית (עם קלוד קוד).**~~ **פורסם 2026-12-15:** https://free-ai.co.il/article-build-website-with-ai (בריף: `docs/seo/brief-build-website-with-ai.md`; ראשי "בניית אתר עם ai", זנב: בחינם, בעברית, באמצעות ai). קישורים נכנסים: /article-claude-vs-chatgpt, /article-what-is-claude, עמוד המאמרים. הבא בתור: 27 (בניית אפליקציה עם AI).
27. ~~**בניית אפליקציה עם AI בלי לדעת לתכנת.**~~ **פורסם 2026-12-15:** https://free-ai.co.il/article-build-app-with-ai (בריף: `docs/seo/brief-build-app-with-ai.md`; ראשי "בניית אפליקציה עם ai", זנב: בחינם, באמצעות ai, איך ליצור אפליקציה עם ai). קישורים נכנסים: /article-build-website-with-ai, /article-what-is-claude, /article-what-is-claude-code, עמוד המאמרים. הבא בתור: 28 (סוכן AI בוואטסאפ).
28. ~~**קלוד בעברית: האם עובד, בחינם, ימין לשמאל.**~~ **פורסם 2026-12-16:** https://free-ai.co.il/article-claude-in-hebrew (בריף: `docs/seo/brief-claude-in-hebrew.md`; ראשי "קלוד בעברית", אשכול של 23 ביטויים מול 4 לוואטסאפ, לכן הקדמנו אותו). קישורים נכנסים: /article-build-website-with-ai, /article-what-is-claude, עמוד המאמרים. הבא בתור: 29 (סוכן AI בוואטסאפ). **עודכן 2026-12-24:** נוספו "מה זה" ו"איך מתחילים" לפי GSC (קלוד, קלווד, קלואד).
33. ~~**מה זה Claude Design, ואיך משתמשים בו.**~~ **פורסם 2026-12-17:** https://free-ai.co.il/article-what-is-claude-design (בריף: `docs/seo/brief-what-is-claude-design.md`; ראשי "מה זה claude design", אשכול של 88 ביטויים, רובם באנגלית. האתר העצמאי נסגר ב-14.12.2026 והכלי עבר לתוך קלוד). קישורים נכנסים: /article-build-website-with-ai, /article-claude-vs-chatgpt, עמוד המאמרים. הבא בתור: 28ב (סוכן AI בוואטסאפ). **עודכן 2026-12-27:** נוספו הכתיב העברי "קלוד דיזיין" (בכותרת, H1, פתיחה ושאלות) ושאלות מהזנב: כמה עולה, איך עובדים, ההבדל מקלוד, צריך להוריד ב-Windows/Mac; מקטע ייצוא ושליחה.
36. ~~**קלוד דואט: מה זה, כמה עולה ואיך מתחילים.**~~ **פורסם 2026-12-20:** https://free-ai.co.il/article-claude-duet (בריף: `docs/seo/brief-claude-duet.md`; ראשי "קלוד דואט", זנב: מה זה קלוד דואט, סוכן ai אישי, איך מפעילים סוכן ai; מוצר חדש שהוצא מתצוגה מקדימה ב-10.12). קישורים נכנסים: /article-what-is-ai-agent, /article-what-is-claude, עמוד המאמרים. הבא בתור: 32 (תמונות וסרטונים בקלוד) או 28ב.
29. ~~**סוכן AI לעסק קטן: מה הוא יכול לעשות בשבילך.**~~ **פורסם 2026-12-21:** https://free-ai.co.il/article-ai-agent-for-business (בריף: `docs/seo/brief-ai-agent-for-business.md`; ראשי "סוכן ai לעסק", אשכול של 6 ביטויים; זנב: לעסקים, מחיר, לעסקים קטנים, צ'אטבוט, אוטומציה ai לעסקים). קישורים נכנסים: /article-what-is-ai-agent, /article-what-is-claude, עמוד המאמרים. הבא בתור: 28ב (סוכן AI בוואטסאפ, 5 ביטויים) או אוטומציה עם AI (7 ביטויים, אשכול חדש).
37. ~~**אוטומציה עם AI: איך מפעילים משימות לבד עם קלוד.**~~ **פורסם 2026-12-22:** https://free-ai.co.il/article-ai-automation (בריף: `docs/seo/brief-ai-automation.md`; ראשי "אוטומציה עם ai", זנב: אוטומציה ai לעסקים, כלי אוטומציה ai, קורס אוטומציה ai, אוטומציה עסקית ai; n8n הוא אשכול נפרד של 101 ביטויים שלא נכתב כי אין עליו מקור של Anthropic). קישורים נכנסים: /article-what-is-claude, /article-what-is-ai-agent, עמוד המאמרים. הבא בתור: 28ב (סוכן AI בוואטסאפ, 5 ביטויים) או n8n עם קלוד (אם יימצא מקור רשמי).
38. ~~**קלוד דואט או Muse (מיוז): מה ההבדל.**~~ **הוסר ב-2026-12-23 לבקשת בעל האתר, לא לפרסם שוב.**
28ב. ~~**סוכן AI בוואטסאפ: מה זה ואיך יוצרים אחד.**~~ **פורסם 2026-12-22:** https://free-ai.co.il/article-whatsapp-ai-agent (בריף: `docs/seo/brief-whatsapp-ai-agent.md`; ראשי "סוכן ai בוואטסאפ", 5 ביטויים; אין חיבור רשמי, הערוצים הרשמיים הם Telegram/Discord/iMessage). קישורים נכנסים: /article-what-is-ai-agent, /article-what-is-claude, עמוד המאמרים. הבא בתור: 34 (וייב קודינג לילדים, ביטוי אחד בלבד, חלש) או חיפוש אשכול חדש בזנב ארוך.
30. **קלוד בעברית: האם הוא עובד טוב בעברית, ואיך מסדרים ימין לשמאל.** ביטויים: האם קלוד עובד בעברית, קלוד בעברית rtl, קלוד בעברית מימין לשמאל, צאט קלוד בעברית, יש קלוד בעברית.
31. ~~**קלוד בחינם: מה מקבלים בתוכנית החינמית ומתי זה נגמר.**~~ **פורסם 2026-12-18:** https://free-ai.co.il/article-claude-free (בריף: `docs/seo/brief-claude-free.md`; ראשי "קלוד בחינם", אשכול של 12 ביטויים, הגדול ביותר בעברית שלא כיסינו). קישורים נכנסים: /article-what-is-claude, /article-claude-in-hebrew, עמוד המאמרים. הבא בתור: 28ב (סוכן AI בוואטסאפ; רק 4 ביטויים, לכן שוקלים קודם 35: claude code vs copilot, 41 ביטויים רובם באנגלית).
32. ~~**האם קלוד יודע ליצור תמונות וסרטונים?**~~ **פורסם 2026-12-21:** https://free-ai.co.il/article-can-claude-create-images (בריף: `docs/seo/brief-claude-images-videos.md`; ראשי "האם קלוד יכול ליצור תמונות", אשכול של 29 ביטויים (14 תמונות, 15 סרטונים); זנב: קלוד יצירת תמונות, קלוד עריכת תמונות, האם קלוד יכול ליצור סרטונים, קלוד עריכת סרטונים). קישורים נכנסים: /article-what-is-claude, /article-what-is-claude-design, /article-claude-free, עמוד המאמרים. הבא בתור: 28ב (סוכן AI בוואטסאפ, 5 ביטויים) או 29 (סוכן AI לעסק, 6 ביטויים).
38. ~~**הורדת קלוד למחשב: איך מורידים ומתקינים את האפליקציה.**~~ **פורסם 2026-12-23:** https://free-ai.co.il/article-download-claude-desktop (בריף: `docs/seo/brief-download-claude-desktop.md`; ראשי "הורדת קלוד למחשב", אשכול של כ-36 ביטויים ב-5 זרעים: קלוד למחשב להורדה, אפליקציית קלוד למחשב, איך מורידים קלוד למחשב, קלוד קוד למחשב, קלוד לאייפון). קישורים נכנסים: /article-what-is-claude, /article-claude-free, /article-claude-quick-write, עמוד המאמרים. הבא בתור: 34 (וייב קודינג לילדים, ביטוי אחד, חלש) או חיפוש אשכול חדש בזנב ארוך.
34. **וייב קודינג לילדים: איך ילד בונה משחק עם AI.** ביטויים: וייב קודינג לילדים.
35. ~~**קלוד קוד או GitHub Copilot.**~~ **פורסם 2026-12-18:** https://free-ai.co.il/article-claude-code-vs-copilot (בריף: `docs/seo/brief-claude-code-vs-copilot.md`; ראשי "claude code vs copilot", אשכול של 41 ביטויים, רובם באנגלית). קישורים נכנסים: /article-claude-code-vs-codex-cursor, /article-claude-code-price, עמוד המאמרים. מחירי Copilot לא נכתבו כי לא אומתו באתר רשמי. הבא בתור: 32 (קלוד ויצירת סרטונים, 5 ביטויים) או 28ב (סוכן AI בוואטסאפ, 4 ביטויים).
16. ~~**Whisper: תמלול שיחה או הקלטה בחינם ובעברית.**~~ **פורסם 2026-12-02:** https://free-ai.co.il/article-whisper ("whisper", "תמלול שיחה", "תמלול הקלטה לטקסט"). קישורים נכנסים: עמוד המאמרים.

## עובדות שנבדקו (מקור רשמי)
- 2026-11-18, https://claude.com/pricing: Free בלי קלוד קוד; Pro 20$ לחודש בתשלום חודשי (17$ בשנתי); Max 100$; Ultra 200$. כולם חוץ מ-Free כוללים קלוד קוד.
- 2026-11-18, https://code.claude.com/docs/en/overview: קלוד קוד עובד בטרמינל, בתוסף לעורך קוד, באפליקציה למחשב (Mac, Windows), בדפדפן (claude.ai/code) ובאפליקציה לטלפון. האפליקציה למחשב כוללת אותו ודורשת מנוי בתשלום.

- 2026-11-23, https://claude.com/pricing: Free בלי קלוד קוד; Pro 20$ (17$ בשנתי, 200$ מראש); Max 100$, פי 5 מ-Pro; Ultra 200$, פי 10 שבועי מ-Pro ובלי מגבלת 5 שעות. Team: רגיל 25$/20$ למושב, Premium 125$/100$, 2–150 אנשים. Enterprise: 20$ למושב בשנתי, מינימום 20, ועוד שימוש לפי API. כולם כוללים קלוד קוד.
- 2026-11-23, https://code.claude.com/docs/en/costs: בחברות שמשלמות לפי שימוש, ממוצע של כ-13$ למפתח ליום עבודה ו-150–250$ בחודש.

- 2026-11-25, https://www.anthropic.com/research/impact-software-development: Anthropic מתארת וייב קודינג כתיאור התוצאה במילים, כשה-AI מטפל בפרטים; 79% מהשיחות בקלוד קוד סווגו כ"אוטומציה" (הכלי מבצע לבד).
- 2026-11-25, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview: סקילי הקבצים (Excel, Word, PowerPoint, PDF) עובדים ב-claude.ai, לא בקלוד קוד. https://support.claude.com/en/articles/12512180-using-skills-in-claude: סקילים זמינים בכל המסלולים, גם Free, עם יצירת קבצים מופעלת.

- 2026-11-26, https://support.claude.com/en/articles/8114491-get-started-with-claude: קלוד בדפדפן (claude.ai), ב-Mac ו-Windows וב-iOS ו-Android; מגיל 18; רק במדינות נתמכות; ב-Free מגבלה שמתאפסת כל 5 שעות.
- 2026-11-26, https://claude.com/pricing: Free כולל צ'אט בכל המכשירים, חיפוש באינטרנט, יצירת קבצים, זיכרון, חיבור אפליקציות ו-Artifacts, מגבלה כל 5 שעות ובכל שבוע.
- 2026-11-26, https://platform.claude.com/docs/en/about-claude/models/overview: הדגמים החדשים Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2.
- 2026-11-26, https://support.claude.com/en/articles/10769299-how-to-use-claude-in-your-preferred-language: אין עברית בשפות הממשק, אבל אפשר לכתוב לקלוד בכל שפה.

- 2026-11-27, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices: הוראות ברורות ומפורשות; קלוד כמו עובד חדש ומבריק בלי הקשר; מבחן העמית; להסביר למה; דוגמאות; לציין צורה; תפקיד במשפט אחד; להגיד מה כן במקום מה לא.
- 2026-11-27, https://claude.com/resources/articles/best-practices-for-prompt-engineering: להתחיל מדוגמה אחת; רשות להגיד "לא יודע"; הפרומפט הראשון כמעט אף פעם לא מושלם.

- 2026-11-28, https://code.claude.com/docs/en/vs-code: יש כפתור "Install for Cursor", והתוסף מותקן גם בעורכים אחרים שמבוססים על VS Code. https://code.claude.com/docs/en/overview: האפליקציה למחשב דורשת מנוי בתשלום. https://claude.com/pricing: Pro 20$ (17$ בשנתי), Max 100$, Ultra 200$, Free בלי קלוד קוד.

- 2026-11-29, https://code.claude.com/docs/en/troubleshooting: `/doctor` בודק התקנה והגדרות ומציע תיקונים; `claude doctor` כשלא נפתח; `/feedback` לדיווח; `/compact` כשהעבודה כבדה. https://code.claude.com/docs/en/errors: הודעת מגבלה מציינת שעת איפוס; `/usage`; באפליקציה Auto-continue when limits reset; 529 Overloaded הוא עומס זמני ולא נספר במכסה; status.claude.com. https://code.claude.com/docs/en/troubleshoot-install: `/logout` ו-`/login`, שעון המחשב, Git for Windows או PowerShell.

- 2026-12-03, https://claude.com/pricing: Pro 20$ (17$ שנתי), Max 100$, Ultra 200$, Free בלי קלוד קוד. https://code.claude.com/docs/en/overview: קלוד קוד בטרמינל, IDE, אפליקציה ודפדפן. Base44 (docs.base44.com): בנייה בצ'אט, קרדיטים, דומיין ותשלומים; בלי מחירים.

- 2026-12-02, https://code.claude.com/docs/en/best-practices ו-/common-workflows: בקשה ספציפית חוסכת סבב תיקונים; Esc עוצר ושומר; /rewind או Esc פעמיים מחזיר; /clear בין משימות; Shift+Tab ל-plan mode; /init יוצר CLAUDE.md; claude --continue ו-/resume.

- 2026-11-29, https://www.anthropic.com/news/model-context-protocol: MCP פורסם כקוד פתוח ב-25 בנובמבר 2024. https://claude.com/resources/articles/what-is-model-context-protocol: "USB-C for LLMs"; בקלוד שרתי MCP מוכנים נקראים Connectors. https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp: קונקטורים מותאמים בכל התוכניות, ב-Free רק אחד; Customize > Connectors. https://code.claude.com/docs/en/mcp: `/mcp`, `claude mcp add`; לחבר רק שרתים שסומכים עליהם.

- 2026-11-30, https://support.claude.com/en/articles/9547008-share-artifacts: משתפים Artifact בכפתור Share ← Who has access ← Anyone with the link (בישנים: Publish), גם ב-Free; ברוב המקרים נפתח בלי חשבון; אי אפשר לשנות שיתוף באפליקציות לטלפון. https://code.claude.com/docs/en/artifacts: Artifact הוא דף אחד בלי backend. https://claude.com/marketplace/plugins/vercel: תוסף Vercel לקלוד קוד, הפקודה `/deploy`.

- 2026-12-01, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork: Cowork בנוי על אותה ארכיטקטורה של קלוד קוד, בלי טרמינל; רק במנויים בתשלום (Pro, Max, Ultra, Team, Enterprise); קבצים מקומיים רק בתיקיות שחוברו; רץ בסביבה מבודדת בשרתי Anthropic; /schedule; אישור לפני מחיקה סופית. https://claude.com/product/cowork: Cowork גומר מכסה מהר יותר מצ'אט; תוספים עובדים בצ'אט, בקלוד קוד וב-Cowork. https://claude.com/resources/articles/cowork-is-now-claude: מ-16 בספטמבר 2026 Cowork והצ'אט מתאחדים (Pro/Max/Ultra, Enterprise 23.10, Team 12.11, Free בהמשך).

- 2026-12-01, https://claude.com/blog/how-anthropic-teams-use-claude-code: עורכי דין ב-Anthropic בנו מערכת "phone tree" שמפנה לעורך הדין הנכון; השיווק מעבד CSV של מאות מודעות ומייצר גרסאות חדשות; אנשי דאטה בונים אפליקציות React בלי לדעת TypeScript. https://support.claude.com/en/articles/14553517-claude-code-common-developer-use-cases: 10 שימושים נפוצים, כולם למפתחים.

- 2026-12-06, https://support.claude.com/en/articles/14554922-claude-code-user-faq: קלוד קוד הוא סוכן שקורא קבצים, עורך ומריץ פקודות; לשונית Code באפליקציה, וגם טרמינל ועורך קוד; צ'אט לשיחות. https://code.claude.com/docs/en/desktop-quickstart: האפליקציה כוללת אותו בלי Node.js או CLI; דורש Pro, Max, Ultra, Team או Enterprise.

## מקורות המחקר
- https://www.mako.co.il/nexter-guide/Article-26bc2c1c2fa6c91026.htm
- https://hackernoon.com/lang/he/navigating-claude-code-the-full-workflow
- https://www.johnbryce.co.il/?p=46320
- https://www.flane.co.il/course/masterclass-asecc
- https://previsible.io/seo-ai-news/google-published-its-first-guide-to-ai-search-optimization/
- https://www.digitalthriveai.com/en-ca/resources/seo/google-says-normal-seo-works-for-ranking-in-ai-overviews-and-llms-txt-wont-be-used/

- 2026-12-02, Whisper: קוד פתוח של OpenAI (github.com/openai/whisper); whisper-1 ב-API עולה 0.006$ לדקה; ivrit.ai מפרסמת מודלים עבריים (ivrit-ai/whisper-large-v3-turbo-ct2); Buzz אפליקציה חינמית ל-Windows/Mac שמריצה Whisper מקומית.

- 2026-12-03, https://code.claude.com/docs/en/web-quickstart: ענן ב-Pro, Max, Ultra, Team; claude.ai/code; GitHub; ממשיך לרוץ אחרי סגירת הלשונית; נספר במכסה בלי חיוב נפרד על ה-VM.

- 2026-12-04, https://code.claude.com/docs/en/memory: CLAUDE.md נקרא בתחילת כל שיחה; /init יוצר טיוטה; מומלץ עד 200 שורות; מיקומים: ./CLAUDE.md, ~/.claude/CLAUDE.md, CLAUDE.local.md; /context בודק טעינה; זיכרון אוטומטי פעיל כברירת מחדל ונערך ב-/memory; שניהם הקשר ולא אכיפה (לאכיפה: hook).

- 2026-12-05, https://code.claude.com/docs/en/hooks-guide: hooks הם פקודות שקלוד קוד מריץ בנקודות קבועות במחזור החיים, שליטה דטרמיניסטית; מוגדרים ב-settings.json (‎~/.claude או .claude בפרויקט); /hooks מציג מה מוגדר; Notification, PostToolUse, PreToolUse (exit 2 חוסם), SessionStart עם compact.

- 2026-12-09, https://code.claude.com/docs/en/commands, /best-practices, /context-window: /clear שיחה חדשה ריקה (חזרה עם /resume), /compact מסכם ואפשר להוסיף מיקוד, /context מראה מה ממלא; דחיסה אוטומטית לפני שהחלון מתמלא; CLAUDE.md בשורש נטען מחדש מהדיסק אחרי דחיסה.

- 2026-12-10, https://code.claude.com/docs/en/sub-agents ו-/agent-teams: סוכן משנה רץ בחלון הקשר משלו עם הנחיה, כלים והרשאות משלו, וחוזר סיכום; נספר באותה מכסה; מובנים Explore, Plan, general-purpose; יוצרים בקובץ ב-.claude/agents/ או ~/.claude/agents/ (חובה name ו-description); קלוד בוחר לפי ה-description; agent teams ניסיוני, כבוי כברירת מחדל ויקר יותר.

- 2026-12-11, מקרה אמיתי של בעל האתר (Windows, אפליקציית Claude מ-Microsoft Store): עברית ראשונה ברשימת השפות גורמת ל---lang=he והחלון מימין לשמאל; תיקון בקיצור דרך ל-claude-desktop.exe עם --lang=en-US --force-ui-direction=ltr; force-ui-direction לבד לא מספיק.

- 2026-12-11, https://code.claude.com/docs/en/memory ו-/commands: /init קורא את הפרויקט ויוצר CLAUDE.md (בנייה, בדיקות, כללים); אם כבר קיים מציע שיפורים ולא דורס; CLAUDE_CODE_NEW_INIT=1 למצב אינטראקטיבי (שואל מה להקים, סורק עם subagent, מציג הצעה); קורא כללי Cursor ו-Copilot; הקובץ ב-./CLAUDE.md או ./.claude/CLAUDE.md.

- 2026-12-12, https://code.claude.com/docs/en/context-window ו-https://platform.claude.com/docs/en/build-with-claude/context-windows: החלון הוא כל מה שקלוד רואה (הוראות, קבצים, תשובות, כלים); לדגמים מסוימים 200K ולאחרים 1M (בין היתר Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2); דיוק יורד ככל שהחלון מתמלא; /context, /compact, /clear; כיווץ אוטומטי; זמינות לפי מנוי בעמוד model-config (לא נבדק).

- 2026-12-16, **פורסם:** https://free-ai.co.il/article-claude-usage-credits (מנוי, מכסה וקרדיטים בקלוד). הנושא עלה משאלות חוזרות בקבוצות פייסבוק על קרדיטים שנגמרים מהר. קישור נכנס: /article-claude-code-price. עובדות שנבדקו בדפים הרשמיים: Max 20x נקרא היום Ultra (פי 10 שבועי, בלי מגבלת 5 שעות לחשבון מאומת); "Extra usage" נקרא Usage credits, מחויב במחירון ה-API, עם תקרה חודשית, פג אחרי 12 חודשים לרכישות מ-7.12.2026; Max ו-Ultra כוללים יתרת API חודשית (100$/200$) שלא מכסה קלוד קוד.

- 2026-12-17, https://support.claude.com/en/articles/14604416-get-started-with-claude-design ו-https://www.anthropic.com/news/claude-design-anthropic-labs ו-https://support.claude.com/en/articles/17440474: Claude Design הושק 17.4.2026 כתצוגה מקדימה; היום זמין בכל המסלולים כולל Free, דולק כברירת מחדל, כתבנית ארטיפקט (שיחה, לשונית Artifacts, /design בקלוד קוד, אפליקציית טלפון); האתר העצמאי נסגר ב-14.12.2026; מערכות עיצוב לא ב-Free; שלוש דרכי תיקון: שיחה, הערות, עריכה על הלוח; /design-sync; ייצוא PPTX או Canva.

- 2026-12-20, https://claude.com/product/claude-duet, https://support.claude.com/en/articles/17631495-get-started-with-claude-duet: Duet סוכן אישי באפליקציה נפרדת; כלול ב-Pro, Max, Ultra, Team בלי תוספת (לא Free; Enterprise בבטא פרטית); iOS, Android, Mac, claude.ai/duet; מחשב וענן משלו; Opus 5.5 כברירת מחדל; אסור מסחר והעברת כספים; 153 מדינות כולל ישראל, לא EEA/בריטניה/שווייץ; עברית לא מוזכרת.

- 2026-12-20, https://support.claude.com/en/articles/18981055 ו-https://claude.com/changelog/dictate-with-quick-write: Quick write בבטא מ-17.12.2026 ב-Free, Pro, Max, Ultra (לא Team/Enterprise); macOS 14+, Windows, Linux X11; גרסה 19.28495.0+; Settings > Desktop app > Quick write > Dictate anywhere; מקשים: Command ימני / Ctrl ימני להקלדה, Command+Option ימניים / Ctrl+Shift ימניים לבקשה בקול, Option / Alt ימני לבקשה בכתב; Clean up dictation דולק כברירת מחדל; אודיו לא נשמר; לא בטרמינל ובשדות סיסמה; עברית לא מוזכרת רשמית.
- 2026-12-21, https://platform.claude.com/docs/en/build-with-claude/vision, https://claude.com/changelog, https://claude.com/pricing: קלוד "image understanding model only", לא יוצר ולא עורך תמונות; קורא JPEG, PNG, GIF, WebP (GIF מונפש: פריים ראשון), עד 10MB ב-claude.ai; Claude Motion זמין ב-Team ו-Enterprise מ-17.12.2026; קלוד רואה תמונות שחוזרות מחיבור MCP (בטא ב-API, 18.12.2026); ב-Free: Artifacts, Claude Design, Slides, Docs, Sheets, Whiteboards.

- 2026-12-23, https://support.claude.com/en/articles/10065433-installing-claude-desktop ו-https://claude.com/download ו-https://code.claude.com/docs/en/desktop-quickstart: אפליקציית Claude Desktop ל-macOS (13 ומעלה, קובץ אחד לאינטל ולאפל), Windows (10 ומעלה, x64 ו-ARM64, גם ב-Microsoft Store) ולינוקס (בטא, Ubuntu 22.04 / Debian 12 ומעלה, apt); זמינה בכל המסלולים כולל Free; Chat בכולם, Claude Code ו-Cowork במסלולים בתשלום; ההיסטוריה, הפרויקטים והזיכרון מסונכרנים בין מחשב, דפדפן וטלפון.

- 2026-12-24, **עודכן (לא נכתב מאמר חדש):** https://free-ai.co.il/article-what-is-claude-code. ביטוי ראשי: "מה זה claude code" (GSC: 99 חשיפות, מיקום 59.3). זנב: מה זה claude code cli, claude code למתחילים, קלודקוד, קלוד קוד, קורס claude code. נוספו: כותרת ו-H1 עם Claude Code, מקטע "Claude Code, קלודקוד, CLI: אותו דבר", ושלוש שאלות נפוצות. הבא בתור: ללא שינוי.

- 2026-12-24: עודכן /article-what-is-mcp (ריצת SEO אוטומטית, GSC: mcp מה זה, 29 חשיפות, מיקום 85). נוספו מקטעים 'מה זה MCP בבינה מלאכותית' ו'מה זה MCP בקלוד קוד' ושתי שאלות נפוצות ('מה זה mcp בקיצור', 'מה זה MCP בקלוד קוד'). בלי מאמר כפול.
- 2026-12-24: פורסם /article-search-console-mcp (בקשת בעל האתר; בריף: docs/seo/brief-search-console-mcp.md). מקורות משניים בלבד, גוגל לא תיעדה את השרת. קישורים נכנסים: /article-google-search-console, /article-what-is-mcp. לבדוק שוב כשגוגל תכריז או תתעד.
- 2026-12-24: נכתב מחדש /article-search-console-mcp (בקשת בעל האתר: פרקטי, בלי הסתייגויות). חוברו בפועל sites_list ו-query מול free-ai.co.il, והטבלאות במאמר הן נתוני אמת (24.11-21.12). צעדי ה-OAuth ממדריכים ומ-Claude Help Center, לא נוסו מחדש.


- 2026-12-24: עודכן /article-claude-skills (במקום מאמר חדש) לפי GSC+Trends על "claude skills": נוספו "איך בונים סקיל בעצמכם", תיקיית הסקילים, וסקיל מול פקודה. מקור: code.claude.com/docs/en/skills.

- 2026-12-24: פורסם /article-claude-meta-ads (בקשת בעל האתר; בריף: docs/seo/brief-claude-meta-ads.md). קישורים נכנסים: article-what-is-mcp, article-what-is-ai-agent, article-claude-skills. הבא בתור: ללא שינוי.
- 2026-12-25, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork ו-https://claude.com/product/cowork: Cowork רץ בענן; משימות מתחילות בדסקטופ, באתר או בטלפון (Pro, Max, Ultra, Team; Enterprise כשבעלים מפעיל); דפדפן פנימי בצד בדסקטופ (Pro, Max, Ultra, Team); חלקים שרצים במקביל; משימות מתוזמנות. עודכן המאמר /article-claude-code-vs-cowork (ביטוי ראשי: claude cowork / מה זה claude cowork) במקום מאמר חדש.

- 2026-12-29: פורסם /article-muse-vs-claude, באישור בעל האתר אחרי שראה אותו (שאלה מקבוצת פייסבוק; בריף: docs/seo/brief-muse-vs-claude.md). ביטוי ראשי: מיוז או קלוד. זנב: מיוז מה זה, muse מחיר, muse בעברית. קישורים נכנסים: article-what-is-ai-agent, article-claude-duet, article-what-is-claude-code. המאמר "קלוד דואט או מיוז" נשאר מוסר. מיוז נפתח בישראל ב-17.12.2026 לפי העיתונות; מטא לא פרסמה מחיר בשקלים. לבדוק שוב כשתפרסם.

- 30.12.2026: פורסם article-claude-chrome-extension (תוסף קלוד לכרום: מה הוא עושה ואיך מתקינים). ביטוי ראשי: תוסף קלוד לכרום. זנב: התקנת/הורדת תוסף קלוד לכרום, תוסף קלוד קוד לכרום. מקשרים אליו: what-is-claude, claude-duet, download-claude-desktop. הבא בתור: Trends breakout נוסף אם יופיע.
