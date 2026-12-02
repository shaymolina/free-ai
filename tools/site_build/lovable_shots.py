"""צילומי מסך למדריך Lovable: חותכים פריים מהקורס ומסמנים עליו מספרים במסגרת כתומה.

הפריימים נמצאים בענף lovable-frames (תיקייה לכל שיעור, שם קובץ = השנייה בסרטון).
הרצה: python3 lovable_shots.py <תיקיית הפריימים>
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[2] / "site/assets/images/guide/lovable"
BRAND = (217, 119, 87)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# שם: (שיעור, שנייה, חיתוך (x1,y1,x2,y2), [(מספר, מסגרת או None, מיקום העיגול)])
SHOTS = {
    "ch2-signup": (2, 102, (440, 280, 1160, 700), [(1, (663, 484, 938, 510), (630, 497))]),
    "ch2-home": (2, 124, (0, 112, 1600, 862), [
        (1, (627, 214, 1181, 300), (600, 257)), (2, (1045, 262, 1099, 290), (1072, 320)),
        (3, (253, 515, 1555, 860), (232, 552)), (4, (12, 702, 213, 752), (232, 727))]),
    "ch2-map": (2, 466, (0, 112, 1600, 862), [
        (1, None, (240, 230)), (2, (14, 778, 471, 860), (240, 762)), (3, None, (1040, 620)),
        (4, (489, 118, 700, 142), (594, 178)), (5, (937, 118, 1142, 143), (1040, 178)),
        (6, (1352, 118, 1590, 143), (1470, 178)), (7, (429, 119, 453, 141), (430, 180))]),
    "ch2-plus": (2, 604, (0, 560, 480, 862), [
        (1, (30, 654, 125, 676), (150, 665)), (2, (30, 796, 100, 818), (150, 807)),
        (3, (52, 827, 142, 851), (165, 839)), (4, (362, 827, 398, 851), (365, 800)),
        (5, (406, 826, 430, 851), (440, 800))]),
    "ch2-history": (2, 696, (0, 112, 720, 420), [
        (1, (428, 118, 454, 142), (480, 130)), (2, (42, 182, 376, 211), (150, 240)),
        (3, (406, 186, 429, 208), (418, 240))]),
    "ch2-visual": (2, 930, (0, 112, 1600, 862), [
        (1, (48, 827, 143, 851), (170, 839)), (2, (800, 355, 1290, 420), (780, 330))]),
    "ch2-publish": (2, 1566, (880, 112, 1600, 420), [
        (1, (1532, 117, 1589, 144), (1488, 166)), (2, (1313, 232, 1574, 257), (1290, 245)),
        (3, (1386, 264, 1488, 286), (1510, 275))]),
    "ch2-plans": (2, 1652, (400, 150, 1400, 862), [
        (1, (415, 369, 724, 860), (440, 395)), (2, (744, 225, 1382, 348), (720, 250))]),
    "ch3-console": (3, 1064, (1110, 112, 1600, 470), [
        (1, (1228, 167, 1271, 185), (1300, 176)), (2, (1116, 229, 1597, 315), (1580, 330))]),
}


def badge(d, cx, cy, n, r=17):
    w = max(3, r // 6)
    d.ellipse([cx - r - w, cy - r - w, cx + r + w, cy + r + w], fill="white")
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BRAND)
    f = ImageFont.truetype(FONT, int(r * 1.2))
    d.text((cx, cy + 1), str(n), fill="white", font=f, anchor="mm")


def build(frames, name):
    lesson, sec, crop, marks = SHOTS[name]
    im = Image.open(Path(frames) / f"L{lesson}" / f"{sec:04d}.jpg").convert("RGB")
    d = ImageDraw.Draw(im)
    k = max(1, (crop[2] - crop[0]) / 1100)  # בתמונה רחבה המספרים גדלים, כדי שיהיו קריאים גם כשהיא מוקטנת
    for n, box, pos in marks:
        if box:
            d.rounded_rectangle(box, radius=8, outline=BRAND, width=3)
    for n, box, pos in marks:
        badge(d, *pos, n, r=round(17 * k))
    im = im.crop(crop)
    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / f"{name}.jpg", quality=86, optimize=True, progressive=True)
    print(name, im.size)


if __name__ == "__main__":
    for k in (sys.argv[2:] or SHOTS):
        build(sys.argv[1], k)
