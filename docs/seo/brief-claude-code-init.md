# בריף: /init בקלוד קוד

ביטוי ראשי: claude code init (/init)
משניים (longtail.py ב-11.12.2026): claude code init command, claude code init project, claude code init prompt, claude code init skill, claude code initial setup, claude code init vscode. בעברית: 0.
כוונה: ללמוד
מה גוגל מראה: הבלוג הרשמי של Anthropic על קבצי CLAUDE.md, מדריכים באנגלית (DEV, Medium). חסר: הסבר בעברית לפרויקט קיים, מה לתקן אחרי, ומה עושה המצב האינטראקטיבי.
כותרת לגוגל: /init בקלוד קוד: איך יוצרים CLAUDE.md לפרויקט קיים
H2: התשובה הקצרה / מה הוא עושה / פרויקט שכבר יש בו CLAUDE.md / מה עושים אחרי / שאלות נפוצות
קישורים יוצאים: /article-claude-md, /article-claude-code-clear-compact, /article-claude-code-subagents, /article-claude-code-hooks, /guide-18, /course
קישורים נכנסים: /article-claude-md, /article-claude-code-subagents, עמוד המאמרים
עובדות (נבדק 11.12.2026, https://code.claude.com/docs/en/memory ו-/commands):
- /init: "Claude analyzes your codebase and creates a file with build commands, test instructions, and project conventions".
- אם כבר יש CLAUDE.md, /init מציע שיפורים ולא דורס.
- CLAUDE_CODE_NEW_INIT=1: מצב אינטראקטיבי; שואל אילו חלקים להקים, סוקר את הקוד עם subagent, שואל שאלות המשך ומציג הצעה לפני כתיבה. אפשר להשאיר מוגדר.
- קורא גם כללים של Cursor ו-Copilot (ועם המצב החדש גם AGENTS.md ועוד).
- הקובץ יכול לשבת ב-./CLAUDE.md או ב-./.claude/CLAUDE.md; /memory עורך אותם.
