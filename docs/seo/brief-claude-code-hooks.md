# בריף: Hooks בקלוד קוד

ביטוי ראשי: claude code hooks (בעברית: הוקס בקלוד קוד, hooks מה זה)
משניים: claude code hooks examples, claude code hooks notification, claude code hooks vs skills, how claude code hooks work
(longtail.py ב-5.12.2026: 34 ביטויים באנגלית, 0 בעברית. אין מתחרה בעברית.)
כוונה: ללמוד
מה גוגל מראה: code.claude.com/docs (רשמי, למפתחים), מדריכי GitHub באנגלית. חסר: הסבר בעברית למי שלא מתכנת, עם דוגמה שאפשר לבקש מקלוד בעברית.
כותרת לגוגל: Hooks בקלוד קוד: מה זה ואיך מגדירים (בלי לתכנת)
H2: התשובה הקצרה / למה צריך / מה אפשר לאוטמט / איך מגדירים / hooks או CLAUDE.md או סקילים / שאלות נפוצות
שאלות: איך hooks עובדים? hooks או skills? איפה מגדירים? אפשר לחסום פעולה? אני לא מתכנת, זה בשבילי?
קישורים יוצאים: /article-claude-md, /article-claude-skills, /article-what-is-mcp, /guide-18, /course
קישורים נכנסים: /article-claude-md (המשפט על hook), /article-claude-code-tips, /article-claude-skills, עמוד המאמרים
עובדות (נבדק 5.12.2026, https://code.claude.com/docs/en/hooks-guide ו-/hooks):
- hooks: פקודות מוגדרות על ידי המשתמש שקלוד קוד מריץ בנקודות קבועות במחזור החיים. שליטה דטרמיניסטית: הפעולה קורית תמיד, לא תלויה בהחלטה של המודל.
- מגדירים בבלוק hooks בקובץ settings: ‎~/.claude/settings.json‎ (אישי) או .claude/settings.json (פרויקט).
- אפשר לבקש מקלוד לכתוב את ה-hook בעברית. הפקודה /hooks פותחת רשימה של מה מוגדר.
- Notification: התראה כשקלוד מחכה לאישור. PostToolUse עם matcher Edit|Write: מריץ פורמטר אחרי עריכה. PreToolUse: חוסם עריכה לפני ביצוע (exit 2), למשל קובץ .env. SessionStart עם compact: מזריק הקשר אחרי דחיסה.
- יש גם hooks שמבוססים על מודל (prompt/agent) להחלטות שדורשות שיקול דעת.
