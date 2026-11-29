# בריף: מה זה MCP
נכתב: 2026-11-29. עמוד: /article-what-is-mcp.

**ביטוי ראשי:** מה זה MCP (השלמה אוטומטית בעברית).

**ביטויים משניים (longtail, 2026-11-29):**
- מה זה mcp בהקשר של ai / מה זה פרוטוקול mcp / מה זה חיבור mcp
- מה זה mcp server / mcp servers
- mcp קלוד / claude mcp / claude code mcp
- claude mcp vs connectors / claude mcp vs skills / claude mcp vs plugin
- claude mcp how to add / how to connect / how to use mcp in claude
- claude mcp pricing
- claude mcp windows / mac

**כוונה:** ללמוד.

**מה גוגל מראה היום (WebSearch, 2026-11-29):**
1. anthropic.com: ההכרזה המקורית מנובמבר 2024, באנגלית ולמפתחים.
2. claude.com: "What is Model Context Protocol", באנגלית, עם הדימוי של USB-C.
3. בעברית: כמעט כלום. אין עמוד שמסביר MCP למי שלא מתכנת ומחבר את זה לכפתור Connectors שבקלוד.

**הזווית שלנו:** MCP = שקע אחיד. ב-claude.ai ובאפליקציה קוראים לזה Connectors, ומחברים בלחיצה. טבלה: MCP מול סקיל מול פלאגין. ובסוף, למי שבקלוד קוד: הפקודה אחת.

**כותרת לגוגל:** מה זה MCP? הסבר פשוט בעברית, ואיך מחברים אותו לקלוד
**תיאור:** מה זה MCP (Model Context Protocol) בעברית פשוטה: איך הוא מחבר את קלוד ל-Gmail, Notion ו-GitHub, מה ההבדל בינו לבין סקיל, והאם זה עולה כסף.
**H1:** מה זה MCP? הסבר פשוט, בלי לדעת לתכנת

**H2:** התשובה הקצרה / איך זה עובד: שקע אחד לכל השירותים / MCP וקונקטורים: אותו דבר בשני שמות / מה אפשר לעשות עם MCP / MCP, סקיל או פלאגין / איך מחברים MCP לקלוד / על מה לשים לב / שאלות נפוצות

**שאלות נפוצות:** מה זה MCP server? MCP עולה כסף? מה ההבדל בין MCP לקונקטור? מה ההבדל בין MCP לסקיל? צריך לדעת לתכנת? MCP עובד ב-Windows וב-Mac?

**קישורים פנימיים:**
- יוצאים: /guide-12, /guide-13, /guide-14, /guide-15, /guide-17, /article-claude-skills, /article-what-is-claude-code, /article-claude-code-price, /course.
- נכנסים: /guide-13, /article-claude-skills (שאלה על סקיל מול MCP), עמוד המאמרים.

**קניבליזציה:** /guide-13 מחזיק "קונקטורים בקלוד" (איפה לוחצים). המאמר מחזיק "מה זה MCP" (מה זה ולמה) ומקשר ל-guide-13 ול-guide-17 לחיבור עצמו.

**עובדות שנבדקו במקור רשמי (2026-11-29):**
- https://www.anthropic.com/news/model-context-protocol: פורסם 25 בנובמבר 2024; "open-sourcing the Model Context Protocol (MCP), a new standard for connecting AI assistants to the systems where data lives"; שרתים מוכנים ל-Google Drive, Slack, GitHub, Git, Postgres, Puppeteer.
- https://claude.com/resources/articles/what-is-model-context-protocol: "Think of MCP as USB-C for LLMs"; Claude יוצר MCP Clients, ושירותים כמו Notion, Canva, Figma מציעים MCP Servers; בקלוד שרתי MCP מוכנים נקראים Connectors; חיבור לוקח כמה שניות; ספקי AI אחרים אימצו את הפרוטוקול.
- https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp: קונקטורים מותאמים זמינים ב-Free, Pro, Max, Ultra, Team ו-Enterprise; ב-Free רק קונקטור מותאם אחד; מוסיפים ב-Customize > Connectors > + Add > Add custom connector; "Only connect to trusted servers".
- https://code.claude.com/docs/en/mcp: קלוד קוד מתחבר למאות כלים דרך MCP; `claude mcp add --transport http notion https://mcp.notion.com/mcp`; `/mcp` לבדיקת מצב; `claude mcp list` / `remove`; אזהרה: לבדוק שסומכים על כל שרת, שרת שמביא תוכן מבחוץ חושף ל-prompt injection; ספרייה ב-claude.ai/directory.
- לא נכנס: modelcontextprotocol.io (לא נטען), מחירים של שירותים חיצוניים.
