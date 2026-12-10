# בריף: subagents בקלוד קוד

ביטוי ראשי: claude code subagents (סוכני משנה בקלוד קוד, subagent מה זה)
משניים (longtail.py ב-10.12.2026): claude code sub agents, claude code sub agents tutorial, claude code subagents examples, how to create claude code sub agents, claude code subagents vs skills, claude code subagents mcp, claude code subagents pricing. בעברית: ביטוי אחד בלבד ("סוכנים בקלוד קוד").
כוונה: ללמוד
מה גוגל מראה: התיעוד הרשמי של Anthropic, מדריכים באנגלית (Medium, DEV, HackerNoon). חסר: הסבר בעברית, בדימוי פשוט, למי שלא מתכנת.
כותרת לגוגל: Subagents בקלוד קוד: מה זה ואיך יוצרים
H2: התשובה הקצרה / איך זה עובד / מי כבר קיים / איך יוצרים אחד / מתי כדאי / שאלות נפוצות
קישורים יוצאים: /article-claude-md, /article-claude-code-hooks, /article-claude-code-clear-compact, /article-claude-code-price, /guide-14, /course
קישורים נכנסים: /article-claude-code-clear-compact, /article-claude-code-hooks, עמוד המאמרים
עובדות (נבדק 10.12.2026, https://code.claude.com/docs/en/sub-agents):
- סוכן משנה רץ בחלון הקשר משלו, עם הנחיה, כלים והרשאות משלו; רק סיכום חוזר לשיחה הראשית. הבקשות נספרות באותה מכסה.
- מובנים: Explore (חיפוש וקריאה, בלי עריכה), Plan, general-purpose.
- יוצרים בבקשה לקלוד או בקובץ Markdown ב-.claude/agents/ (לפרויקט) או ~/.claude/agents/ (לכל הפרויקטים). חובה name ו-description; אפשר tools ו-model.
- קלוד מחליט מתי להעביר משימה לפי ה-description.
- agent teams: ניסיוני, כבוי כברירת מחדל (https://code.claude.com/docs/en/agent-teams), עלות גבוהה יותר.
