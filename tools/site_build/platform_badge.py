"""אייקון הפלטפורמה (Claude / Lovable) בפינה השמאלית העליונה של כל כרטיס תמונה (.ac, .hc-card).
רץ אוטומטית מ-tools/seo/seo_build.py על כל העמודים. העיצוב: .pf ב-m2-inner.css."""
import glob, os, re

SITE = os.path.join(os.path.dirname(__file__), "..", "..", "site")
ICONS = {"lovable": ("assets/images/brands/lovable-mark.svg", "Lovable"),
         "claude": ("assets/images/brands/claude-mark.svg", "Claude")}
CARD = re.compile(r'(<(a|div) class="(?:ac|hc-card)(?: [^"]*)?"[^>]*>)(.*?)(</\2>)', re.S)
OLD = re.compile(r'<span class="pf"[^>]*>.*?</span>', re.S)


def platform(card):
    return "lovable" if "lovable" in card.lower() else "claude"


def badge(p):
    src, name = ICONS[p]
    return f'<span class="pf" title="{name}"><img src="{src}" alt="{name}" width="20" height="20"></span>'


def apply(path):
    html = open(path, encoding="utf-8").read()
    html2 = OLD.sub("", html)
    html2 = CARD.sub(lambda m: m.group(1) + badge(platform(m.group(1) + m.group(3))) + m.group(3) + m.group(4), html2)
    if html2 != html:
        open(path, "w", encoding="utf-8").write(html2)
        return True
    return False


def apply_all():
    n = sum(apply(p) for p in sorted(glob.glob(os.path.join(SITE, "*.html"))))
    print(f"platform badges: {n} pages")


if __name__ == "__main__":
    apply_all()
