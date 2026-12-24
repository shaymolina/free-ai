"""אייקון הפלטפורמה (Claude / Lovable) בפינה השמאלית התחתונה של כל כרטיס תמונה (.ac, .hc-card).
רץ אוטומטית מ-tools/seo/seo_build.py על כל העמודים. העיצוב: .pf ב-m2-inner.css."""
import glob, os, re

SITE = os.path.join(os.path.dirname(__file__), "..", "..", "site")
ICONS = {"lovable": ("assets/images/brands/lovable-mark.svg", "Lovable"),
         "claude": ("assets/images/brands/claude-mark.svg", "Claude"),
         "openai": ("assets/images/brands/openai-mark.svg", "OpenAI"),
         "github": ("assets/images/brands/github-mark.svg", "GitHub"),
         "gdrive": ("assets/images/brands/googledrive-mark.svg", "Google Drive"),
         "mcp": ("assets/images/brands/mcp-mark.svg", "MCP")}
# כלים נוספים שהכרטיס עוסק בהם: האייקון שלהם מופיע ליד אייקון הפלטפורמה
EXTRA = {"article-whisper": ["openai"],
         "article-github-backup": ["github", "gdrive"],
         "article-what-is-mcp": ["mcp"],
         "article-search-console-mcp": ["mcp"],
         "article-claude-code-vs-codex-cursor": ["openai"],
         "article-website-online": ["github"]}
HREF = re.compile(r'href="([^"#?]+?)(?:\.html)?"')
CARD = re.compile(r'(<(a|div) class="(?:ac|hc-card)(?: [^"]*)?"[^>]*>)(.*?)(</\2>)', re.S)
OLD = re.compile(r'<span class="pf"[^>]*>.*?</span>', re.S)


def platform(card):
    return "lovable" if "lovable" in card.lower() else "claude"


def badge(p, extra=()):
    keys = [p] + list(extra)
    imgs = "".join(f'<img src="{ICONS[k][0]}" alt="{ICONS[k][1]}" width="20" height="20">' for k in keys)
    names = ", ".join(ICONS[k][1] for k in keys)
    return f'<span class="pf{" pf-" + str(len(keys)) if len(keys) > 1 else ""}" title="{names}">{imgs}</span>'


def extra_of(tag):
    m = HREF.search(tag)
    return EXTRA.get(m.group(1), []) if m else []


def apply(path):
    html = open(path, encoding="utf-8").read()
    html2 = OLD.sub("", html)
    html2 = CARD.sub(lambda m: m.group(1) + badge(platform(m.group(1) + m.group(3)), extra_of(m.group(1))) + m.group(3) + m.group(4), html2)
    if html2 != html:
        open(path, "w", encoding="utf-8").write(html2)
        return True
    return False


def apply_all():
    n = sum(apply(p) for p in sorted(glob.glob(os.path.join(SITE, "*.html"))))
    print(f"platform badges: {n} pages")


if __name__ == "__main__":
    apply_all()
