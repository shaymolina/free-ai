"""תמונה לרוחב (1200x630) לפוסט בפייסבוק על מאמר, בעיצוב שערי המאמרים.

הרצה: python3 tools/site_build/post_image.py [article-<שם> ...]  → site/assets/images/posts/<שם>.jpg
בלי שמות: כל מאמר שעוד אין לו תמונה. לתמונה עשירה יותר מוסיפים רשומה ל-CARDS.
אפליקציית הפוסטים לוקחת את התמונה מהכתובת הזאת, ובלי תמונה לא מאשרים פוסט.
"""
import html as h
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import covers

OUT = covers.SITE / "assets" / "images" / "posts"

# שם המאמר → (כותרת, שאלה, שני כרטיסים של (שם, תיאור, שורה תחתונה))
CARDS = {
    "article-claude-opus-sonnet-5-6": ("Claude Opus 5.6 ו-Sonnet 5.6", "במי בוחרים?", [
        ("Opus 5.6", "לדברים הגדולים", "$4 / $20"),
        ("Sonnet 5.6", "ליום-יום, זול בחצי", "$2 / $10"),
    ]),
    "article-claude-meta-ads": ("קמפיין ממומן עם קלוד", "איכותי? בטוח?", [
        ("קלוד מכין", "קהל, מודעות ותקציב", "Facebook · Instagram"),
        ("אתם מאשרים", "ושמים תקרת הוצאה", "Free · Pro · Max"),
    ]),
    "article-muse-vs-claude": ("מיוז או קלוד", "מה כל אחד עושה?", [
        ("מיוז", "הזמנות, קניות ומיילים", "$0 / $20 / $100"),
        ("קלוד", "כתיבה, מסמכים ואתרים", "$0 / $20 / $100"),
    ]),
    "article-download-claude-desktop": ("הורדת קלוד למחשב", "איך מורידים ומתקינים", [
        ("Windows", "Windows 10 ומעלה", "Free · Pro · Max"),
        ("Mac", "macOS 13 ומעלה", "Free · Pro · Max"),
    ]),
}

SHOT = """
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [src,dst] of JSON.parse(process.argv[2])){await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:dst,type:'jpeg',quality:88});}
await b.close();})();
"""


def _page(name):
    src = (covers.SITE / f"{name}.html").read_text()
    title = h.unescape(re.search(r"<title>([^<|]+)", src).group(1)).strip()
    about = re.search(r'<meta name="description" content="([^"]*)"', src)
    head, sub, cards = CARDS.get(name) or (*(title.split(":", 1) + [""])[:2], [])
    if not cards and about and not sub:
        sub = h.unescape(about.group(1))
    body = "".join(
        f'<div class="glass" style="{side}:64px;width:516px;top:330px;padding:26px 32px;border-radius:28px">'
        f'<div style="font-size:42px;font-weight:900">{n}</div>'
        f'<div style="font-size:30px;font-weight:600">{t}</div>'
        f'<div style="font-size:30px;font-weight:700;margin-top:18px;direction:ltr;text-align:right">{p}</div></div>'
        for side, (n, t, p) in zip(("right", "left"), cards))
    logo = (covers.SITE / "assets/images/logo/logo.svg").as_uri()
    inner = (
        '<div class="blob" style="width:420px;height:420px;background:#F0A27F;top:-60px;right:-40px"></div>'
        '<div class="blob" style="width:340px;height:340px;background:#E6BB35;bottom:-40px;left:-40px;opacity:.35"></div>'
        '<div style="position:absolute;top:56px;right:64px;left:64px">'
        f'<div style="font-size:62px;font-weight:900;line-height:1.18">{h.escape(head.strip())}</div>'
        f'<div style="font-size:36px;font-weight:600;margin-top:14px;line-height:1.35">{h.escape(sub.strip())}</div></div>'
        f"{body}"
        f'<img src="{logo}" style="position:absolute;bottom:34px;left:64px;height:72px">'
        '<div style="position:absolute;bottom:50px;left:154px;font-size:32px;font-weight:900;direction:ltr">Free AI</div>')
    return covers.page("#7A2C16", "#D97757", "#2A0C05", inner).replace(
        "<style>", "<style>html,body{width:1200px!important;height:630px!important}", 1)


def build(names=None):
    OUT.mkdir(parents=True, exist_ok=True)
    names = names or [p.stem for p in covers.SITE.glob("article-*.html") if not (OUT / f"{p.stem}.jpg").exists()]
    if not names:
        return
    tmp = Path(tempfile.mkdtemp())
    jobs = []
    for name in names:
        (tmp / f"{name}.html").write_text(_page(name))
        jobs.append([str(tmp / f"{name}.html"), str(OUT / f"{name}.jpg")])
    (tmp / "shot.js").write_text(SHOT)
    subprocess.run(["node", str(tmp / "shot.js"), json.dumps(jobs)], check=True)
    for name in names:
        print(f"post image {name}.jpg")


if __name__ == "__main__":
    build(sys.argv[1:] or None)
