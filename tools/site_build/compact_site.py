"""Free AI – העיצוב המצומצם. בונה את עמודי האתר מאפס, בלי התבנית הכבדה.

כרגע: דף הבית (index.html) והמדריך (guide-N.html).
הרצה: cd tools/site_build && python3 compact_site.py
"""
import json
import re
from pathlib import Path
from clean_urls import clean

SITE = Path(__file__).resolve().parents[2] / "site"
CSS_VERSION = "139"
COUPON = "RVJ34jcn4j1"

NAV = [("index.html", "דף הבית"), ("courses.html", "קורסים"), ("guides.html", "מדריכים"), ("skills.html", "סקילים"), ("articles.html", "מאמרים")]

# שם הפרק, דקות קריאה
CHAPTERS = [
    ("לפני שמתחילים", 2), ("קלוד מול קלוד קוד", 3), ("פותחים חשבון קלוד", 4),
    ("מתקינים את האפליקציה", 5), ("פותחים GitHub", 4), ("מה זה ריפו ופותחים אחד", 5), ("היכרות ראשונה עם קלוד", 3), ("מיקום הפרויקט: מחשב או ענן", 3), ("בחירת המודל", 3), ("הרשאות: כמה קלוד עושה לבד", 3), ("כמה נשאר מהמנוי", 2), ("תוספות: איפה מוסיפים יכולות", 3), ("חיבור לשירותים (Connectors)", 3), ("מיומנויות (Skills)", 3), ("חבילות (Plugins)", 3), ("מתקינים סקיל ומשתמשים בו", 4), ("מחברים קונקטור ומשתמשים בו", 3), ("איך מדברים עם קלוד קוד", 4), ("חיבור GitHub לקלוד ובנייה ראשונה", 8), ("מעלים לאוויר", 5),
     ("Supabase", 3),
    ("סדר ובטיחות", 4), ("כשמשהו נתקע", 4), ("השלב הבא", 3),
]
READY = set(range(1, 25))  # פרקים שכבר כתובים


HERO_DEMO = '<div class="hero-stage"><div class="demo">\n<div class="chat"><div class="who">אתם כותבים:</div><div class="box"><span class="tx"></span><span class="cur"></span></div>\n<div class="who">קלוד קוד עושה:</div><div class="steps"><div><i>✓</i>בונה יומן תורים</div><div><i>✓</i>מוסיף טופס הזמנה ללקוחות</div><div><i>✓</i>מחבר תזכורות בוואטסאפ</div><div><i>✓</i>בונה מסך ניהול להזמנות</div></div></div>\n<div class="app">\n<div class="top p"><b>התורים שלי</b><span class="btn2">+ תור חדש</span></div>\n<div class="stats"><div class="st p"><small>תורים השבוע</small><strong data-n="38">0</strong></div><div class="st p"><small>הזמנות חדשות</small><strong data-n="7">0</strong></div><div class="st p"><small>הכנסות</small><strong data-n="4260" data-c="₪">0</strong></div></div>\n<div class="cal p"><div></div><div class="h">ראשון</div><div class="h">שני</div><div class="h">שלישי</div><div class="h">רביעי</div><div class="t">09:00</div><div class="ap ">נועה<span>תספורת</span></div><div class="slot"></div><div class="ap g">אבי<span>זקן</span></div><div class="slot"></div><div class="t">10:00</div><div class="slot"></div><div class="ap b">מיכל<span>פן</span></div><div class="slot"></div><div class="ap b">דנה<span>החלקה</span></div><div class="t">11:00</div><div class="ap g">רון<span>צבע</span></div><div class="ap" id="last">יוסי<span>תספורת</span></div><div class="slot"></div><div class="slot"></div><div class="t">12:00</div><div class="slot"></div><div class="slot"></div><div class="ap ">שירה<span>תספורת</span></div><div class="ap g">תמר<span>צבע</span></div><div class="t">13:00</div><div class="slot"></div><div class="slot"></div><div class="slot"></div><div class="slot"></div></div>\n<div class="toast"><i>✓</i>תור חדש נקבע: יוסי, שני 11:00</div>\n</div></div>\n<script>(function(){\nvar msg="תבנה לי מערכת לניהול הזמנות ותורים של העסק שלי";\nvar d=document.querySelector(\'.demo\'),chat=d.querySelector(\'.chat\'),tx=d.querySelector(\'.tx\'),st=d.querySelectorAll(\'.steps div\'),app=d.querySelector(\'.app\'),ps=app.querySelectorAll(\'.p\'),aps=app.querySelectorAll(\'.ap\'),nums=app.querySelectorAll(\'[data-n]\'),toast=app.querySelector(\'.toast\');\nvar T=[];function at(ms,f){T.push(setTimeout(f,ms))}\nfunction reset(){T.forEach(clearTimeout);T=[];tx.textContent=\'\';chat.classList.remove(\'out\');app.classList.remove(\'in\');st.forEach(function(s){s.classList.remove(\'on\')});aps.forEach(function(a){a.classList.remove(\'on\')});toast.classList.remove(\'on\');nums.forEach(function(n){n.textContent=\'0\'});ps.forEach(function(p){p.style.transitionDelay=\'\'})}\nfunction count(el){var N=+el.dataset.n,c=el.dataset.c||\'\',t0=performance.now();(function f(t){var k=Math.min(1,(t-t0)/1100);k=1-Math.pow(1-k,3);el.textContent=c+Math.round(N*k).toLocaleString(\'en-US\');if(k<1)requestAnimationFrame(f)})(t0)}\nfunction run(){reset();var k=0,step=50;\nfor(var i=1;i<=msg.length;i++)(function(i){at(i*step,function(){tx.textContent=msg.slice(0,i)})})(i);\nvar t=msg.length*step+500;\nst.forEach(function(s,n){at(t+n*650,function(){s.classList.add(\'on\')})});\nt+=st.length*650+700;\nat(t,function(){chat.classList.add(\'out\')});\nat(t+300,function(){ps.forEach(function(p,n){p.style.transitionDelay=(n*120)+\'ms\'});app.classList.add(\'in\')});\nat(t+800,function(){nums.forEach(count)});\nvar rest=[].filter.call(aps,function(a){return a.id!=\'last\'});rest.forEach(function(a,n){at(t+1000+n*170,function(){a.classList.add(\'on\')})});\nvar last=app.querySelector(\'#last\');\nat(t+1000+aps.length*170+700,function(){last.classList.add(\'on\');toast.classList.add(\'on\')});\nat(t+1000+aps.length*170+5200,run);}\nrun();})()</script></div>'


def _strings_svg():
    """קווי "חוטים" ירוקים לחלק הפתיחה: שני צרורות עקומות שזזים לאט (CSS)."""
    def bundle(n, f):
        return "".join(f'<path d="{f((i / (n - 1)) - .5)}"/>' for i in range(n))
    a = bundle(28, lambda t: f"M 560 {470 + 80 * t:.1f} C 860 {470 - 160 * t:.1f}, 1080 {330 + 60 * t:.1f}, 1500 {130 + 560 * t:.1f}")
    b = bundle(24, lambda t: f"M -60 {760 + 380 * t:.1f} C 240 {880 - 220 * t:.1f}, 460 {640 + 160 * t:.1f}, 700 {600 + 120 * t:.1f}")
    return ('<svg class="strings" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            '<defs><linearGradient id="sg-a" gradientUnits="userSpaceOnUse" x1="620" y1="0" x2="1500" y2="0">'
            '<stop offset="0" stop-color="#D43B2D" stop-opacity="0"/><stop offset=".45" stop-color="#F0A27F" stop-opacity=".75"/><stop offset="1" stop-color="#E6BB35" stop-opacity=".35"/></linearGradient>'
            '<linearGradient id="sg-b" gradientUnits="userSpaceOnUse" x1="-80" y1="0" x2="760" y2="0">'
            '<stop offset="0" stop-color="#D43B2D" stop-opacity=".25"/><stop offset=".6" stop-color="#F0A27F" stop-opacity=".7"/><stop offset="1" stop-color="#E6BB35" stop-opacity="0"/></linearGradient></defs>'
            f'<g class="s-a" fill="none" stroke="url(#sg-a)" stroke-width=".9">{a}</g>'
            f'<g class="s-b" fill="none" stroke="url(#sg-b)" stroke-width=".9">{b}</g></svg>')


STRINGS = _strings_svg()
(SITE / "assets/images/section/strings.svg").write_text(
    STRINGS.replace('<svg class="strings"', '<svg xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true" focusable="false"', '')
    .replace('</defs>', '</defs><style>g{transform-box:view-box;transform-origin:50% 50%}.s-a{animation:a 16s cubic-bezier(.77,0,.175,1) infinite alternate}.s-b{animation:b 20s cubic-bezier(.77,0,.175,1) infinite alternate}@keyframes a{to{transform:translate(-24px,-18px) rotate(-1.4deg)}}@keyframes b{to{transform:translate(20px,12px) rotate(1.2deg)}}@media (prefers-reduced-motion:reduce){g{animation:none!important}}</style>', 1))


def header(active):
    links = "".join(f'<a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="c-header">
            <a href="index.html" class="c-logo"><img src="assets/images/logo/logo.svg" alt="Free AI"></a>
            <nav class="c-nav">{links}</nav>
            <a href="course.html" class="btn sm">התחל ללמוד</a>
            <button type="button" class="btn c-menu-btn" aria-label="תפריט" onclick="this.parentNode.classList.toggle('open')"><i class="icon icon-grip-lines-solid"></i></button>
        </header>'''


def burger(active):
    links = "".join(f'<a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="gmenu" id="gmenu">
                <button type="button" class="btn" aria-label="תפריט" onclick="document.getElementById('gmenu').classList.toggle('open')"><i class="icon icon-grip-lines-solid"></i></button>
                <nav>{links}</nav>
            </div>'''


FOOTER = '''<footer class="c-foot">
            <span>© 2026 Free AI. כל הזכויות שמורות.</span>
            <nav><a href="privacy.html">פרטיות</a><a href="terms.html">תנאי שימוש</a><a href="accessibility">נגישות</a><a href="mailto:hello@free-ai.co.il">hello@free-ai.co.il</a></nav>
        </footer>'''


def page(title, desc, body, script="", cls="", css=""):
    return clean(_page(title, desc, body, script, cls, css))


def _page(title, desc, body, script="", cls="", css=""):
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="utf-8">
    <title>{title}</title>
    <meta name="author" content="Free AI">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="{desc}">
    <link rel="preload" href="assets/fonts/files/kobi/Kobi-Regular.woff2?v=20261127" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="assets/fonts/files/kobi/Kobi-SemiBold.woff2?v=20261127" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="assets/fonts/files/kobi/Kobi-Bold.woff2?v=20261127" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="assets/fonts/fonts.css?v=20261127">
    <link rel="stylesheet" href="assets/icon/icomoon/style.css">
    <link rel="stylesheet" href="assets/css/tokens.css?v={CSS_VERSION}">
    <link rel="stylesheet" href="assets/css/compact.css?v={CSS_VERSION}">{f'''
    <link rel="stylesheet" href="assets/css/{css}?v={CSS_VERSION}">''' if css else ""}
    <link rel="shortcut icon" href="assets/images/logo/favicon.svg">
    <link rel="apple-touch-icon-precomposed" href="assets/images/logo/favicon.svg">
</head>
<body{(f' class="{cls}"' if cls else "")}>
{body}
{script}
<script src="assets/js/header.js?v=5" defer></script>
</body>
</html>
'''


# =====================================================================
# דף הבית
# =====================================================================
def build_home():
    import home_mint
    faq = "".join(f'<details class="card"><summary>{q}</summary><p>{a}</p></details>' for q, a in [
        ("צריך מנוי בתשלום לקלוד?", "כן. קלוד Pro ומעלה."),
        ("צריך ידע קודם?", "לא. מתחילים מאפס."),
        ("כמה זמן לוקח הקורס?", "8 שיעורים קצרים, בקצב שלכם."),
        ("למה צריך להירשם?", "כדי לצפות, להוריד קבצים ולקבל תעודה."),
        ("מה זה קלוד קוד?", 'כלי של Anthropic שבונה אתרים ומערכות לפי מה שכותבים לו. <a href="article-what-is-claude-code.html">הסבר פשוט על קלוד קוד</a>.'),
        ("קלוד קוד עובד בעברית?", "כן. כותבים לו בעברית רגילה, והוא בונה גם אתרים בעברית."),
    ])
    body = home_mint.body(header("index.html"), HERO_DEMO, STRINGS, CHAPTERS, READY, ARTICLES, f'<div class="faq">{faq}</div>')
    (SITE / "index.html").write_text(page(
        "ללמוד AI בחינם ובעברית: קורסים ומדריכים | Free AI",
        "קורס קלוד קוד (Claude Code) בחינם ובעברית למתחילים, בלי ידע בתכנות: שיעורי וידאו, מדריך כתוב וסקילים מוכנים, עד אתר שעובד באוויר.", body,
        home_mint.HOME_JS, css="home.css"))
    print("index.html done")


# =====================================================================
# המדריך
# =====================================================================
GUIDE_JS = '''<script>
(function () {
    var KEY = 'freeai-guide-done', TOTAL = %(total)d, CURRENT = %(current)d;
    function load() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
    function save(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} }
    var btn = document.getElementById('guide-done');
    function paint() {
        var done = load();
        document.querySelectorAll('.ch').forEach(function (el) { el.classList.toggle('is-done', done.indexOf(+el.dataset.ch) > -1); });
        document.getElementById('guide-fill').style.width = Math.round(done.length / TOTAL * 100) + '%%';
        document.getElementById('guide-count').textContent = done.length + ' מתוך ' + TOTAL + ' פרקים';
        var c2 = document.getElementById('guide-count-2'); if (c2) c2.textContent = 'סיימתם ' + done.length + ' מתוך ' + TOTAL + ' פרקים';
        if (btn && done.indexOf(CURRENT) > -1 && !btn.dataset.next) { btn.textContent = CURRENT === TOTAL ? 'סיימתם את המדריך ✓' : 'סיימתם ✓ הפרק הבא בקרוב'; btn.classList.add('is-done'); }
    }
    if (btn) btn.addEventListener('click', function () {
        var done = load();
        if (done.indexOf(CURRENT) < 0) { done.push(CURRENT); save(done); }
        if (window.faMark) window.faMark('guide-' + CURRENT);  // שומר גם בחשבון המשתמש (auth-gate.js)
        if (btn.dataset.next) location.href = btn.dataset.next; else paint();
    });
    var copy = document.getElementById('guide-copy');
    if (copy) copy.addEventListener('click', function () { navigator.clipboard.writeText(copy.dataset.code); copy.textContent = 'הועתק ✓'; });
    paint();
    window.addEventListener('fa-progress', paint);  // ההתקדמות מהחשבון הגיעה
    // תפריט הצד נשאר באותו מקום כשעוברים פרק
    var sc = document.querySelector('.ds-scroll');
    if (sc) {
        var y = null; try { y = sessionStorage.getItem('freeai-side-y'); } catch (e) {}
        if (y !== null) sc.scrollTop = +y;
        else { var on = sc.querySelector('.is-on'); if (on) on.scrollIntoView({block: 'center'}); }
        window.addEventListener('pagehide', function () { try { sessionStorage.setItem('freeai-side-y', sc.scrollTop); } catch (e) {} });
    }
    var tb = document.getElementById('theme-btn');
    if (tb) tb.addEventListener('click', function () {
        var d = !document.documentElement.classList.contains('dark');
        document.documentElement.classList.toggle('dark', d);
        try { localStorage.setItem('theme', d ? 'dark' : 'light'); } catch (e) {}
    });
    var mb = document.getElementById('top-menu-btn'), mp = document.getElementById('top-menu');
    function menu(open) { if (!mb) return; mp.hidden = !open; mb.setAttribute('aria-expanded', open); }
    if (mb) mb.addEventListener('click', function (e) { e.stopPropagation(); menu(mp.hidden); });
    document.addEventListener('click', function (e) { if (mp && !mp.hidden && !e.target.closest('.top-menu')) menu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { document.body.classList.remove('side-open'); menu(false); } });
    document.addEventListener('click', function (e) {
        var img = e.target.closest ? e.target.closest('.fshot img') : null;
        if (!img) return;
        var o = document.createElement('div'); o.className = 'lightbox';
        o.innerHTML = '<img src="' + img.src + '" alt="">'; o.onclick = function () { o.remove(); };
        document.body.appendChild(o);
    });
})();
    document.querySelectorAll('.split').forEach(function (sp) {
        var bar = sp.querySelector('.split-bar');
        function set(x) {
            var r = sp.getBoundingClientRect();
            var pct = Math.min(75, Math.max(25, (x - r.left) / r.width * 100));
            sp.style.setProperty('--img', pct + '%%');
        }
        bar.addEventListener('pointerdown', function (e) {
            e.preventDefault(); bar.setPointerCapture(e.pointerId); sp.classList.add('dragging');
            function mv(ev) { set(ev.clientX); }
            function up() { bar.removeEventListener('pointermove', mv); sp.classList.remove('dragging'); }
            bar.addEventListener('pointermove', mv); bar.addEventListener('pointerup', up, { once: true });
        });
    });
    document.addEventListener('click', function (e) {
        var v = e.target.closest && e.target.closest('video');
        if (!v) return;
        var box = v.parentNode;
        if (v.paused) { v.play(); box.classList.remove('paused'); } else { v.pause(); box.classList.add('paused'); }
    });
</script>'''


def _ico(paths, cls=""):
    return f'<svg class="ico{(" " + cls) if cls else ""}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'


ICO = {  # Lucide
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2m-7.07-17.07 1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "home": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "play": '<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4Z"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>',
    "news": '<path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"/><path d="M18 14h-8M15 18h-5M10 6h8v4h-8z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "lines": '<path d="M4 9h16M4 15h16"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "down": '<path d="M12 5v14m-6-6 6 6 6-6"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
}
SITE_LINKS = [("index.html", "דף הבית", "home"), ("courses.html", "קורסים", "play"), ("guides.html", "מדריכים", "book"), ("skills.html", "סקילים", "box"), ("articles.html", "מאמרים", "news")]

THEME_HEAD = """<script>(function(){var m='light';try{m=localStorage.getItem('theme')||'light'}catch(e){}if(window.self!==window.top)m='light';
var d=m==='dark'||(m==='system'&&matchMedia('(prefers-color-scheme: dark)').matches);document.documentElement.classList.toggle('dark',d);})();</script>"""


def site_menu():
    links = "".join(f'<a href="{h}" class="menu-item{" on" if h == "guide-1.html" else ""}">{_ico(ICO[ic])}<span>{t}</span></a>' for h, t, ic in SITE_LINKS)
    return f'{links}<div class="menu-sep"></div><button type="button" class="menu-item theme-btn" id="theme-btn">{_ico(ICO["moon"], "i-moon")}{_ico(ICO["sun"], "i-sun")}<span class="t-dark">מצב כהה</span><span class="t-light">מצב בהיר</span></button>'


GUIDE_GROUPS = [("לפני שמתחילים", 1, 6), ("מכירים את המסך", 7, 11), ("מוסיפים יכולות", 12, 17), ("בונים ומעלים לאוויר", 18, 21), ("אחרי הבנייה", 22, 24)]


def sidebar(current):
    """תפריט הצד של המדריך, באותו עיצוב כמו בקורס Lovable: הלוגו, שם המדריך וההתקדמות למעלה, וכל קבוצת פרקים בכרטיס."""
    groups = []
    for title, a, b in GUIDE_GROUPS:
        items = []
        for i in range(a, b + 1):
            name = CHAPTERS[i - 1][0]
            cls = "ch" + (" is-on" if i == current else "")
            inner = f'<span class="num">{i}</span><span class="nm">{name}</span>{_ico(ICO["check"], "dot")}'
            if i in READY:
                cur = ' aria-current="page"' if i == current else ""
                items.append(f'<li><a href="guide-{i}.html" class="{cls}" data-ch="{i}"{cur}>{inner}</a></li>')
            else:
                items.append(f'<li><span class="{cls} is-soon" data-ch="{i}">{inner}</span></li>')
        groups.append(f'<div class="ds-group"><div class="ds-group-title">{title}</div><ol class="chs">{"".join(items)}</ol></div>')
    return f'''<aside class="ds-side" id="ds-side">
            <div class="lv-brand"><a href="index.html" class="lv-logo" aria-label="Free AI, לדף הבית"><img src="assets/images/logo/favicon.svg" alt="" width="32" height="32"></a>
                <div class="lv-bt"><b>המדריך לקלוד קוד</b><small id="guide-count"></small></div></div>
            <div class="lv-bprog"><i id="guide-fill"></i></div>
            <div class="ds-scroll">
                {"".join(groups)}
            </div>
            <div class="ds-profile"><span class="avatar">{_ico(ICO["user"])}</span><span class="who"><b>אורח</b><small id="guide-count-2"></small></span></div>
        </aside>'''


def rows_html(rows):
    """שורות ממוספרות. כל (None, "כותרת") פותח קבוצה חדשה: הכותרת יושבת מעל הכרטיס, עם מעוין קטן."""
    if not rows:
        return ""
    groups, cur = [], [None, []]
    for a, b in rows:
        if a is None:
            if cur[1] or cur[0]:
                groups.append(cur)
            cur = [b, []]
        else:
            cur[1].append((a, b))
    groups.append(cur)
    out = []
    for title, items in groups:
        li = "".join(f'<li class="row"><span class="tile">{k}</span>{a}<small>{b}</small></li>' for k, (a, b) in enumerate(items, 1))
        ol = f'<ol class="rows">{li}</ol>'
        out.append(f'<section class="sec"><div class="card-head"><h3>{title}</h3></div>{ol}</section>' if title else ol)
    return "".join(out) if len(out) == 1 else f'<div class="rows-stack">{"".join(out)}</div>'


def vc_list(items):
    """שורות: מספר, כותרת מודגשת, קו מפריד, והסבר. אם יש פרומפט, כפתור העתקה בסוף השורה."""
    import html as _h
    out = []
    for k, it in enumerate(items, 1):
        t, sub = it[0], it[1]
        prompt = it[2] if len(it) > 2 else None
        swap = it[3] if len(it) > 3 else None  # תמונה שמחליפה את התמונה של ה-split כשלוחצים על העין
        eye = ('<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
               '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/></svg>')
        btn = (f'<button type="button" class="vc-eye" aria-label="הצגת הפרומפט" aria-expanded="false">{eye}</button>'
               f'<button type="button" class="btn btn-primary vc-btn pcopy">העתקת הפרומפט</button>'
               f'<template class="vc-p">{_h.escape(prompt)}</template>') if prompt else ""
        if swap:
            btn = f'<button type="button" class="vc-eye vc-swap" aria-label="הצגת המסך של {_h.escape(t)}" aria-pressed="false" data-img="{swap}">{eye}</button>'
        pv = f'<div class="vc-pv"><div><p>{_h.escape(prompt)}</p></div></div>' if prompt else ""
        s_ = f'<span class="vc-s">{sub}</span>' if sub else ""
        out.append(f'<li class="vc-i"><span class="vc-n">{k}</span><div class="vc-tx"><b class="vc-t">{t}</b>{s_}{pv}</div>{btn}</li>')
    return f'<ol class="vc">{"".join(out)}</ol>'


def vrows(rows):
    """כמו rows_html: (None, "כותרת") פותח קבוצה חדשה עם כותרת מעליה."""
    groups, cur = [], [None, []]
    for r in rows:
        if r[0] is None:
            if cur[1] or cur[0]:
                groups.append(cur)
            cur = [r[1], []]
        else:
            cur[1].append(r)
    groups.append(cur)
    out = [f'<section class="sec"><div class="card-head"><h3>{t}</h3></div>{vc_list(i)}</section>' if t else vc_list(i) for t, i in groups if i]
    return "".join(out) if len(out) == 1 else f'<div class="rows-stack">{"".join(out)}</div>'


def tip(text):
    return f'<div class="tipcard">{_ico(ICO["info"])}<b>טיפ</b><span>{text}</span></div>'


def important(text):
    """הערה חשובה, בולטת יותר מטיפ, לדבר שאם מפספסים אותו משהו נשבר."""
    return f'<div class="tipcard tip-imp">{_ico(ICO["info"])}<b>חשוב</b><span>{text}</span></div>'


def split(img, alt, rows):
    """תמונה ולידה ההסברים, עם קו באמצע שאפשר לגרור ימינה ושמאלה."""
    f = SITE / img
    if f.exists():
        import hashlib
        img += "?v=" + hashlib.md5(f.read_bytes()).hexdigest()[:8]
    return f'''<div class="split">{vrows(rows)}<div class="split-bar" role="separator" aria-label="גרירה לשינוי הגודל" tabindex="0"></div><div class="fshot map"><img src="{img}" alt="{alt}"></div></div>'''



# כפתור "קראו עוד" במדריכים: במקום שורת קישור, כפתור עם טקסט שמתאים לשאלה, ולחיצה פותחת חלון קופץ
MORE_LABEL = {
    "לא בטוחים מה זה בכלל?": "קראו מה זה קלוד קוד",
    "רוצים את התמונה המלאה?": "קראו מה זה קלוד קוד",
    "עוד לא הכרתם את קלוד?": "קראו מה זה קלוד",
    "שמעתם על Cowork?": "קראו מה ההבדל בין קלוד קוד ל-Cowork",
    "מה אפשר לבקש ממנו כבר עכשיו?": "קראו מה אפשר לבקש מקלוד",
    "אין לשונית Code או שמופיעה שגיאה?": "קראו איך פותרים תקלות נפוצות",
    "רוצים יותר עבודה בחודש?": "קראו כמה עולה כל מנוי",
    "מופיעה הודעת שגיאה אחרת?": "קראו מה אומרות ההודעות של קלוד קוד",
    "מה עומד מאחורי החיבורים?": "קראו מה זה MCP",
    "אילו מיומנויות כדאי להוסיף?": "קראו אילו סקילים כדאי להתקין",
    "לא יודעים במה להתחיל?": "קראו אילו סקילים כדאי להתקין",
    "סקילים מוכנים בחינם ובעברית:": "לכל הסקילים שלנו, בחינם",
    "לשיטה הזאת קוראים וייב קודינג:": "קראו מה זה וייב קודינג",
    "רוצים להבין מה זה פרומפט בכלל?": "קראו מה זה פרומפט",
    "צריכים רעיון?": "קראו 10 רעיונות למה לבנות",
    "מה קורה פה בעצם?": "קראו מה זה וייב קודינג",
    "רוצים לראות עוד דרכים, גם בחינם?": "קראו עוד דרכים להעלות אתר",
    "רק דף אחד לשתף, או שירות אחסון אחר?": "קראו 3 דרכים להעלות אתר",
    "רוצים עוד?": "לכל המאמרים",
    "מה זה סקיל בכלל?": "קראו מה זה סקיל",
}


def more_buttons(html):
    def rep(m):
        q, href, title = m.group(1).strip(), m.group(2), m.group(3)
        label = MORE_LABEL.get(q, "קראו: " + title)
        return f'<button type="button" class="btn btn-2 more-btn" data-src="{href}">{label}</button>'
    out = re.sub(r'<p class="more-link">([^<]*)<a href="([^"]+)">([^<]+)</a></p>', rep, html)
    return re.sub(r'((?:<button type="button" class="btn btn-2 more-btn"[^>]*>[^<]*</button>\s*)+)', r'<div class="more-btns">\1</div>', out)


MORE_JS = """<script>
(function(){
  var HIDE='header.gh,footer.sf,.sf,#a11y-toolbar,[class*=a11y],.ds-side,.ds-overlay,.ds-burger,.ds-actions,.lesson-end,#ag{display:none!important}html,body{background:#fff}';
  function close(){var m=document.querySelector('.more-modal');if(m)m.remove();document.documentElement.style.overflow='';}
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.more-btn');if(!b)return;
    var m=document.createElement('div');m.className='more-modal';m.setAttribute('role','dialog');m.setAttribute('aria-modal','true');
    m.innerHTML='<div class="more-box"><div class="more-head"><b></b><a target="_blank" rel="noopener">פתיחה בעמוד מלא</a><button type="button" class="more-x" aria-label="סגירה">✕</button></div><iframe title=""></iframe></div>';
    m.querySelector('b').textContent=b.textContent;m.querySelector('a').href=b.dataset.src;
    var f=m.querySelector('iframe');f.title=b.textContent;
    f.addEventListener('load',function(){try{var d=f.contentDocument,st=d.createElement('style');st.textContent=HIDE;d.head.appendChild(st);}catch(err){}});
    if(b.dataset.yt){m.querySelector('.more-box').classList.add('is-video');f.allow='autoplay; fullscreen; encrypted-media';f.allowFullscreen=true;f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&rel=0&hl=iw'+(b.dataset.t?'&start='+b.dataset.t:'');}
    else f.src=b.dataset.src;
    m.addEventListener('click',function(ev){if(ev.target===m||ev.target.closest('.more-x'))close();});
    document.body.appendChild(m);document.documentElement.style.overflow='hidden';m.querySelector('.more-x').focus();
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
})();
</script>"""


GUIDE_TITLE = {  # כותרת לגוגל לפי מה שאנשים מחפשים (השם בעמוד נשאר כמו שהוא)
    2: "מה ההבדל בין קלוד לקלוד קוד? מתי משתמשים בכל אחד",  # "מה זה קלוד קוד" שייך למאמר
    4: "התקנת קלוד קוד והורדה למחשב (Windows ו-Mac)",
    5: "מה זה GitHub ואיך פותחים חשבון – מדריך למתחילים",
    14: "סקילים בקלוד (Claude Skills): מה זה ואיך משתמשים",
    16: "איך מתקינים סקיל בקלוד ומשתמשים בו – צעד אחרי צעד",
    17: "איך מחברים קונקטור לקלוד (Gmail, Drive, CRM) ומשתמשים בו",
    18: "איך כותבים פרומפט לקלוד קוד – בלי מילים טכניות",
}

GUIDE_DESC = {
    5: "פותחים חשבון GitHub בחינם, צעד אחרי צעד. זה המקום שבו נשמרים כל הפרויקטים שקלוד קוד בונה.",
    6: "מה זה ריפו (Repo) ב-GitHub, למה כל פרויקט צריך אחד, ואיך פותחים ריפו ראשון בכמה לחיצות.",
}


GUIDE_PAGE = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="utf-8">
    <title>{title}</title>
    <meta name="author" content="Free AI">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="{desc}">
    {theme}
    <link rel="preload" href="assets/fonts/files/kobi/Kobi-Regular.woff2?v=20261127" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="assets/fonts/fonts.css?v=20261127">
    <link rel="stylesheet" href="assets/css/guide.css?v={v}">
    <link rel="shortcut icon" href="assets/images/logo/favicon.svg">
    <link rel="apple-touch-icon-precomposed" href="assets/images/logo/favicon.svg">
</head>
<body class="guide-page">
{body}
{script}
</body>
</html>
"""


def lead_sec(lead, rows):
    """המשפט הראשי של הפרק, ככותרת הראשונה בעמוד. אם השורות בלי כותרות קבוצה, הן נכנסות מתחתיו."""
    if not lead:
        return "", rows
    h = f'<section class="sec sec-lead"><div class="card-head"><h3>{lead}</h3></div>'
    if rows and all(r[0] is not None for r in rows):
        return h + vc_list(rows) + '</section>', []
    return h + '</section>', rows


def build_chapter(n, lead, rows, note, extra="", flow="", top=""):
    name, mins = CHAPTERS[n - 1]
    _lh, rows = lead_sec(lead, rows)
    top = _lh + top
    rows_block = vrows(rows)
    nxt = f' data-next="guide-{n + 1}"' if (n + 1) in READY else ""
    last = n == len(CHAPTERS)
    if last:
        nxt = ' data-next="course.html"'
    body = f'''<div class="ds-app">
        {sidebar(n)}
        <div class="ds-overlay" onclick="document.body.classList.remove('side-open')"></div>
        <div class="ds-main">
            <header class="ds-top has-head">
                <button type="button" class="icon-btn ds-burger" aria-label="תפריט" onclick="document.body.classList.toggle('side-open')">{_ico(ICO["menu"])}</button>
                <span class="ds-vsep"></span>
                <div class="page-head"><h1>{name}</h1></div>
                <div class="ds-actions top-menu"><button type="button" class="icon-btn" id="top-menu-btn" aria-label="תפריט האתר" aria-expanded="false" aria-controls="top-menu">{_ico(ICO["lines"])}</button>
                    <div class="menu-pop" id="top-menu" hidden>{site_menu()}</div></div>
            </header>
            <main class="ds-content">
                <article class="lesson">
                    {top}{rows_block}{flow}{extra}
                    <div class="lesson-end"><span>{note}</span><div class="end-btns">{f'<a href="guide-{n - 1}.html" class="btn btn-2">→ הפרק הקודם</a>' if n > 1 else ''}<button type="button" class="btn btn-primary" id="guide-done"{nxt}>{"מעבר לקורס הפרקטי ←" if last else "סיימתי, לפרק הבא ←"}</button></div></div>
                </article>
                {FOOTER}
            </main>
        </div>
    </div>'''
    body = more_buttons(body)
    html = clean(GUIDE_PAGE.format(
        title=f"{GUIDE_TITLE.get(n, name + ' – המדריך לקלוד קוד')} | Free AI",
        desc=f"פרק {n} במדריך לקלוד קוד למי שלא מתכנת: {lead or GUIDE_DESC.get(n, name)}",
        theme=THEME_HEAD, v=CSS_VERSION, body=body,
        script=GUIDE_JS % {"total": len(CHAPTERS), "current": n} + MORE_JS))
    (SITE / f"guide-{n}.html").write_text(html)
    print(f"guide-{n}.html done")


build_chapter(
    1, "שלושה דברים להכין, ואפשר לצאת לדרך.",
    [("מחשב", "Mac או Windows"), ("מייל", "אחד לכל השירותים"), ("כרטיס אשראי", "כ-20 דולר לחודש לקלוד")],
    "כל השאר בחינם להתחלה",
    extra=f'''
                <p class="more-link">לא בטוחים מה זה בכלל? <a href="article-what-is-claude-code.html">מה זה קלוד קוד, בהסבר פשוט</a></p>''',
)


# =====================================================================
# קורס Lovable: אותו עיצוב כמו המדריך (תפריט צד עם השיעורים), וסרטון יוטיוב בכל שיעור
# =====================================================================
LOVABLE_JS = GUIDE_JS.replace("'freeai-guide-done'", "'freeai-lovable-done'").replace("'guide-' + CURRENT", "'lovable-' + CURRENT").replace(" פרקים'", " שיעורים'").replace("את המדריך", "את הקורס").replace("הפרק הבא בקרוב", "השיעור הבא בקרוב")


def lovable_lessons():
    """כל השיעורים לפי הסדר, מתוך lovable_course.json (התוכן מהאתר של קורס Lovable). כל שיעור יודע לאיזה פרק הוא שייך."""
    import json
    data = json.load(open(Path(__file__).resolve().parent / "lovable_course.json"))
    out = []
    for c in data:
        for l in c["lessons"]:
            out.append(dict(l, chapter=c["title"]))
    return data, out


def lovable_sidebar(chapters, current):
    groups, n = [], 0
    for c in chapters:
        items = []
        for l in c["lessons"]:
            if l.get("bonus"):  # פרק בונוס: בלי מספר, כדי לא לשנות את המספור
                on = current == l["slug"]
                items.append(f'<li><a href="{l["slug"]}.html" class="ch ch-bonus{" is-on" if on else ""}" data-ch="0"{' aria-current="page"' if on else ""}><span class="num"></span><span class="nm">{l["title"]}</span></a></li>')
                continue
            n += 1
            cls = "ch" + (" is-on" if n == current else "")
            cur = ' aria-current="page"' if n == current else ""
            items.append(f'<li><a href="lovable-{n}.html" class="{cls}" data-ch="{n}"{cur}><span class="num">{n}</span><span class="nm">{l["title"]}</span>{_ico(ICO["check"], "dot")}</a></li>')
        groups.append(f'<div class="ds-group"><div class="ds-group-title">{c["title"]}</div><ol class="chs">{"".join(items)}</ol></div>')
    return f'''<aside class="ds-side" id="ds-side">
            <div class="lv-brand"><a href="index.html" class="lv-logo" aria-label="Free AI, לדף הבית"><img src="assets/images/logo/favicon.svg" alt="" width="32" height="32"></a>
                <div class="lv-bt"><b>קורס Lovable</b><small id="guide-count"></small></div></div>
            <div class="lv-bprog"><i id="guide-fill"></i></div>
            <div class="ds-scroll">
                {"".join(groups)}
            </div>
            <div class="ds-profile"><span class="avatar">{_ico(ICO["user"])}</span><span class="who"><b>אורח</b><small id="guide-count-2"></small></span></div>
        </aside>'''


def lovable_video(name, vid):
    if not vid:
        return '<div class="lvid empty"><span>הסרטון עולה לכאן בקרוב</span></div>'
    return (f'<div class="lvid"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0&modestbranding=1" title="{name}" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>')


def lovable_extras(links):
    """קישורים מהשיעור ופרומפטים להעתקה, ככפתורים קטנים בשורה אחת (כדי שהכול ייכנס במסך)."""
    import html as _h
    out = []
    for x in links:
        if x.get("url"):
            out.append(f'<a class="lv-res" href="{_h.escape(x["url"])}" target="_blank" rel="noopener">{LV_ICO["out"]}<span>{_h.escape((x.get("title") or x.get("label") or x["url"]).strip())}</span></a>')
        elif x.get("type") == "copy" and x.get("text"):
            lab = _h.escape((x.get("label") or "העתקת הפרומפט").strip())
            out.append(f'<button type="button" class="lv-res lcopy-btn">{LV_ICO["copy"]}<span>{lab}</span></button><template class="lcopy-t">{_h.escape(x["text"].strip())}</template>')
    return f'<div class="lv-links">{"".join(out)}</div>' if out else ""


LV_ICO = {  # Lucide
    "next": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>',
    "prev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>',
    "copy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>',
    "out": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
}

LCOPY_JS = """<script>
document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.lcopy-btn');
  if(b){var t=b.nextElementSibling,sp=b.querySelector('span'),old=sp.textContent;
    navigator.clipboard.writeText(t.innerHTML.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&#x27;/g,"'").replace(/&amp;/g,'&'));
    sp.textContent='הועתק';b.classList.add('ok');setTimeout(function(){sp.textContent=old;b.classList.remove('ok')},1800);}
});
</script>"""


def build_lovable():
    chapters, lessons = lovable_lessons()
    pages, n = [], 0  # כל עמוד: (שם קובץ, מספר שיעור או None לבונוס, השיעור)
    for l in lessons:
        if l.get("bonus"):
            pages.append((l["slug"], None, l))
        else:
            n += 1
            pages.append((f"lovable-{n}", n, l))
    total = n
    menu = site_menu().replace('href="guide-1.html" class="menu-item on"', 'href="guide-1.html" class="menu-item"').replace('href="courses.html" class="menu-item"', 'href="courses.html" class="menu-item on"')
    for i, (slug, n, l) in enumerate(pages):
        bonus = n is None
        name, last = l["title"], i == len(pages) - 1
        mins = max(1, round((l["seconds"] or 0) / 60))
        desc = "".join(f"<p>{p.strip()}</p>" for p in l["description"].split("\n") if p.strip())
        nxt_slug = pages[i + 1][0] if not last else "courses.html"
        nxt = f' data-next="{nxt_slug}"'
        prev = pages[i - 1][0] if i else None
        meta = (f'{LV_ICO["clock"]}<span>{mins} דקות</span><i>·</i><span>שיעור {n} מתוך {total}</span>' if not bonus
                else '<span>פרק בונוס</span>')
        done_btn = (f'<button type="button" class="btn btn-primary" id="guide-done"{nxt}><span>{"סיימתי" if last else "לשיעור הבא"}</span>{LV_ICO["check"] if last else LV_ICO["next"]}</button>' if not bonus
                    else f'<a class="btn btn-primary" href="{nxt_slug}{"" if nxt_slug.endswith(".html") else ".html"}"><span>לשיעור הבא</span>{LV_ICO["next"]}</a>')
        body = f'''<div class="ds-app">
        {lovable_sidebar(chapters, slug if bonus else n)}
        <div class="ds-overlay" onclick="document.body.classList.remove('side-open')"></div>
        <div class="ds-main">
            <header class="ds-top has-head">
                <button type="button" class="icon-btn ds-burger" aria-label="תפריט" onclick="document.body.classList.toggle('side-open')">{_ico(ICO["menu"])}</button>
                <span class="ds-vsep"></span>
                <div class="page-head"><h1>{name}</h1></div>
                <div class="ds-actions top-menu"><button type="button" class="icon-btn" id="top-menu-btn" aria-label="תפריט האתר" aria-expanded="false" aria-controls="top-menu">{_ico(ICO["lines"])}</button>
                    <div class="menu-pop" id="top-menu" hidden>{menu}</div></div>
            </header>
            <main class="ds-content">
                <article class="lesson lv">
                    <div class="lv-stage">{lovable_video(name, l.get("youtube"))}</div>
                    <aside class="lv-panel">
                        <div class="lv-top">
                            <div class="lv-meta">{meta}</div>
                            {'' if bonus else f'<div class="lv-pos"><i style="width:{round(n / total * 100)}%"></i></div>'}
                        </div>
                        <div class="lv-desc">{desc}</div>
                        {lovable_extras(l["links"])}
                        <div class="lv-foot">
                            {done_btn}
                            {f'<a href="{prev}.html" class="lv-prev">{LV_ICO["prev"]}<span>הקודם</span></a>' if prev else ''}
                        </div>
                    </aside>
                </article>
            </main>
        </div>
    </div>'''
        short = l["description"].split("\n")[0].strip()
        html = clean(GUIDE_PAGE.format(
            title=f"{name} – קורס Lovable בחינם ובעברית | Free AI",
            desc=(f"שיעור {n} בקורס Lovable בחינם ובעברית: {short}" if not bonus else f"פרק בונוס בקורס Lovable בחינם ובעברית: {short}")[:160].replace('"', "'"),
            theme=THEME_HEAD, v=CSS_VERSION, body=body,
            script=LOVABLE_JS % {"total": total, "current": n or 0} + LCOPY_JS))
        html = html.replace('<body class="guide-page">', '<body class="guide-page lv-page">', 1)
        (SITE / f"{slug}.html").write_text(html)
    for old in SITE.glob("lovable-*.html"):  # שיעורים שירדו מהרשימה
        if old.stem.split("-")[1].isdigit() and int(old.stem.split("-")[1]) > total:
            old.unlink()
    print(f"lovable-1..{total}.html done")


build_lovable()

def flow(steps):
    """תרשים זרימה: כל שלב = טקסט + צילום מסך. אם הקובץ עוד לא קיים, מוצג מקום ריק."""
    out = []
    for i, (title, text, img) in enumerate(steps, 1):
        if img.endswith(".mp4") and (SITE / "assets/images/guide" / img).exists():
            import hashlib
            ver = hashlib.md5((SITE / "assets/images/guide" / img).read_bytes()).hexdigest()[:8]
            shot = f'<div class="fshot"><video src="assets/images/guide/{img}?v={ver}" muted loop playsinline autoplay preload="metadata" aria-label="{title}"></video></div>'
        elif (SITE / "assets/images/guide" / img).exists():
            import hashlib
            ver = hashlib.md5((SITE / "assets/images/guide" / img).read_bytes()).hexdigest()[:8]
            shot = f'<div class="fshot"><img src="assets/images/guide/{img}?v={ver}" alt="{title}" loading="lazy"></div>'
        else:
            shot = '<div class="fshot empty"><span>צילום מסך יתווסף כאן</span></div>'
        tile = f'<span class="tile">{i}</span>' if len(steps) > 1 else ''
        out.append(f'''<li class="fstep"><div class="ftext">{tile}<div><h3>{title}</h3><p>{text}</p></div></div>{shot}</li>''')
        if i < len(steps):
            out.append('<li class="farrow" aria-hidden="true">↓</li>')
    return f'\n                <ol class="flow">{"".join(out)}</ol>'


def fullvid(src, alt):
    return f'\n                <div class="fvid"><span>ככה זה נראה, מההתחלה ועד הסוף. לחיצה עוצרת, לחיצה נוספת ממשיכה.</span><video src="{src}" muted loop playsinline autoplay preload="metadata" aria-label="{alt}"></video></div>'


def gtable(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'\n                <div class="gtbl-wrap"><table class="gtbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def when(left, right):
    def col(title, items):
        li = "".join(f"<li>{x}</li>" for x in items)
        return f'<div class="when-col"><h3>{title}</h3><ul>{li}</ul></div>'
    return f'\n                <div class="when">{col(*right)}{col(*left)}</div>'


build_chapter(
    2, "לאותה חברה יש שני כלים. אחד כמו יועץ שעונה לכם, השני כמו בעל מקצוע שבא ובונה.",
    [("קלוד: שיחה", "שואלים ומקבלים תשובה, רעיון או טקסט. הוא לא נוגע בקבצים"),
     ("קלוד קוד: בנייה", "עובד בעצמו על הקבצים של הפרויקט ובונה אתר או מערכת"),
     ("מה אנחנו בוחרים", "קלוד קוד, כי במדריך הזה בונים")],
    "שניהם כלולים באותו מנוי",
    extra=when(("משתמשים בקלוד כש…", ["כותבים מייל או פוסט", "מנתחים מסמך", "מחפשים רעיון או עצה"]),
               ("משתמשים בקלוד קוד כש…", ["בונים אתר", "משנים ומתקנים אתר קיים", "מעלים אותו לאוויר"]))
          + '\n                <p class="more-link">רוצים את התמונה המלאה? <a href="article-what-is-claude-code.html">מה זה קלוד קוד, בהסבר פשוט</a></p>'
          + '\n                <p class="more-link">עוד לא הכרתם את קלוד? <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a></p>'
          + '\n                <p class="more-link">שמעתם על Cowork? <a href="article-claude-code-vs-cowork.html">מה ההבדל בין קלוד קוד לקלוד Cowork</a></p>',
)


build_chapter(
    3, "החשבון הוא המפתח שלכם לקלוד. פותחים אותו פעם אחת.", [],
    "אם משהו נראה אחרת אצלכם, זה בסדר",
    flow=flow([
        ("נכנסים לאתר", 'בדפדפן נכנסים ל-<a href="https://claude.ai" target="_blank" rel="noopener">claude.ai</a>.', "claude-signup-1.png"),
        ("בוחרים איך נרשמים", "ממשיכים עם Google, או כותבים מייל. עם Google מדלגים על הצעד הבא.", "claude-signup-2.png"),
        ("מקלידים את הקוד מהמייל", "קלוד שולח קוד למייל. מעתיקים אותו וכותבים בחלון.", "claude-signup-3.png"),
        ("כותבים שם ומאשרים", 'כותבים את השם שלכם ומאשרים את התנאים.<small class="fnote">יכול להיות שיהיו עוד כמה שאלות, פשוט תזרמו עם זה.</small>', "claude-signup-4.png"),
        ("בוחרים מסלול", 'בשביל לעבוד עם קלוד קוד, חייבים את המנוי בתשלום. לפחות Pro, 20 דולר בחודש.<small class="fnote">בוחרים מנוי חודשי, לא שנתי.</small>', "claude-signup-5.png"),
        ("הגעתם!", "רואים את מסך הצ'אט. החשבון מוכן.", "claude-signup-6.png"),
    ]),
    extra='\n                <p class="more-link">מה אפשר לבקש ממנו כבר עכשיו? <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a></p>',
)


build_chapter(
    4, "באפליקציה הזאת עובדים עם קלוד קוד. מורידים, מתקינים ונכנסים.", [],
    "אם משהו נראה אחרת אצלכם, זה בסדר",
    flow=flow([
        ("נכנסים לדף ההורדה", 'בדפדפן נכנסים ל-<a href="https://claude.com/download" target="_blank" rel="noopener">claude.com/download</a>.', "claude-install-1.png"),
        ("מורידים לפי המחשב", "לוחצים על Mac או על Windows. הקובץ יורד לבד.", "claude-install-2.png"),
        ("פותחים את הקובץ", "לוחצים עליו פעמיים ומאשרים התקנה.", "claude-install-3.png"),
        ("נכנסים לחשבון", "פותחים את קלוד ומתחברים עם אותו מייל מהפרק הקודם.", "claude-install-4.png"),
        ("לוחצים על Code", "למעלה בוחרים בלשונית Code. זה המקום שבו בונים.", "claude-install-5.png"),
    ]),
    extra='\n                <p class="more-link">אין לשונית Code או שמופיעה שגיאה? <a href="article-claude-code-not-working.html">קלוד קוד לא עובד: הבעיות הנפוצות ואיך פותרים אותן</a></p>',
)


build_chapter(
    5, "",
    [("מה זה GitHub", "כמו Google Drive, רק לפרויקטים של קוד: שם שמורים כל הקבצים, התיקיות ובקיצור כל הקוד של האתר"),
     ("למה צריך אותו", "קלוד קוד לוקח משם את הפרויקט, עובד עליו ושומר בחזרה"),
     ("מחיר", "חשבון חינמי מספיק")],
    "בשיעור הבא נלמד איך פותחים פרויקט חדש (ריפו)",
    top='<h2 class="lesson-intro">עד עכשיו הבנו ופתחנו משתמש בקלוד. עכשיו פותחים משתמש ב-GitHub</h2>',
    flow=flow([
        ("נכנסים ולוחצים על Sign up", 'בדפדפן נכנסים ל-<a href="https://github.com" target="_blank" rel="noopener">github.com</a> ולוחצים למעלה על Sign up.', "github-1.mp4"),
        ("ממשיכים עם Google (מומלץ)", 'לוחצים על Continue with Google. כך לא צריך סיסמה חדשה.', "github-2.mp4"),
        ("בוחרים את חשבון Google", 'בוחרים את המייל שלכם מהרשימה.', "github-3.mp4"),
        ("הגעתם!", 'רואים את הדף הראשי של GitHub. החשבון מוכן.', "github-4.mp4"),
    ]),
    extra=fullvid("assets/images/guide/github-signup.mp4", "הרשמה ל-GitHub מההתחלה ועד הסוף"),
)


build_chapter(
    6, "",
    [("ריפו (Repo) ב-GitHub", "אפשר פשוט לקרוא לזה פרויקט. זאת בעצם תיקייה אחת ששמור בה כל הקוד של האתר"),
     ("היסטוריה", "הריפו זוכר כל שינוי, אז תמיד אפשר לחזור אחורה"),
     ("ריפו אחד לכל פרויקט", "לא מערבבים פרויקטים באותו ריפו"),
     (None, "דוגמאות"),
     ("אתר תדמית לנגר", "ריפו 1, בשם: carpenter-website"),
     ("מערכת ניהול לקוחות לסלון לק ג'ל", "ריפו 2, בשם: nail-salon-crm")],
    "זה הכול ב-GitHub. חוזרים לקלוד, ובהמשך נחבר את קלוד ו-GitHub ביחד",
    flow=flow([
        ("לוחצים על New repository", 'ב-<a href="https://github.com/new" target="_blank" rel="noopener">GitHub</a> לוחצים על הכפתור הירוק New repository.', "github-repo-1.mp4"),
        ("נותנים שם לריפו", "שם באנגלית, בלי רווחים. למשל new-website-carpenter.", "github-repo-2.mp4"),
        ("בוחרים Private", 'Private אומר שרק אתם רואים אותו.<small class="fnote">אפשר תמיד לשנות אחר כך.</small>', "github-repo-3.mp4"),
        ("לוחצים Create repository", "הריפו נוצר. הוא ריק בינתיים, וקלוד קוד ימלא אותו.", "github-repo-4.mp4"),
    ]),
    extra=fullvid("assets/images/guide/github-repo.mp4", "פתיחת ריפו מההתחלה ועד הסוף"),
)


build_chapter(
    7, "לפני שבונים, מכירים את המסך. כל מספר בתמונה מוסבר ליד.", [],
    "בפרקים הבאים מכירים כל אחד מהם לעומק",
    top=split("assets/images/guide/claude-map.png", "המסך של קלוד קוד עם מספרים", [
     ("מצב בנייה", "הלשונית Code. כאן קלוד בונה. בלשונית קלוד (Claude) רק משוחחים"),
     ("משימה חדשה", "הכפתור New. מתחיל שיחה חדשה מאפס"),
     ("תיבת הכתיבה", "כאן כותבים מה רוצים שקלוד יעשה, בעברית רגילה"),
     ("מיקום הפרויקט", "איפה קלוד עובד: על המחשב שלכם או בענן"),
     ("בחירת הפרויקט", "הכפתור Repo. על איזו תיקייה ב-GitHub עובדים"),
     ("בחירת המודל", "איזה מוח עושה את העבודה, למשל Opus 5.5"),
     ("הרשאות", "כמה קלוד עושה לבד בלי לשאול, למשל Auto"),
     ("מצב המנוי", "העיגול הקטן. כמה נשאר לכם מהמנוי")]),
)


build_chapter(
    8, "איפה הפרויקט שלכם נמצא, ואיפה קלוד עובד עליו.",
    [("על המחשב שלכם (Local)", "הפרויקט יושב רק אצלכם. כשהמחשב כבוי, אי אפשר לעבוד עליו"),
     ("בענן (Cloud)", "הפרויקט יושב באינטרנט. נכנסים אליו מכל מחשב ומהטלפון"),
     ("מה אנחנו בוחרים", "ענן. עובדים מכל מקום ולא צריך להתקין כלום")],
    "רואים ציור של ענן למטה? אתם במקום הנכון",
    flow=flow([
        ("איך יודעים שאתם בענן", "למטה משמאל מופיע ציור של ענן.", "claude-code-cloud.png"),
        ("איך יודעים שאתם על המחשב", 'למטה כתוב This computer. לוחצים עליו ובוחרים ענן.', "claude-code-local.png"),
    ]),
)


build_chapter(
    9, "המודל הוא המוח שעושה את העבודה. בוחרים מוח לפי גודל המשימה.",
    [("Fable: הכי חזק שיש", "לבעיות הכי קשות. איטי יותר וצורך הכי הרבה מהמנוי"),
     ("Opus: חכם מאוד", "לבנייה של דברים גדולים. צורך הרבה מהמנוי"),
     ("Sonnet: חכם ומהיר", "לרוב העבודה היומיומית. חוסך במנוי"),
     ("Haiku: הכי מהיר", "למשימות קטנות ופשוטות. כמעט לא צורך מהמנוי"),
     ("Effort: זמן חשיבה", "כמה זמן המוח חושב לפני שהוא עונה. יותר זמן = יותר מדויק ויותר צריכה"),
     ("מה אנחנו בוחרים", "תלוי במשימה: ככל שהיא גדולה וקשה יותר, בוחרים מוח חזק יותר"),
     (None, "דוגמאות"),
     ("לתקן מילה או צבע באתר", "Haiku"),
     ("להוסיף עמוד או לשנות עיצוב", "Sonnet"),
     ("לבנות אתר שלם או מערכת", "Opus"),
     ("משהו מסובך ש-Opus נתקע בו", "Fable")],
    "אפשר להחליף מודל בכל רגע",
    flow=flow([
        ("איפה מחליפים", "לוחצים על שם המודל למטה מימין, ובוחרים מהרשימה.", "claude-models.png"),
    ]),
)


build_chapter(
    10, "לפני כל פעולה קלוד יכול לשאול אתכם, או פשוט לעשות. כאן קובעים את זה.",
    [("Auto: מחליט לבד", "עושה את רוב הדברים לבד, ושואל רק כשמשהו חשוב"),
     ("Accept edits: עריכת קבצים בלי לשאול", "משנה קבצים לבד, ושואל לפני כל דבר אחר"),
     ("Plan: קודם תוכנית", "מספר מה הוא מתכנן, ובונה רק אחרי שאישרתם"),
     ("מה אנחנו בוחרים", "Auto. כשרוצים לראות קודם מה הוא יעשה, Plan")],
    "אפשר להחליף בכל רגע",
    flow=flow([
        ("איפה מחליפים", "לוחצים על Auto למטה, ובוחרים מהרשימה.", "claude-permissions.png"),
    ]),
)


build_chapter(
    11, "המנוי נותן כמות עבודה מוגבלת, כמו חבילת גלישה. והיא מתמלאת מחדש.",
    [("מגבלת 5 שעות", "כמות עבודה ל-5 שעות, שמתחילות מההודעה הראשונה"),
     ("מגבלה שבועית", "כמות לכל השבוע. מתאפסת פעם בשבוע"),
     ("נגמר?", "מחכים לאיפוס, או עוברים למודל שמשתמש פחות, כמו Sonnet")],
    "שווה להציץ מדי פעם",
    flow=flow([
        ("איפה רואים", "לוחצים על העיגול הקטן בפינה למטה. רואים כמה כבר נוצל.", "claude-usage.png"),
    ]),
    extra='\n                <p class="more-link">רוצים יותר עבודה בחודש? <a href="article-claude-code-price.html">כמה עולה קלוד קוד, וכל המנויים</a></p>'
          + '\n                <p class="more-link">מופיעה הודעת שגיאה אחרת? <a href="article-claude-code-not-working.html">מה אומרות ההודעות של קלוד קוד ומה עושים</a></p>',
)


build_chapter(
    12, "דרך ההגדרות של קלוד תוכלו להוסיף יכולות חדשות, לחבר כלים חיצוניים ולהתקין תוספים.", [
     (None, "שלושה סוגי תוספות"),
     ("חיבורים (Connectors)", "מחברים את קלוד לכלים ואתרים חיצוניים, כמו Gmail ו-GitHub"),
     ("מיומנויות (Skills)", "נותנים לקלוד יכולות של מומחים, למשל לנהל לכם את הקמפיינים"),
     ("חבילות (Plugins)", "כמה תוספות יחד בהתקנה אחת")],
    "בפרקים הבאים מכירים כל סוג לעומק",
    top=split("assets/images/guide/settings-map.png", "מסך ההגדרות עם מספרים וחצים", [
     ("ההגדרות", "גלגל השיניים למטה, ליד השם שלכם"),
     ("התאמה אישית", "בתפריט בוחרים Customize"),
     ("סוג התוספת", "למעלה בוחרים: Connectors, Skills או Plugins"),
     ("שלי או חדשות", "Yours: מה שכבר הוספתם. Discover: החנות, שם מוצאים חדשות")]),
)


build_chapter(
    13, "חיבור הוא כמו לתת לקלוד מפתח לחשבון שלכם בשירות אחר, כדי שיעבוד שם בשבילכם.",
    [("מה זה נותן", "קלוד פועל בעצמו בשירות: שומר קוד, קורא מיילים, מעדכן נתונים"),
     ("מה זה דורש", "מתחברים פעם אחת עם החשבון שלכם בשירות ומאשרים"),
     ("חיבור רשמי", "כל החיבורים הרשמיים של קלוד נמצאים בלשונית Discover"),
     ("חיבור שלא מופיע", "כלי חיצוני שאין לו חיבור רשמי מוסיפים בכפתור Add בצד"),
     (None, "דוגמאות"),
     ("GitHub", "קלוד שומר שם את הקוד של האתר"),
     ("Gmail", "קלוד קורא מיילים וכותב טיוטות"),
     ("Facebook", "קלוד מנהל ובודק את הקמפיינים הממומנים שלכם")],
    "אפשר לנתק חיבור בכל רגע",
    extra='\n                <p class="more-link">מה עומד מאחורי החיבורים? <a href="article-what-is-mcp.html">מה זה MCP, בהסבר פשוט</a></p>',
    flow=flow([
        ("איפה רואים ומוסיפים", 'בלשונית Connectors, תחת Yours, רואים מה כבר מחובר. בלשונית Discover מוסיפים קונקטורים חדשים.<small class="fnote">כתוב Reconnect? החיבור התנתק. לוחצים ומתחברים שוב.</small>', "settings-connectors.png"),
    ]),
)


build_chapter(
    14, "מיומנות (Skill) היא כמו מדריך עבודה של מומחה: הוראות כתובות שמלמדות את קלוד לעשות משימה מסוימת בדיוק כמו שמומחה היה עושה אותה.",
    [("מה זה נותן", "קלוד עובד בשיטה קבועה ומוכחת, ולא צריך להסביר לו מחדש כל פעם איך עושים את זה"),
     ("איך זה מופעל", "קלוד משתמש בה לבד כשהיא מתאימה, או שכותבים / ובוחרים את המיומנות המתאימה"),
     ("במה זה שונה מחיבור", "מיומנות היא רק ידע. היא לא נכנסת לשום חשבון שלכם"),
     ("מיומנויות של Anthropic", "מוכנות בלשונית Discover. לוחצים + והן נוספות"),
     ("מיומנויות מאתרים אחרים", "הורדתם מיומנות מאתר אחר? לוחצים על הכפתור הלבן Add ומעלים אותה"),
     (None, "דוגמאות"),
     ("עיצוב אתרים", "קלוד מעצב לפי כללים של מעצבים מקצועיים"),
     ("כתיבה בעברית", "טקסטים שיווקיים בעברית טובה ונכונה"),
     ("קמפיינים בפייסבוק", "קלוד מנהל קמפיינים כמו קמפיינר מומחה")],
    "אפשר להסיר מיומנות בכל רגע",
    extra='\n                <p class="more-link">אילו מיומנויות כדאי להוסיף? <a href="article-claude-skills.html">10 סקילים שכדאי להתקין בקלוד</a></p>',
    flow=flow([
        ("איפה מוסיפים", "בלשונית Skills, תחת Discover, או בכפתור Add.", "settings-skills.png"),
        ("איך מפעילים בשם", "כותבים / ואת השם שלה בתיבת הכתיבה.", "skill-slash.png"),
    ]),
)


build_chapter(
    15, "חבילה היא כמו ארגז כלים: בהתקנה אחת מקבלים כמה מיומנויות, חיבורים ופקודות שעובדים יחד.",
    [("מה זה נותן", "תחום שלם מוכן לעבודה, בלי להרכיב לבד חלק אחרי חלק"),
     ("על מה לשים לב", "מתקינים רק ממקור מוכר. ליד כל חבילה כתוב מי יצר אותה, כמו by Anthropic"),
     (None, "דוגמאות"),
     ("Marketing", "כותב פוסטים ומיילים ללקוחות, ומתכנן קמפיין לפי העסק שלכם"),
     ("Customer Support", "עונה לפניות של לקוחות ומסדר שאלות נפוצות לאתר")],
    "אפשר להסיר חבילה בכל רגע",
    flow=flow([
        ("איפה מוסיפים", "בלשונית Plugins, תחת Discover, לוחצים על + או על Add.", "settings-plugins.png"),
    ]),
)


build_chapter(
    16, "סקיל הוא המיומנות מפרק 14. ככה מורידים אחד מהאתר, מתקינים אותו בקלוד ומפעילים אותו על האתר שלכם.",
    [("הסקיל בסרטון", "בדיקת מהירות לאתר: בודק כמה מהר האתר נטען ומתקן את מה שמאט אותו"),
     ("מאיפה מורידים", "מעמוד הסקיל באתר שלנו, בקובץ ZIP אחד"),
     ("איפה מתקינים", "באפליקציה של קלוד, בכפתור Add שבעמוד Plugins")],
    "מתקינים פעם אחת, והסקיל זמין בכל משימה",
    extra=tip("רוצים סקיל מסוים בשם? כותבים / בתיבת הכתיבה ובוחרים אותו מהרשימה.")
     + '\n                <p class="more-link">סקילים מוכנים בחינם ובעברית: <a href="skills.html">כל הסקילים שלנו</a></p>'
     + '\n                <p class="more-link">לא יודעים במה להתחיל? <a href="article-claude-skills.html">10 סקילים שכדאי להתקין בקלוד</a></p>',
    flow=flow([
        ("מורידים את הסקיל", 'נכנסים לעמוד של הסקיל, למשל <a href="skill-site-speed.html">בדיקת מהירות לאתר</a>, ולוחצים "הורדה חינם (ZIP)". מתקבל קובץ אחד בתיקיית ההורדות, ולא צריך לפתוח אותו.', "skilluse-1.mp4"),
        ("מגיעים למקום ההוספה", 'באפליקציה של קלוד לוחצים על השם שלכם למטה בצד, ובתפריט בוחרים Settings. בהגדרות לוחצים Plugins, עוברים ללשונית Skills ולוחצים Browse plugins. בעמוד שנפתח לוחצים Add למעלה, ואז Upload plugin.', "skilluse-2.mp4"),
        ("מעלים את הקובץ", 'לוחצים browse, בוחרים את קובץ ה-ZIP שהורדתם ולוחצים Upload.<small class="fnote">כשקופצת ההודעה "is added", הסקיל מותקן.</small>', "skilluse-3.mp4"),
        ("פותחים משימה ומבקשים", 'לוחצים New, בודקים שלמטה נבחר הריפו של האתר, וכותבים בעברית מה רוצים. אצלנו: "תבדוק את מהירות האתר שלי ואם אפשר לשפר אותו".', "skilluse-4.mp4"),
        ("קלוד עובד עם הסקיל", 'קלוד מפעיל את הסקיל לבד, בודק את האתר, מתקן ומודד שוב. זה לקח כעשר דקות. בסוף הוא כותב בעברית מה השתנה.<small class="fnote">אצלנו דף הבית בטלפון עלה מציון 45 ל-72, ונטען ב-2.2 שניות במקום 7.6.</small>', "skilluse-5.mp4"),
    ]),
)


build_chapter(
    17, "מחברים את קלוד לשירותים שאתם עובדים איתם כל יום, והוא מחפש בהם, מעדכן אותם ומעביר מידע מאחד לשני.",
    [("מה החיבור עושה", "קלוד נכנס לשירות בשמכם ועושה שם פעולות, כמו שאתם הייתם עושים בעצמכם"),
     ("שירותים שמדברים ביניהם", "כשמחוברים כמה שירותים, קלוד לוקח מידע מאחד ומשתמש בו בשני"),
     ("מה צריך לעשות", "מתחברים פעם אחת עם החשבון שלכם ומאשרים. מאותו רגע החיבור זמין בכל משימה"),
     (None, "דוגמאות"),
     ("מחברים את Gmail", "\"תמצא את כל החשבוניות מהחודש האחרון ותגיד לי כמה שילמתי\""),
     ("מחברים את Google Drive", "\"תפתח את המחירון בדרייב ותעדכן לפיו את המחירים באתר\""),
     ("מחברים את ה-CRM (מערכת ניהול הלקוחות)", "\"תכניס ל-CRM כל לקוח שהשאיר פרטים באתר השבוע\""),
     ("כולם יחד", "\"תמצא ב-Gmail פניות של לקוחות חדשים, תוסיף אותם ל-CRM ותשמור סיכום בדרייב\"")],
    "מחברים פעם אחת, והחיבור זמין בכל משימה",
    extra=tip("רוצים לנתק? בעמוד Plugins לוחצים על שלוש הנקודות שליד השירות."),
    flow='\n                <h2 class="lesson-intro">בסרטון: מחברים את Gmail, ומבקשים מקלוד למצוא קניות במיילים</h2>' + flow([
        ("מגיעים לרשימת החיבורים", 'לוחצים על השם שלכם למטה בצד, ובתפריט בוחרים Settings. בהגדרות לוחצים Plugins, עוברים ללשונית Connectors ולוחצים Browse plugins.', "connect-1.mp4"),
        ("מחברים את Gmail", 'מוצאים את Gmail ולוחצים על ה-+ שלידו. נפתח דפדפן, שם בוחרים את חשבון הגוגל ולוחצים "המשך".<small class="fnote">כשמופיעה ההודעה "Connected to Gmail", קלוד מחובר למייל שלכם.</small>', "connect-2.mp4"),
        ("מבקשים משהו מהמייל", 'לוחצים New וכותבים בעברית מה רוצים. אצלנו: "תמצא לי מייל מ-eBay ותגיד לי איזה קלפי פוקימון קניתי בשנה האחרונה".', "connect-3.mp4"),
        ("קלוד מחפש במייל לבד", 'קלוד נכנס ל-Gmail, עובר על המיילים מ-eBay וכותב רשימה מסודרת: מה קניתם, מתי ובכמה.<small class="fnote">אצלנו הוא עבר על 10 מיילים ומצא 14 קלפים ב-6 הזמנות, בפחות מדקה.</small>', "connect-4.mp4"),
    ]),
)


build_chapter(
    18, "ככל שמסבירים לקלוד ברור יותר, מקבלים משהו קרוב יותר למה שרציתם.",
    [(None, "דוגמאות"),
     ("בקשה חלשה", "\"תבנה לי אתר\""),
     ("בקשה טובה", "\"תבנה דף נחיתה לנגר. בראש תמונות עבודות וכותרת, אחריהן השירותים: פרגולות, גדרות ושולחנות. בסוף טופס יצירת קשר. צבעים חמים של עץ.\"")],
    "לא צריך מילים טכניות. מסבירים כמו לבן אדם",
    top=vrows([("מה בונים", "סוג הדבר: דף נחיתה, אתר תדמית, מערכת לניהול לקוחות"),
     ("בשביל מי", "העסק, מה הוא עושה ומי הלקוחות שלו"),
     ("מה צריך להופיע", "שירותים, תמונות, טלפון, טופס יצירת קשר"),
     ("איך זה נראה", "צבעים, סגנון ותחושה, למשל חם, נקי, יוקרתי")])
     + tip("אפשר לדבר במקום להקליד: לוחצים על המיקרופון בתיבת הכתיבה ומדברים בעברית.")
     + tip("אחרי הבנייה הראשונה מבקשים כמה שינויים בהודעה אחת, וחוסכים במנוי. רק שיהיו קשורים, למשל כמה תיקונים באותו עמוד."),
    extra='\n                <p class="more-link">לשיטה הזאת קוראים וייב קודינג: <a href="article-vibe-coding.html">מה זה וייב קודינג</a></p>'
          + '\n                <p class="more-link">רוצים להבין מה זה פרומפט בכלל? <a href="article-what-is-prompt.html">מה זה פרומפט ואיך כותבים פרומפט טוב</a></p>'
          + '\n                <p class="more-link">צריכים רעיון? <a href="article-claude-code-examples.html">10 דוגמאות למה אפשר לבנות עם קלוד קוד</a></p>'
          + '\n                <p class="more-link">עובדים עם קלוד קוד ורוצים לעבוד חלק יותר? <a href="article-claude-code-tips.html">קלוד קוד טיפים למתחילים</a></p>',
)


build_chapter(
    19, "מחברים את הריפו לקלוד, ובונים בו את האתר הראשון.",
    [("חיבור GitHub", "פעם אחת. קלוד מקבל אישור להיכנס לחשבון שלכם"),
     ("בחירת הריפו", "בכל משימה בוחרים על איזה פרויקט עובדים"),
     ("הבנייה", "קלוד בונה את האתר ושומר אותו בריפו")],
    "בפרק הבא מעלים את האתר לאוויר",
    extra=tip("רוצים ריפו חדש? אומרים לקלוד: \"תפתח ריפו חדש לפרויקט חדש\".")
          + '\n                <p class="more-link">מה קורה פה בעצם? <a href="article-vibe-coding.html">מה זה וייב קודינג, ואיך עושים את זה עם קלוד קוד</a></p>',
    flow=flow([
        ("מחברים את GitHub כקונקטור", "בהגדרות: Customize ← Connectors ← Discover ← מחפשים GitHub. לוחצים Connect ומאשרים בדפדפן.", "first-1.mp4"),
        ("נותנים לקלוד גישה לריפו", 'לוחצים Fix ומאשרים בכל חלון שקופץ.<small class="fnote">אם מבקשים קוד, הוא נשלח למייל שלכם.</small>', "first-2.mp4"),
        ("בוחרים את הריפו", 'לוחצים Repo ובוחרים את הריפו שלכם. וזהו. מעכשיו ה-GitHub שלכם מחובר לקלוד.<small class="fnote">מעכשיו לא צריך לעשות יותר כלום באתר של GitHub, קלוד עושה הכול בשבילכם. בכל פרויקט שבונים, בוחרים את הריפו שלו.</small>', "first-3.mp4"),
        ("מבקשים מה לבנות", "כותבים מה רוצים ושולחים. קלוד בונה.", "first-4.mp4"),
    ]),
)


build_chapter(
    20, "כדי שכל אחד יוכל להיכנס לאתר, מחברים את הפרויקט ל-4CODE.",
    [("מה זה 4CODE", "שרת. כדי שכולם יוכלו להיכנס למערכת שבניתם, מעלים אותה לשרת מאובטח באינטרנט")],
    "מעכשיו האתר באוויר, וכל שינוי עולה לבד",
    extra=f'''
                <div class="coupon">קופון לחודש ראשון בחינם ב-4CODE: <code>{COUPON}</code><button type="button" class="btn-2 sm" id="guide-copy" data-code="{COUPON}">העתקה</button></div>
                <p class="more-link">רוצים לראות עוד דרכים, גם בחינם? <a href="article-website-online.html">איך מעלים אתר לאוויר עם קלוד קוד</a></p>''',
    flow=flow([
        ("בוחרים מסלול", 'ב-⟦go:4code.co.il/pricing|4code.co.il⟧ לוחצים על מסלולים ובוחרים מסלול.', "4code-1.mp4"),
        ("ממלאים את הפרטים שלכם", "ממלאים את הטופס, מאשרים, ונכנסים ללוח הבקרה של 4CODE.", "4code-details.mp4"),
        ("יוצרים פרויקט", "בתפריט הצד בוחרים בפרויקטים, ואז \"יצירת פרויקט חדש\". נותנים שם ונכנסים אליו.", "4code-3.mp4"),
        ("בוחרים את פרויקט ה-GitHub שלכם", 'לוחצים על GitHub, בוחרים את הריפו מפרק 19 ומאשרים.<small class="fnote">מחברים את הפרויקט פעם אחת ל-4CODE, וזהו. הכול מתעדכן לבד.</small>', "4code-4.mp4"),
        ("בוחרים את הריפו ומפרסמים", 'בוחרים את הריפו שלכם ולוחצים "פריסה". 4CODE מעלה את האתר לבד.<small class="fnote">כשרואים "פועל" בירוק, האתר באוויר.</small>', "4code-repo.mp4"),
        ("מקבלים כתובת בחינם", 'האתר מקבל כתובת חינמית מ-4CODE (סאב-דומיין). מוצאים אותה תחת דומיין.<small class="fnote">ככה לא חייבים לקנות דומיין בהתחלה.</small>', "4code-domain.png"),
    ]),
)


build_chapter(
    21, "דאטה בייס (מסד נתונים)",
    [("דאטה בייס", "המקום שבו האתר שומר מידע. אם המערכת שלכם צריכה לנהל משתמשים, הזמנות, תורים, תשלומים או הודעות מטפסים, צריך דאטה בייס"),
     ("Supabase", "החברה שמחזיקה את הדאטה בייס בשבילכם. קלוד יודע לחבר אותו לאתר"),
     ("מה אנחנו בוחרים", "מתחילים בלי. כשצריך, מבקשים מקלוד לחבר Supabase והוא מסביר מה לעשות")],
    "Supabase חינמי להתחלה",
    extra=gtable(["מה בונים", "צריך דאטה בייס?"], [
        ("דף נחיתה או אתר תדמית", "לא. הטופס יכול פשוט לשלוח מייל"),
        ("גלריה, מחירון, פרטי קשר", "לא. אלה דברים קבועים שלא משתנים"),
        ("יומן תורים", "כן. האתר צריך לזכור אילו שעות תפוסות"),
        ("הרשמה ואזור אישי", "כן. כל משתמש נכנס עם שם וסיסמה"),
        ("חנות עם הזמנות", "כן. צריך לשמור מי הזמין מה"),
        ("מערכת ניהול לקוחות", "כן. כל המידע על הלקוחות נשמר שם")]),
)


build_chapter(
    22, "כמה הרגלים קטנים ששומרים על הפרויקט מסודר ובטוח.",
    [("ריפו אחד לכל פרויקט", "לא מערבבים שני אתרים באותו ריפו"),
     ("בודקים את הריפו לפני ששולחים", "למטה בתיבת הכתיבה רואים על איזה ריפו קלוד עובד"),
     ("ריפו פרטי", "בוחרים Private, ככה רק אתם רואים את הקוד"),
     ("סיסמאות לא נכנסות לאתר", "מבקשים מקלוד לשמור אותן בצד, ולא בתוך הקוד"),
     ],
    "אלה ההרגלים. השאר קלוד עושה",
    extra='\n                <div class="note-box key-box"><b>הכי חשוב:</b><span>לפני שהאתר עולה לאוויר, מריצים עליו את <a href="skill-security.html">סקיל בדיקת האבטחה</a> שלנו. הוא מוצא פרצות ומסביר בעברית פשוטה מה לתקן.</span></div>',
)


build_chapter(
    23, "משהו לא עובד? כמעט תמיד מספיק לספר לקלוד מה קרה.",
    [("מופיעה שגיאה", "מצלמים את המסך או מעתיקים את ההודעה, ושולחים לקלוד"),
     ("משהו התקלקל אחרי שינוי", "כותבים לקלוד: \"תחזיר את האתר למצב שהיה לפני השינוי האחרון\""),
     ("השינוי לא מופיע באתר", "מחכים דקה-שתיים ומרעננים את הדף"),
     ("קלוד חוזר על אותה טעות", "פותחים משימה חדשה ומסבירים מחדש, בקצרה"),
     ("קלוד עצר באמצע", "כותבים \"תמשיך\""),
     ("נגמרה כמות העבודה", "מחכים לאיפוס, כמו בפרק 11")],
    "לא צריך להבין מה נשבר. צריך רק לספר",
    extra=tip("אפשר להדביק צילום מסך ישר לתיבת הכתיבה. קלוד רואה אותו ומבין מה הבעיה."),
)


build_chapter(
    24, "יש לכם אתר באוויר. מכאן ממשיכים לפי מה שהעסק צריך.",
    [("כתובת פרטית", "קונים שם כמו carpenter.co.il דרך 4CODE ומחברים לאתר"),
     ("עוד עמודים", "מבקשים מקלוד להוסיף עמוד שירותים, גלריה או שאלות נפוצות"),
     ("להופיע בגוגל", "מבקשים מקלוד לסדר את האתר כך שגוגל ימצא אותו"),
     ("מערכת שזוכרת", "תורים, הרשמה או הזמנות, עם Supabase מפרק 21"),
     (None, "דוגמאות לבקשה הבאה"),
     ("עמוד חדש", "\"תוסיף עמוד גלריה עם 12 תמונות של עבודות, וקישור אליו בתפריט\""),
     ("גוגל", "\"תסדר את האתר כך שיופיע בגוגל כשמחפשים נגר בחיפה\"")],
    "נתקעתם? חוזרים לפרק 23",
    extra='\n                <p class="more-link">רק דף אחד לשתף, או שירות אחסון אחר? <a href="article-website-online.html">איך מעלים אתר לאוויר: 3 דרכים</a></p>'
          + '\n                <p class="more-link">רוצים עוד? <a href="articles.html">כל המאמרים</a></p>',
)


# =====================================================================
# מדריך: עורך סרטונים בתוך קלוד קוד (video-editor-N.html). אותו מסך כמו המדריך לקלוד קוד.
# =====================================================================
VG_CHAPTERS = [
    ("מה זה עורך סרטונים בקלוד", 2), ("תיקיית הפרויקט", 3), ("מתקינים את הכלים", 4), ("ההעדפות שלכם", 4),
    ("קובץ הטעויות", 3), ("עריכה ראשונה, בלי רינדור", 4), ("תצוגה מקדימה ותיקונים", 4), ("רינדור: הסרטון הסופי", 3),
]
VG_GROUPS = [("מכינים את העורך", 1, 3), ("מלמדים אותו את הסגנון", 4, 5), ("עורכים סרטון", 6, 8)]
VG_JS = (GUIDE_JS.replace("'freeai-guide-done'", "'freeai-video-done'").replace("'guide-' + CURRENT", "'video-editor-' + CURRENT")
         .replace("freeai-side-y", "freeai-vside-y"))
PCOPY_JS = """<script>
document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.pcopy');
  var w=e.target.closest&&e.target.closest('.vc-swap');
  if(w){var sp=w.closest('.split'),im=sp&&sp.querySelector('.fshot img');if(!im)return;if(!im.dataset.orig)im.dataset.orig=im.getAttribute('src');var on=w.getAttribute('aria-pressed')!=='true';sp.querySelectorAll('.vc-swap').forEach(function(x){x.setAttribute('aria-pressed','false');x.closest('.vc-i').classList.remove('is-open')});var to=on?w.dataset.img:im.dataset.orig;if(on){w.setAttribute('aria-pressed','true');w.closest('.vc-i').classList.add('is-open')}im.classList.add('is-swap');setTimeout(function(){var n=new Image();n.onload=n.onerror=function(){im.src=to;requestAnimationFrame(function(){im.classList.remove('is-swap')})};n.src=to},180);return;}
  var y=e.target.closest&&e.target.closest('.vc-eye');
  if(y){var li=y.closest('.vc-i'),o=li.classList.toggle('is-open');y.setAttribute('aria-expanded',o);y.setAttribute('aria-label',o?'הסתרת הפרומפט':'הצגת הפרומפט');return;}
  if(!b)return;var t=b.parentNode.querySelector('template.vc-p');
  navigator.clipboard.writeText(t.innerHTML.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&amp;/g,'&').trim());var old=b.textContent;b.textContent='הועתק ✓';setTimeout(function(){b.textContent=old},1800);
});
</script>"""


def vg_sidebar(current):
    groups = []
    for title, a, b in VG_GROUPS:
        items = []
        for i in range(a, b + 1):
            name = VG_CHAPTERS[i - 1][0]
            cls = "ch" + (" is-on" if i == current else "")
            cur = ' aria-current="page"' if i == current else ""
            items.append(f'<li><a href="video-editor-{i}.html" class="{cls}" data-ch="{i}"{cur}><span class="num">{i}</span><span class="nm">{name}</span>{_ico(ICO["check"], "dot")}</a></li>')
        groups.append(f'<div class="ds-group"><div class="ds-group-title">{title}</div><ol class="chs">{"".join(items)}</ol></div>')
    return f'''<aside class="ds-side" id="ds-side">
            <div class="lv-brand"><a href="index.html" class="lv-logo" aria-label="Free AI, לדף הבית"><img src="assets/images/logo/favicon.svg" alt="" width="32" height="32"></a>
                <div class="lv-bt"><b>מדריך עריכת סרטונים</b><small id="guide-count"></small></div></div>
            <div class="lv-bprog"><i id="guide-fill"></i></div>
            <div class="ds-scroll">
                {"".join(groups)}
            </div>
            <div class="ds-profile"><span class="avatar">{_ico(ICO["user"])}</span><span class="who"><b>אורח</b><small id="guide-count-2"></small></span></div>
        </aside>'''


def vflow(steps):
    return f'\n                <section class="sec"><div class="card-head"><h3>שלב אחרי שלב</h3></div>{vc_list(steps)}</section>'


VG_TITLE = {
    1: "מדריך עריכת סרטונים ב-Claude: עורך שחותך ומוסיף כתוביות לבד",
    3: "איך מתקינים HyperFrames בקלוד קוד (וגם FFmpeg ו-Node.js)",
    4: "קובץ CLAUDE.md לעריכת סרטונים: ככה קלוד זוכר את הסגנון שלכם",
    8: "איך מרנדרים סרטון בקלוד קוד ומקבלים קובץ MP4",
}


def build_vg_chapter(n, lead, rows, note, flow="", extra="", top=""):
    name, mins = VG_CHAPTERS[n - 1]
    _lh, rows = lead_sec(lead, rows)
    top = _lh + top
    total = len(VG_CHAPTERS)
    last = n == total
    nxt = ' data-next="guides.html"' if last else f' data-next="video-editor-{n + 1}"'
    body = f'''<div class="ds-app">
        {vg_sidebar(n)}
        <div class="ds-overlay" onclick="document.body.classList.remove('side-open')"></div>
        <div class="ds-main">
            <header class="ds-top has-head">
                <button type="button" class="icon-btn ds-burger" aria-label="תפריט" onclick="document.body.classList.toggle('side-open')">{_ico(ICO["menu"])}</button>
                <span class="ds-vsep"></span>
                <div class="page-head"><h1>{name}</h1></div>
                <div class="ds-actions top-menu"><button type="button" class="icon-btn" id="top-menu-btn" aria-label="תפריט האתר" aria-expanded="false" aria-controls="top-menu">{_ico(ICO["lines"])}</button>
                    <div class="menu-pop" id="top-menu" hidden>{site_menu()}</div></div>
            </header>
            <main class="ds-content">
                <article class="lesson">
                    {top}{vrows(rows)}{flow}{extra}
                    <div class="lesson-end"><span>{note}</span><div class="end-btns">{f'<a href="video-editor-{n - 1}.html" class="btn btn-2">→ הפרק הקודם</a>' if n > 1 else ''}<button type="button" class="btn btn-primary" id="guide-done"{nxt}>{"סיימתי, לכל המדריכים ←" if last else "סיימתי, לפרק הבא ←"}</button></div></div>
                </article>
                {FOOTER}
            </main>
        </div>
    </div>'''
    body = more_buttons(body)
    html = clean(GUIDE_PAGE.format(
        title=f"{VG_TITLE.get(n, name + ' – מדריך עריכת סרטונים ב-Claude')} | Free AI",
        desc=f"פרק {n} במדריך עריכת סרטונים ב-Claude, למי שלא מתכנת: {lead}",
        theme=THEME_HEAD, v=CSS_VERSION, body=body,
        script=VG_JS % {"total": total, "current": n} + PCOPY_JS + MORE_JS))
    (SITE / f"video-editor-{n}.html").write_text(html)
    print(f"video-editor-{n}.html done")


build_vg_chapter(
    1, "בסוף המדריך יהיה לכם עורך סרטונים משלכם: שולחים לו סרטון מהטלפון, ומקבלים אותו ערוך ומוכן לאינסטגרם.",
    [("קלוד הוא העורך", "כמו עורך וידאו שעובד אצלכם. אתם אומרים מה רוצים, והוא עורך"),
     ("הכלים הם המספריים שלו", "מחברים לקלוד כלים לחיתוך ולכתוביות, ובעזרתם הוא עורך בעצמו"),
     ("הוא לומד את הסגנון שלכם", "מסבירים פעם אחת איך הסרטון צריך להיראות, והוא זוכר את זה בכל סרטון"),
     (None, "מה צריך"),
     ("אפליקציית קלוד ומנוי בתשלום", "קלוד קוד כלול במנוי. מחשב רגיל מספיק"),
     (None, "מה מקבלים בסוף המדריך"),
     ("סרטון ערוך בלי תוכנת עריכה", "השתיקות חתוכות, יש כתוביות בעברית וכותרת בפתיחה"),
     ("עורך שמשתפר", "כל תיקון שלכם נשמר, והוא לא חוזר על אותה טעות"),
     ("יותר סרטונים באוויר", "מצלמים ושולחים. את הערב של העריכה עושה קלוד")],
    "בפרק הבא פותחים לעורך מקום במחשב",
)


build_vg_chapter(
    2, "תיקייה אחת במחשב שבה גר העורך. כל סרטון שתערכו ייכנס אליה.",
    [("למה תיקייה נפרדת", "קלוד עובד רק על מה שבתיקייה, ולא נוגע בשאר המחשב"),
     ("מה יהיה בה", "הסרטונים, קובץ ההעדפות וקובץ הטעויות")],
    "את התיקייה פותחים פעם אחת. מאז חוזרים אליה בכל עריכה",
    flow=vflow([
        ("יוצרים תיקייה", 'קליק ימני על שולחן העבודה, "תיקייה חדשה", והשם "עורך סרטונים"'),
        ("פותחים משימה חדשה", "באפליקציה של קלוד: לשונית Code, ואז New"),
        ("בוחרים את המחשב ואת התיקייה", 'למטה: Local (המחשב הזה), ואז "עורך סרטונים"'),
    ]),
    extra=tip("כל פעם שרוצים לערוך, פותחים משימה חדשה ובוחרים שוב את אותה תיקייה."),
)


build_vg_chapter(
    3, "כדי לערוך, קלוד צריך שלושה כלים. אתם לא מתקינים אותם: שולחים לקלוד פרומפט אחד, והוא מתקין הכל לבד.",
    [("ספר ההדרכה לעריכה", "HyperFrames. מלמד את קלוד כתוביות וכותרות"),
     ("המספריים", "FFmpeg. חותכים ומחברים את הסרטון"),
     ("המנוע", "Node.js. מפעיל את ספר ההדרכה"),
     ("האוזניים", "Whisper. מקשיב למה שאמרתם וכותב אותו, ומזה נבנות הכתוביות")],
    "מתקינים פעם אחת. לא צריך לחזור על זה בכל סרטון",
    flow=vflow([
        ("שולחים לקלוד את הפרומפט", "",
         "תתקין בתיקייה הזאת את הסקיל HyperFrames של HeyGen. לפני זה תבדוק אם במחשב מותקנים Node.js (גרסה 22 ומעלה) ו-FFmpeg, ומה שחסר תתקין. תוודא שאפשר לתמלל דיבור בעברית. בסוף תגיד לי בעברית פשוטה מה הותקן."),
        ("מאשרים לקלוד להתקין", "בכל פעם שקלוד שואל, לוחצים Allow (אישור)"),
        ("מוודאים שהכל הותקן", "קלוד כותב שהכל מוכן. שגיאה? מעתיקים אותה לקלוד"),
        ("פותחים משימה חדשה", "אחרת הכלים החדשים לא יופיעו אצל קלוד"),
    ]),
    extra='\n                <p class="more-link">מה זה סקיל בכלל? <a href="guide-14.html">מיומנויות (Skills), פרק 14</a></p>',
)


build_vg_chapter(
    4, "מסבירים לקלוד פעם אחת איך אתם אוהבים שהסרטונים ייראו. הוא שומר את זה בקובץ וקורא אותו לפני כל עריכה.",
    [("פורמט", "עומד לרילס (9:16), או שוכב ליוטיוב (16:9)"),
     ("כתוביות", "גודל, צבע, מיקום וכמה מילים בכל פעם"),
     ("צבעים ופונט", "הצבעים של העסק, ופונט שקריא בעברית"),
     ("קצב", "כמה לחתוך: שתיקות, גמגומים, \"אממ\""),
     ("שפה", "בעברית, כדי שהתמלול והכתוביות יהיו בעברית"),
     ("פתיח וסיום", "כותרת בהתחלה, ומה מופיע בסוף"),
     (None, "דוגמה למה שנשמר בקובץ"),
     ("פורמט", "9:16, עד 60 שניות"),
     ("כתוביות", "לבנות, 3 מילים בכל פעם, בשליש התחתון"),
     ("קצב", "חותכים כל שתיקה מעל חצי שנייה")],
    "לא יודעים מה לענות? אומרים לקלוד \"תבחר אתה\"",
    flow=vflow([
        ("שולחים לקלוד את הפרומפט", "",
         "אני רוצה שתערוך לי סרטונים קצרים לאינסטגרם. תשאל אותי שאלה אחת בכל פעם על הסגנון שלי: פורמט, כתוביות, צבעים ופונט, קצב, פתיח וסיום. הסרטונים שלי בעברית. בסוף תשמור את כל התשובות בקובץ CLAUDE.md בתיקייה הזאת, ותקרא אותו לפני כל עריכה."),
        ("עונים על השאלות", "קלוד שואל שאלה אחת בכל פעם. עונים במילים שלכם"),
        ("בודקים שהקובץ נשמר", "בתיקייה מופיע קובץ חדש בשם CLAUDE.md"),
    ]),
    extra=tip("רוצים לשנות משהו בהמשך? כותבים לקלוד, למשל \"תעדכן ב-CLAUDE.md שהכתוביות צהובות\"."),
)


build_vg_chapter(
    5, "קובץ שבו קלוד רושם כל טעות שתיקנתם. ככה הוא לא עושה את אותה טעות פעמיים.",
    [("למה צריך", "בלי הקובץ, בכל משימה חדשה קלוד שוכח מה תיקנתם"),
     ("מה נכנס לשם", "שורה לכל תיקון: מה היה לא בסדר, ואיך עושים נכון"),
     (None, "דוגמאות לשורות בקובץ"),
     ("כתוביות", "\"הכתובית כיסתה את הפנים. כתוביות תמיד מתחת לסנטר\""),
     ("חיתוך", "\"נחתכה המילה האחרונה. משאירים רבע שנייה אחרי כל משפט\"")],
    "ככל שעורכים יותר, העורך טועה פחות",
    flow=vflow([
        ("שולחים לקלוד את הפרומפט", "",
         "תפתח בתיקייה קובץ בשם mistakes.md. כל פעם שאני מתקן אותך בעריכה, תרשום שם שורה אחת: מה היה לא בסדר ואיך עושים נכון. לפני כל עריכה תקרא את הקובץ הזה. תוסיף את הכלל הזה גם ל-CLAUDE.md, כדי שלא תשכח."),
    ]),
)


build_vg_chapter(
    6, "מכאן זה חוזר בכל סרטון. שמים את הסרטון בתיקייה, וקלוד עורך. אבל עוד לא מוציא קובץ סופי.",
    [("רינדור", "יצירת קובץ הווידאו הסופי, כמו \"ייצוא\" בתוכנת עריכה"),
     ("למה לא עכשיו", "קודם בודקים ומתקנים, ורק בסוף מרנדרים")],
    "בפרק הבא בודקים את התצוגה המקדימה",
    flow=vflow([
        ("מכניסים את הסרטון לתיקייה", 'גוררים אותו ל"עורך סרטונים" וקוראים לו video1 (משאירים את הסיומת המקורית, כמו .mov)'),
        ("שולחים לקלוד את הפרומפט", "במשימה חדשה, באותה תיקייה",
         "תערוך עותק של הסרטון video1 לפי ההעדפות ב-CLAUDE.md, ותקרא קודם את mistakes.md. את המקור לא לשנות. קודם תראה לי את התמלול ותחכה שאתקן. עוד לא לרנדר."),
        ("מתקנים מילים בתמלול", "בעברית קלוד טועה במילים. עוברים על התמלול ואומרים לו מה לתקן"),
        ("מחכים לתצוגה המקדימה", "כמה דקות. תלוי באורך הסרטון ובמחשב"),
    ]),
)


build_vg_chapter(
    7, "צופים בעריכה בדפדפן, ואומרים לקלוד מה לשנות. כל תיקון נרשם בקובץ הטעויות.",
    [("איפה צופים", "קלוד פותח את התצוגה בדפדפן, או נותן קישור שמתחיל ב-localhost"),
     ("מה בודקים", "כתוביות נכונות, שלא נחתך משהו חשוב, ושהכל קריא בטלפון"),
     ("שומרים את המשימה פתוחה", "התצוגה עובדת רק כל עוד המשימה פתוחה"),
     (None, "דוגמאות לתיקונים"),
     ("כתובית", "\"בשנייה 12 כתוב 'מכירה' ואמרתי 'מחירה'\""),
     ("מיקום", "\"הכתוביות מכסות לי את הפה. תוריד אותן קצת\""),
     ("חיתוך", "\"חתכת את הצחוק בשנייה 20, תחזיר אותו\""),
     ("קצב", "\"הפתיח איטי. תתחיל ישר מהמשפט השני\""),
     ("מקום פנוי", "\"כפתורי אינסטגרם מכסים את הכתוביות. תעלה אותן\"")],
    "מתקנים כמה פעמים שצריך. עדיין לא מרנדרים",
    flow=vflow([
        ("כותבים לקלוד מה לתקן", "כל התיקונים בהודעה אחת, עם השנייה בסרטון"),
        ("שומרים את התיקונים בקובץ הטעויות", "בסוף כל סבב תיקונים",
         "תרשום ב-mistakes.md את כל מה שתיקנתי עכשיו, ותראה לי את התצוגה המקדימה המעודכנת."),
    ]),
    extra=tip("אפשר לצלם מסך מהתצוגה המקדימה ולהדביק לקלוד. ככה הוא רואה בדיוק על מה אתם מדברים."),
)


build_vg_chapter(
    8, "הכל נראה טוב? מבקשים מקלוד לרנדר, ומקבלים קובץ וידאו מוכן לאינסטגרם.",
    [("מה מקבלים", "קובץ MP4 בתיקייה, מוכן להעלאה"),
     ("כמה זמן", "כמה דקות. תלוי באורך הסרטון ובמחשב"),
     ("איך מעלים", "מעבירים לטלפון ומעלים כרגיל לאינסטגרם, טיקטוק או יוטיוב")],
    "מהסרטון הבא מתחילים ישר מפרק 6",
    flow=vflow([
        ("שולחים לקלוד את הפרומפט", "",
         "הכל טוב. תרנדר את העריכה לקובץ וידאו סופי, ותגיד לי איך קוראים לקובץ ואיפה הוא בתיקייה."),
        ("צופים בקובץ הסופי", "פותחים אותו בתיקייה וצופים פעם אחת עד הסוף"),
    ]),
    extra=tip("מצאתם טעות רק בקובץ הסופי? מבקשים תיקון, וקלוד ירשום אותה ב-mistakes.md וירנדר שוב. משהו נראה שבור, כמו כתוביות הפוכות או קול שלא תואם? מצלמים מסך ושולחים לקלוד."),
)


# =====================================================================
# מדריך Lovable (lovable-guide-N.html): הקורס ביוטיוב, כתוב כמדריך לפי נושאים.
# בכל פרק כפתור שפותח את השיעור המתאים מהקורס בחלון קופץ.
# =====================================================================
LG_CHAPTERS = [  # (שם, דקות קריאה) – השמות בדיוק כמו בשיעורי הקורס
    ("פתיח – מבוא", 2), ("היכרות עם Lovable", 4), ("מושגים", 4), ("דאטה בייס (Supabase)", 3), ("תבניות", 2),
    ("אפיון מוצר", 3), ("הפרומפט הראשון", 3), ("שליטה ב-Prompting", 3),
    ("בניית מערכת", 4), ("עיצוב", 4),
    ("בניית מסלולים - חינם vs פרו", 2), ("חיבור למערכת תשלומים", 3), ("התחברות עם Google", 2), ("חיבור טופס לידים למייל", 2),
    ("הפינישים האחרונים", 2), ("חיבור ל-Google Analytics", 2), ("ניהול משתמשים והעברת פרוייקט ללקוח", 3), ("העלאת הפרויקט לשרת חיצוני", 3), ("חיבור דומיין", 2), ("חיבור ל-Cloudflare", 2),
    ("בניית מערכת ניהול", 3), ("עיצוב מתקדם", 3), ("פתיחת חשבון סטרייפ", 3),
]
LG_GROUPS = [("מכירים את Lovable", 1, 5), ("מתכננים", 6, 8), ("בונים", 9, 10), ("מחברים", 11, 14), ("עולים לאוויר", 15, 20), ("בונוס", 21, 23)]
LG_READY = set(range(1, 24))
LG_BONUS = {9: ("lovable-guide-bonus-credits", "פרק בונוס: חיסכון בקרדיטים", "fqKcSc48ChI")}  # פרק בונוס לפני פרק 9, בלי מספר
LG_JS = (GUIDE_JS.replace("'freeai-guide-done'", "'freeai-lovable-guide-done'").replace("'guide-' + CURRENT", "'lovable-guide-' + CURRENT")
         .replace("freeai-side-y", "freeai-lside-y"))
LG_TITLE = {
    1: "מדריך Lovable בעברית: מה זה Lovable ומה אפשר לבנות איתו",
    2: "איך פותחים חשבון ב-Lovable ומה עושה כל כפתור במסך",
    3: "מילון מושגים ל-Lovable: API, דומיין ודאטה בייס",
    4: "Supabase ו-Lovable: מה זה, איך פותחים חשבון ואיך מחברים",
    5: "תבניות Lovable: איך מעתיקים אתר מוכן ומתחילים ממנו",
    6: "אפיון מערכת לפני Lovable: 3 שאלות שחוסכות קרדיטים",
    7: "הפרומפט הראשון ב-Lovable: 80% מהמערכת בבקשה אחת",
    8: "איך כותבים פרומפט ל-Lovable: 4 שיטות",
    9: "בונים מערכת ב-Lovable מאפס: דוגמה מלאה",
    10: "איך מעצבים אתר ב-Lovable: השראה, קוד מוכן ועריכה",
    11: "מסלול חינם ומסלול בתשלום ב-Lovable",
    12: "חיבור Stripe ל-Lovable: סליקה ומנוי חודשי צעד אחרי צעד",
    13: "התחברות עם Google ב-Lovable ו-Supabase",
    14: "טופס יצירת קשר ב-Lovable שנשלח למייל, עם Resend",
    15: "לפני שעולים לאוויר ב-Lovable: תמונת שיתוף ובדיקת אבטחה",
    16: "איך מחברים Google Analytics לאתר ב-Lovable",
    17: "איך מעבירים פרויקט Lovable ללקוח ומשתפים צוות",
    18: "איך מוציאים אתר מ-Lovable לשרת חיצוני (GitHub ו-4CODE)",
    19: "איך מחברים דומיין לאתר ב-Lovable (גם דומיין ישראלי)",
    20: "חיבור Cloudflare לאתר Lovable: אבטחה ומהירות בחינם",
    21: "מערכת ניהול כמו וורדפרס ב-Lovable",
    22: "אתר שזז בגלילה ב-Lovable: אנימציה בסגנון אפל",
    23: "איך פותחים חשבון Stripe מישראל עם Stripe Atlas",
}


def lg_sidebar(current):
    groups = []
    for title, a, b in LG_GROUPS:
        items = []
        for i in range(a, b + 1):
            if i in LG_BONUS:
                bs, bn, _ = LG_BONUS[i]
                on = current == bs
                items.append(f'<li><a href="{bs}.html" class="ch ch-bonus{" is-on" if on else ""}" data-ch="0"{' aria-current="page"' if on else ""}><span class="num"></span><span class="nm">{bn}</span></a></li>')
            name = LG_CHAPTERS[i - 1][0]
            if i not in LG_READY:
                items.append(f'<li><span class="ch is-soon" data-ch="{i}"><span class="num">{i}</span><span class="nm">{name}</span><small class="soon">בקרוב</small></span></li>')
                continue
            cls = "ch" + (" is-on" if i == current else "")
            cur = ' aria-current="page"' if i == current else ""
            items.append(f'<li><a href="lovable-guide-{i}.html" class="{cls}" data-ch="{i}"{cur}><span class="num">{i}</span><span class="nm">{name}</span>{_ico(ICO["check"], "dot")}</a></li>')
        groups.append(f'<div class="ds-group"><div class="ds-group-title">{title}</div><ol class="chs">{"".join(items)}</ol></div>')
    return f'''<aside class="ds-side" id="ds-side">
            <div class="lv-brand"><a href="index.html" class="lv-logo" aria-label="Free AI, לדף הבית"><img src="assets/images/logo/favicon.svg" alt="" width="32" height="32"></a>
                <div class="lv-bt"><b>מדריך Lovable</b><small id="guide-count"></small></div></div>
            <div class="lv-bprog"><i id="guide-fill"></i></div>
            <div class="ds-scroll">
                {"".join(groups)}
            </div>
            <div class="ds-profile"><span class="avatar">{_ico(ICO["user"])}</span><span class="who"><b>אורח</b><small id="guide-count-2"></small></span></div>
        </aside>'''


def lg_video(lesson, label, start=0):
    """כפתור שפותח שיעור מהקורס (lovable-N) בחלון קופץ, ישר לדקה הנכונה."""
    yt = LOVABLE_YT[lesson]
    t = f' data-t="{start}"' if start else ""
    return f'\n                <div class="more-btns"><button type="button" class="btn btn-2 more-btn vid-btn" data-src="lovable-{lesson}.html" data-yt="{yt}"{t}>{_ico(ICO["play"])}<span>{label}</span></button></div>'


def build_lg_chapter(n, lead, rows, note, flow="", extra="", top="", head_lead=True):
    """head_lead=False: לפרק יש פתיחה משלו ב-top, ולכן המשפט הראשי לא מוצג שוב."""
    if head_lead:
        _lh, rows = lead_sec(lead, rows)
        top = _lh + top
    name, mins = LG_CHAPTERS[n - 1]
    total = len(LG_CHAPTERS)
    nxt_ready = n + 1 in LG_READY
    nxt = f' data-next="{LG_BONUS[n + 1][0]}"' if n + 1 in LG_BONUS else f' data-next="lovable-guide-{n + 1}"' if nxt_ready else (' data-next="guides.html"' if n == total else "")
    body = f'''<div class="ds-app">
        {lg_sidebar(n)}
        <div class="ds-overlay" onclick="document.body.classList.remove('side-open')"></div>
        <div class="ds-main">
            <header class="ds-top has-head">
                <button type="button" class="icon-btn ds-burger" aria-label="תפריט" onclick="document.body.classList.toggle('side-open')">{_ico(ICO["menu"])}</button>
                <span class="ds-vsep"></span>
                <div class="page-head"><h1>{name}</h1></div>
                <div class="ds-actions top-menu"><button type="button" class="icon-btn" id="top-menu-btn" aria-label="תפריט האתר" aria-expanded="false" aria-controls="top-menu">{_ico(ICO["lines"])}</button>
                    <div class="menu-pop" id="top-menu" hidden>{site_menu()}</div></div>
            </header>
            <main class="ds-content">
                <article class="lesson">
                    {top}{vrows(rows)}{flow}{extra}
                    <div class="lesson-end"><span>{note}</span><div class="end-btns">{f'<a href="{LG_BONUS[n][0] if n in LG_BONUS else f"lovable-guide-{n - 1}"}.html" class="btn btn-2">→ הפרק הקודם</a>' if n > 1 else ''}<button type="button" class="btn btn-primary" id="guide-done"{nxt}>{"סיימתי, לפרק הבא ←" if nxt_ready else ("סיימתי, לכל המדריכים ←" if n == total else "סיימתי ✓")}</button></div></div>
                </article>
                {FOOTER}
            </main>
        </div>
    </div>'''
    html = clean(GUIDE_PAGE.format(
        title=f"{LG_TITLE.get(n, name + ' – מדריך Lovable בעברית')} | Free AI",
        desc=f"פרק {n} במדריך Lovable בעברית, למי שלא מתכנת: {lead}".replace('"', "&quot;"),
        theme=THEME_HEAD, v=CSS_VERSION, body=body,
        script=LG_JS % {"total": total, "current": n} + PCOPY_JS + MORE_JS))
    (SITE / f"lovable-guide-{n}.html").write_text(html)
    print(f"lovable-guide-{n}.html done")


def build_lg_bonus(before, lead, flow=""):
    slug, name, yt = LG_BONUS[before]
    total = len(LG_CHAPTERS)
    video = (f'\n                <div class="more-btns"><button type="button" class="btn btn-2 more-btn vid-btn" data-src="lovable-bonus-credits.html" '
             f'data-yt="{yt}">{_ico(ICO["play"])}<span>צפו בשיעור מהקורס</span></button></div>')
    body = f'''<div class="ds-app">
        {lg_sidebar(slug)}
        <div class="ds-overlay" onclick="document.body.classList.remove('side-open')"></div>
        <div class="ds-main">
            <header class="ds-top has-head">
                <button type="button" class="icon-btn ds-burger" aria-label="תפריט" onclick="document.body.classList.toggle('side-open')">{_ico(ICO["menu"])}</button>
                <span class="ds-vsep"></span>
                <div class="page-head"><h1>{name}</h1></div>
                <div class="ds-actions top-menu"><button type="button" class="icon-btn" id="top-menu-btn" aria-label="תפריט האתר" aria-expanded="false" aria-controls="top-menu">{_ico(ICO["lines"])}</button>
                    <div class="menu-pop" id="top-menu" hidden>{site_menu()}</div></div>
            </header>
            <main class="ds-content">
                <article class="lesson">
                    {lead_sec(lead, [])[0]}{flow}{video}
                    <div class="lesson-end"><span>בפרק הבא בונים מערכת שלמה</span><div class="end-btns"><a href="lovable-guide-{before - 1}.html" class="btn btn-2">→ הפרק הקודם</a><a href="lovable-guide-{before}.html" class="btn btn-primary">לפרק הבא ←</a></div></div>
                </article>
                {FOOTER}
            </main>
        </div>
    </div>'''
    html = clean(GUIDE_PAGE.format(
        title="איך חוסכים קרדיטים ב-Lovable עם Push It – פרק בונוס | Free AI",
        desc=f"פרק בונוס במדריך Lovable בעברית: {lead}".replace('"', "&quot;"),
        theme=THEME_HEAD, v=CSS_VERSION, body=body,
        script=LG_JS % {"total": total, "current": 0} + PCOPY_JS + MORE_JS))
    (SITE / f"{slug}.html").write_text(html)
    print(f"{slug}.html done")


LOVABLE_YT = {}
for _m in json.loads((SITE.parent / "tools/site_build/lovable_course.json").read_text()):
    for _l in _m["lessons"]:
        if not _l.get("bonus"):  # פרק בונוס לא נכנס למספור
            LOVABLE_YT[len(LOVABLE_YT) + 1] = _l["youtube"]


build_lg_chapter(
    1, "Lovable הוא כלי שבונה אתרים ואפליקציות לפי מה שכותבים לו בצ'אט. לא צריך לדעת לתכנת.",
    [("מה זה Lovable", "אתר שבו כותבים בצ'אט, בעברית רגילה, איזה אתר או מערכת רוצים. Lovable כותב את הקוד בעצמו, ומציג את התוצאה על המסך תוך כמה דקות"),
     ("למי זה מתאים", "למי שיש לו רעיון לאתר, לאפליקציה או לכלי לעסק, ואין לו מתכנת או ידע בתכנות"),
     ("איך זה עובד", "כותבים בקשה, Lovable בונה, ואתם בודקים מה יצא. אם משהו לא מתאים, כותבים לו מה לשנות, והוא מתקן"),
     (None, "דוגמאות: מה אפשר לבנות"),
     ("אתרים", "אתר לעסק, דף נחיתה למבצע, בלוג או קטלוג מוצרים"),
     ("מכירה", "חנות דיגיטלית, או קורס דיגיטלי כמו הקורס באתר הזה"),
     ("כלים", "מחשבון מחירים, טופס הרשמה, או תהליך שרץ לבד בלי שתצטרכו לגעת בו"),
     ("מערכות", "מערכת שאנשים נרשמים אליה ומקבלים בה אזור אישי, ולוח בקרה (דשבורד) שמציג את הנתונים של העסק"),
     (None, "אז מה לומדים במדריך"),
     ("לבקש זה קל", "כל אחד יכול לכתוב ל-Lovable מה הוא רוצה, ולקבל משהו"),
     ("לבנות נכון זה מה שלומדים כאן", "איך מתכננים לפני שבונים, איך מנסחים בקשות, איך מעצבים, איך מחברים תשלומים וכתובת לאתר, ואיך מעלים אותו לאינטרנט")],
    "בפרק הבא פותחים חשבון ב-Lovable",
    flow='\n                <section class="sec"><div class="card-head"><h3>איך כדאי לעבור על המדריך</h3></div>' + vc_list([
        ("פעם ראשונה: רק קוראים", "קוראים את כל המדריך בלי לפתוח את Lovable. אם משהו לא ברור, ממשיכים הלאה, כי הרבה דברים מתבהרים בפרקים הבאים"),
        ("פעם שנייה: עושים יחד", "פותחים את המדריך במסך אחד ואת Lovable במסך שני, ועושים כל שלב בעצמכם"),
    ]) + '</section>',
    extra=lg_video(1, "צפו בשיעור מהקורס"),
)


LG = "lovable/"  # צילומי המסך של המדריך (lovable_shots.py)


def lg_sec(title, html):
    return f'\n                <section class="sec"><div class="card-head"><h3>{title}</h3></div>{html}</section>'


build_lg_chapter(
    2, "פותחים חשבון, מבינים כמה זה עולה, ומכירים את המסך שבו בונים. בסוף הפרק תדעו מה עושה כל כפתור.",
    [],
    "בפרק הבא מכירים את המילים שחוזרות כל הזמן ב-Lovable",
    top=lg_sec("קרדיטים: איך משלמים ל-Lovable", vc_list([
        ("מה זה קרדיט", "היחידה שבה משלמים ל-Lovable. כל בקשה שכותבים לו מורידה כמה קרדיטים מהחשבון"),
        ("כמה עולה בקשה", "תלוי כמה עבודה היא דורשת. שינוי קטן, כמו צבע של כפתור, עולה בערך חצי קרדיט. בקשה גדולה, כמו לבנות מערכת שלמה, יכולה לעלות 20 קרדיטים"),
        ("פרויקט", "כל אתר או מערכת שבונים ב-Lovable נקרא פרויקט. לכל פרויקט יש מסך משלו, עם השיחה והאתר שלו")]))
    + lg_sec("חבילות ומחירים", split("assets/images/guide/" + LG + "ch2-plans.jpg", "מסך החבילות של Lovable", [
        ("חינם", "מקבלים 5 קרדיטים בכל יום, אבל לא יותר מ-30 בחודש. כלומר אחרי 6 ימים של שימוש הם נגמרים, עד החודש הבא"),
        ("Pro", "חבילה בתשלום חודשי: 100 קרדיטים ב-25 דולר, 200 ב-50 דולר, 400 ב-100 דולר, וכן הלאה"),
        ("Business", "מ-50 דולר לחודש. מתאימה לחברה שכמה עובדים בונים בה יחד: יש חשבון משותף, והרשאות שונות לכל עובד"),
        ("שימו לב", "כשבונים מערכת, הקרדיטים נגמרים די מהר"),
        ("מה אנחנו ממליצים", "לקנות קרדיטים דרך ⟦go:push-it.co.il|Push It⟧. שם אותו סכום כסף קונה הרבה יותר קרדיטים")]))
    + flow([
        ("נכנסים לאתר של Lovable", "לוחצים על הכפתור כדי להיכנס לאתר של Lovable: ⟦go:lovable.dev/invite/H6K5Q63|lovable.dev⟧. באתר לוחצים Get started, ואז Continue with Google, ונרשמים עם חשבון הגוגל שלכם.", LG + "ch2-signup.jpg"),
    ]) + lg_sec("מסך הבית", split("assets/images/guide/" + LG + "ch2-home.jpg", "מסך הבית של Lovable עם מספרים", [
        ("תיבת הכתיבה", "כאן כותבים ל-Lovable מה רוצים לבנות, בעברית רגילה, ושולחים"),
        ("תכנון (Plan)", "כשהכפתור הזה דלוק (כחול), Lovable לא מתחיל לבנות מיד. הוא קודם כותב תוכנית של מה שהוא מתכוון לעשות, ובונה רק אחרי שאישרתם אותה"),
        ("תבניות (Templates)", "אתרים מוכנים שאנשים אחרים בנו. אפשר להעתיק אחד לחשבון שלכם ולשנות אותו. פרק 5 מסביר איך"),
        ("שיתוף (Share Lovable)", "קישור הזמנה אישי שלכם. כשחבר נרשם ל-Lovable דרכו, גם הוא וגם אתם מקבלים קרדיטים במתנה")])),
    flow=lg_sec("מסך הפרויקט", split("assets/images/guide/" + LG + "ch2-map.jpg", "מסך הפרויקט ב-Lovable עם מספרים", [
        ("השיחה", "כל ההודעות שכתבתם ל-Lovable, ומה הוא עשה בתגובה לכל אחת"),
        ("תיבת הכתיבה", "כאן מבקשים שינויים באתר, למשל: \"תעשה את הכפתור ירוק\""),
        ("התצוגה", "האתר כמו שהוא נראה כרגע. כל שינוי ש-Lovable עושה מופיע כאן מיד"),
        ("האייקונים למעלה", "מחליפים בין תצוגת האתר, הקבצים, הקוד ועוד כלים. מוסבר בהמשך הפרק"),
        ("סרגל הבדיקה", "כאן בוחרים אם לראות את האתר כמו במחשב או כמו בטלפון, עוברים בין העמודים של האתר, ומרעננים את התצוגה"),
        ("שיתוף, שדרוג ופרסום", "Share (שיתוף) מזמין אנשים לפרויקט, Upgrade (שדרוג) עובר לחבילה בתשלום, ו-Publish (פרסום) מעלה את האתר לאינטרנט"),
        ("היסטוריה", "רשימה של כל הגרסאות שהאתר עבר. אפשר לחזור לכל אחת מהן")]))
    + lg_sec("הכפתורים ליד תיבת הכתיבה", split("assets/images/guide/" + LG + "ch2-plus.jpg", "התפריט של הפלוס ליד תיבת הכתיבה", [
        ("ידע קבוע (Knowledge)", "כאן כותבים כללים שחלים על כל הפרויקט, למשל הצבעים, הפונט ואילו עמודים חייבים להיות באתר. Lovable קורא אותם לפני כל בקשה"),
        ("צירוף תמונה (Attach)", "מעלים תמונה, למשל צילום מסך של אתר שאהבתם, כדי ש-Lovable יעצב בסגנון שלה. אפשר גם לגרור את התמונה ישר לתיבת הכתיבה"),
        ("תכנון (Plan)", "שואלים את Lovable שאלות ומתייעצים איתו, בלי שהוא ישנה משהו באתר"),
        ("מיקרופון", "מדברים במקום להקליד, ו-Lovable הופך את מה שאמרתם לטקסט")]))
    + lg_sec("חוזרים לגרסה קודמת", split("assets/images/guide/" + LG + "ch2-history.jpg", "רשימת הגרסאות ב-Lovable", [
        ("היסטוריה", "לוחצים על השעון למעלה, ונפתחת רשימה של כל הגרסאות של האתר, עם תאריך ושעה"),
        ("גרסה שמורה", "אפשר לסמן גרסה שעבדה טוב. גרסה מסומנת מופיעה תמיד ראשונה ברשימה, כך שקל למצוא אותה"),
        ("שחזור", "לוחצים על החץ המעוגל ליד גרסה, והאתר חוזר בדיוק למצב שהיה בה")]))
    + tip("כל כמה שינויים, מסמנים את הגרסה האחרונה שעבדה. אם משהו נשבר אחר כך, חוזרים אליה בלחיצה אחת.")
    + lg_sec("האייקונים למעלה", split("assets/images/guide/" + LG + "ch2-icons.png", "האייקונים למעלה ותפריט More ב-Lovable", [
        ("תצוגה (הגלובוס)", "האתר כמו שהגולשים יראו אותו"),
        ("קבצים (הדף)", "רשימת כל הקבצים שמהם האתר בנוי. לא צריך לגעת בהם"),
        ("קוד (&lt;/&gt;)", "הקוד של האתר. בדרך כלל לא נוגעים בו"),
        (None, "מה נפתח ב-More"),
        ("Analytics", "כמה אנשים נכנסו לאתר ומאיפה הם הגיעו. מתחיל לעבוד רק אחרי שמפרסמים את האתר"),
        ("Supabase", "מחבר את Supabase, השירות ששומר את כל המידע של האתר. פרק 4 מסביר אותו"),
        ("Database", "הטבלאות שבהן נשמר המידע של האתר, כמו פניות שהגיעו ומשתמשים שנרשמו"),
        ("Users", "רשימת האנשים שנרשמו לאתר שלכם, ובאילו דרכים אפשר להתחבר אליו"),
        ("Storage", "התמונות והקבצים שהאתר שומר, למשל תמונות שגולשים העלו"),
        ("AI", "אם באתר יש יכולות AI, כמו צ'אט שעונה לגולשים, כאן רואים כמה הן עולות"),
        ("Payments", "חיבור לגביית תשלומים באתר. פרק 12 מסביר"),
        ("Domains", "הכתובת של האתר באינטרנט. כאן מחברים כתובת משלכם. פרק 19 מסביר"),
        ("Connectors", "שירותים חיצוניים שחיברתם לפרויקט, למשל שירות לשליחת מיילים"),
        ("Security", "Lovable בודק אם יש באתר בעיות אבטחה, ועוזר לתקן אותן. פרק 15 מסביר"),
        ("Usage", "כמה קרדיטים הפרויקט הזה כבר עלה"),
        ("Settings", "ההגדרות של הפרויקט: השם שלו, מי משותף בו ואיך הוא מתפרסם")]))
    + tip("רוב הגולשים, בערך 80%, ייכנסו לאתר מהטלפון. לכן בסרגל הבדיקה עוברים לתצוגת טלפון, ובודקים קודם איך האתר נראה שם.")
    + lg_sec("מעלים את האתר לאוויר", split("assets/images/guide/" + LG + "ch2-publish.jpg", "חלון הפרסום ב-Lovable", [
        ("פרסום (Publish)", "מעלה את האתר לאינטרנט, כך שכל אחד יכול להיכנס אליו מכל מכשיר"),
        ("הכתובת של האתר", "Lovable נותן כתובת בחינם שנגמרת ב-lovable.app. אפשר לשנות את החלק הראשון שלה לשם שתבחרו"),
        ("כתובת משלכם (Add custom domain)", "כתובת שקניתם, כמו bob.co.il. אפשרי רק בחבילה בתשלום")])),
    extra=lg_video(2, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    3, "המילים שתשמעו כל הזמן כשבונים ב-Lovable, מוסברות בשפה פשוטה. לא צריך לזכור הכל, אפשר לחזור לכאן.",
    [],
    "בפרק הבא מכירים את Supabase, המקום שבו נשמר כל המידע",
    top=lg_sec("הבקשה ל-Lovable", vc_list([
        ("פרומפט (Prompt)", "ההודעה שכותבים ל-Lovable בצ'אט, עם מה שרוצים שיעשה. ככל שהיא ברורה ומפורטת יותר, התוצאה טובה יותר. פרקים 6 ו-7 מסבירים איך כותבים אותה"),
        ("קרדיט", "כל פרומפט עולה קרדיטים, כמו שראינו בפרק הקודם"),
    ]))
    + lg_sec("איך אתר בנוי", vc_list([
        ("פרונטאנד (Frontend)", "החלק של האתר שהגולש רואה ולוחץ עליו: הכפתורים, התמונות והטקסטים"),
        ("בקאנד (Backend)", "החלק של האתר שעובד ברקע, והגולש לא רואה אותו. הוא בודק שהסיסמה נכונה, שומר את הפרטים שהגולש מילא, ומחייב תשלומים"),
        ("שרת", "מחשב שדלוק כל הזמן ומחובר לאינטרנט, ושם נמצא האתר. כשמישהו נכנס לאתר, השרת שולח לו אותו"),
        ("דאטה בייס (Database)", "המקום שבו האתר שומר מידע, בטבלאות. למשל טבלת לקוחות, עם שורה לכל לקוח: שם, טלפון, מייל ומתי נרשם. אצלנו הדאטה בייס נמצא ב-Supabase"),
    ]))
    + lg_sec("איך האתר מדבר עם מערכות אחרות", vc_list([
        ("אינטגרציה", "חיבור בין האתר שלכם למערכת של חברה אחרת. למשל התחברות עם גוגל, תשלום בכרטיס אשראי, או שליחת הודעת וואטסאפ מהאתר"),
        ("API", "הדרך שבה האתר שלכם שולח שאלה למערכת אחרת ומקבל ממנה תשובה. למשל, האתר שואל את חברת האשראי אם התשלום עבר, והיא עונה כן או לא"),
        ("מפתח API", "קוד סודי שהמערכת האחרת נותנת לכם. האתר שולח אותו עם כל שאלה, וכך המערכת יודעת שזה אתם. לא מראים אותו לאף אחד"),
        ("Webhook", "ההפך מ-API: האתר לא שואל, אלא המערכת האחרת שולחת לו הודעה לבד, ברגע שמשהו קרה. למשל, חברת האשראי מודיעה לאתר שהתשלום עבר"),
    ]))
    + lg_sec("כתובת ואבטחה", vc_list([
        ("דומיין (Domain)", "הכתובת של האתר, מה שמקלידים בדפדפן כדי להגיע אליו. למשל bob.co.il"),
        ("DNS", "ההגדרות שקובעות לאיזה שרת הכתובת שלכם מובילה. משנים אותן פעם אחת, כשמחברים את הכתובת לאתר. פרק 19 מסביר איך"),
        ("SSL", "הגנה שמצפינה את מה שעובר בין הגולש לאתר, כמו סיסמה או כרטיס אשראי, כך שאף אחד בדרך לא יכול לקרוא אותו. רואים אותה כמנעול קטן ליד הכתובת בדפדפן. Lovable נותן אותה בחינם"),
        ("אימות (Authentication)", "הבדיקה שהאתר עושה כשמישהו מתחבר: האם המייל והסיסמה באמת שייכים לו"),
        ("התחברות עם חשבון קיים (OAuth)", "הכפתור \"התחברות עם Google\". הגולש לא ממציא סיסמה חדשה, אלא גוגל מאשר לאתר מי הוא. פרק 13 מסביר איך מוסיפים אותו"),
    ]))
    + lg_sec("מראה ונוחות", vc_list([
        ("UI", "איך האתר נראה: הצבעים, הכפתורים, הפונטים והסידור של הדברים במסך"),
        ("UX", "כמה קל ונוח להשתמש באתר: האם הגולש מוצא מהר את מה שהוא מחפש, ומבין על מה ללחוץ"),
        ("רספונסיבי (Responsive)", "אתר שמסתדר לבד לכל גודל מסך: מחשב, טאבלט וטלפון. זה חשוב, כי רוב הגולשים מגיעים מהטלפון"),
        ("RTL", "קיצור של Right To Left: כתיבה מימין לשמאל, כמו בעברית. אם לא אומרים ל-Lovable, הוא בונה את האתר משמאל לימין, כמו באנגלית"),
    ]))
    + tip("בכל פרויקט חדש כותבים כבר בבקשה הראשונה: \"האתר בעברית, מימין לשמאל (RTL)\". אחרת הכל יוצא הפוך.")
    + lg_sec("כשמשהו לא עובד", vc_list([
        ("קאש (Cache)", "הדפדפן שומר עותק של האתר במחשב, כדי לפתוח אותו מהר יותר בפעם הבאה. לכן לפעמים משנים משהו באתר ולא רואים את השינוי. הפתרון: לרענן את העמוד, או לפתוח אותו בחלון גלישה בסתר"),
    ]) + split("assets/images/guide/" + LG + "ch3-console.jpg", "חלון הקונסול בדפדפן עם שגיאה", [
        ("קונסול (Console)", "חלון בדפדפן שבו כתוב מה נשבר באתר. פותחים אותו בלחיצה על F12 במקלדת, ואז על הלשונית Console"),
        ("השגיאה", "השורה האדומה. מצלמים אותה, שולחים ל-Lovable וכותבים: \"זאת השגיאה, תתקן\"")]))
    + lg_sec("מילים מעולם העסקים", vc_list([
        ("מנוי (Subscription)", "תשלום קבוע כל חודש או כל שנה. משתמשים בשירות כל עוד המנוי פעיל, כמו בנטפליקס"),
        ("SaaS", "תוכנה שעובדת דרך האינטרנט ומשלמים עליה מנוי, במקום לקנות אותה פעם אחת. למשל Canva, או Lovable עצמו"),
        ("CRM", "מערכת שבה העסק מנהל את הלקוחות שלו: מי פנה, מי קנה, ולמי צריך לחזור. אפשר לבנות כזאת ב-Lovable"),
        ("MVP", "הגרסה הראשונה של המוצר, רק עם הדברים הכי חשובים ובלי ליטושים. יוצאים איתה מהר, כדי לבדוק אם אנשים באמת ישתמשו בה וישלמו"),
    ])),
    extra=lg_video(3, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    5, "אתרים מוכנים שאנשים אחרים בנו ב-Lovable. מעתיקים אחד לחשבון שלכם, ומשנים אותו כמו שרוצים.",
    [("רעיונות לפי סוג (Solutions)", "רשימה של סוגי מערכות ש-Lovable יודע לבנות, כמו חנות, בלוג או מערכת להפקת חשבוניות. בוחרים סוג, כותבים מה העסק שלכם, ו-Lovable כבר יודע אילו חלקים לבנות"),
     ("תבניות עיצוב (Templates)", "אתר שלם ומעוצב שמישהו אחר בנה. מעתיקים אותו לחשבון שלכם, ומחליפים בו את הטקסטים והתמונות"),
     ("מה אנחנו בוחרים", "בדרך כלל לא מתחילים מתבנית. בקשה אחת או שתיים טובות ל-Lovable נותנות אתר ברמה דומה ואפילו טובה יותר, ומותאם בדיוק לכם")],
    "בפרק הבא מתכננים את האתר לפני שבונים",
    flow=flow([
        ("רואים את כל הרעיונות", "לוחצים על הכפתור: ⟦go:lovable.dev/solutions⟧. כל כרטיס בעמוד הוא סוג אחר של מערכת.", LG + "ch4-solutions.jpg"),
        ("רואים את כל התבניות", "לוחצים על הכפתור: ⟦go:lovable.dev/templates⟧. במסך הבית של Lovable מופיעות רק חלק מהתבניות, וכאן כולן.", LG + "ch4-gallery.jpg"),
        ("בוחרים תבנית", "לוחצים על תבנית. Preview (תצוגה) פותח אותה כדי לראות איך היא נראית, ו-Use Template (השתמשו בתבנית) מעתיק אותה לחשבון שלכם.", LG + "ch4-template.jpg"),
        ("מעתיקים לחשבון", "בחלון שנפתח משאירים כבוי את Include project history (ההיסטוריה של הבנייה, שלא צריך), ולוחצים Remix (העתקה).", LG + "ch4-remix.jpg"),
    ]),
    extra=tip("אחרי ההעתקה האתר שייך לכם לגמרי. כותבים ל-Lovable מה להחליף, למשל את השם, הטקסטים והתמונות, כמו בכל פרויקט אחר.")
    + lg_video(5, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    6, "לפני שכותבים ל-Lovable, עונים על שלוש שאלות: מה המערכת עושה, איזה מידע היא שומרת, ומה כל משתמש יכול לעשות.",
    [],
    "בפרק הבא ChatGPT הופך את שלוש התשובות לבקשה הראשונה ל-Lovable",
    head_lead=False,
    top='<div class="lg-intro-wrap"><p class="lg-intro">לפני שכותבים ל-Lovable, עונים על שלוש שאלות: מה המערכת עושה, איזה מידע היא שומרת, ומה כל משתמש יכול לעשות.</p>'
    + '<p class="lg-aside"><b>שימו לב:</b> בקריאה ראשונה זה נשמע מסובך. בפעם השנייה והשלישית זה מתבהר, וזה החלק הכי חשוב בכל התהליך.</p></div>'
    + lg_sec("שאלה 1: מה המערכת עושה", vc_list([
        ("איך עונים", "משפט אחד שאומר מה המערכת עושה, ומה האנשים עושים בה: מה הם בוחרים, ממלאים או מזמינים"),
        ("דוגמה", "\"מערכת לפנסיון כלבים, שבה לקוח רושם את הכלב שלו ומבקש תאריכים, ובעל הפנסיון מאשר\""),
    ]))
    + lg_sec("שאלה 2: איזה מידע המערכת שומרת", vc_list([
        ("איך עונים", "רושמים את הדברים שהמערכת צריכה לזכור, ובסוגריים מה צריך לדעת על כל אחד. Lovable הופך כל אחד מהם לטבלה"),
        ("דוגמה", "\"כלבים (שם, גזע, תאריך לידה), בעלים (שם, טלפון), הזמנות (איזה כלב, מתאריך, עד תאריך)\". כך תיראה טבלת הכלבים:" + gtable(["שם", "גזע", "תאריך לידה"], [["רקס", "פודל", "12.03.2021"], ["לוקאס", "לברדור", "05.08.2019"]])),
    ]))
    + lg_sec("שאלה 3: מה כל משתמש יכול לעשות", vc_list([
        ("איך עונים", "רושמים כל סוג משתמש, ומה הוא יכול לראות ולעשות. גם מה אסור לו, כי Lovable לא יודע את זה לבד"),
        ("דוגמה", "\"לקוח רואה רק את הכלבים וההזמנות שלו. בעל הפנסיון רואה את כל ההזמנות ומאשר אותן\""),
    ]))
    + lg_sec("מראים ל-Lovable גם איך זה נראה", split("assets/images/guide/" + LG + "ch5-stitch.jpg", "Google Stitch מעצב מסכים של אפליקציה", [
        ("צילום מסך", "מצלמים אתר שאוהבים, מצרפים ל-Lovable וכותבים: \"תעצב בסגנון הזה\""),
        ("או Google Stitch", "כלי חינמי של גוגל: מדביקים בו את שלוש התשובות, ומקבלים מסכים מעוצבים בלי לבזבז קרדיטים. ⟦go:stitch.withgoogle.com⟧"),
        ("מצרפים ל-Lovable", "מורידים את התמונה (Export), ומצרפים אותה לבקשה הראשונה")])),
    extra=lg_video(6, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    7, "לוקחים את שלוש התשובות מפרק 6, ChatGPT הופך אותן לבקשה אחת מפורטת, ו-Lovable בונה ממנה את רוב המערכת.",
    [],
    "בפרק הבא לומדים לדבר עם Lovable אחרי הבקשה הראשונה",
    head_lead=False,
    top='<div class="lg-intro-wrap"><p class="lg-intro">לוקחים את שלוש התשובות מפרק 6, ChatGPT הופך אותן לבקשה אחת מפורטת, ו-Lovable בונה ממנה את רוב המערכת.</p>'
    + '<p class="lg-aside"><b>שימו לב:</b> לא צריך להבין את מה ש-ChatGPT כותב. רק מעתיקים ומדביקים.</p></div>'
    + lg_sec("שלב 1: ChatGPT כותב את הבקשה", vc_list([
        ("מדביקים ב-ChatGPT", "במקום הסוגריים הראשונים שמים את שלוש התשובות מפרק 6, ובשניים את שם האתר", 'Build me a professional, detailed, and structured prompt for Lovable.dev based on the following Product Requirement Document (PRD) info:\nThe Project: [כאן מדביקים את שלוש השורות מפרק 6]\nProject Name: [שם האתר]\nYour task: Generate a master-prompt for Lovable that covers:\n-Product Vision: A clear explanation of what this app solves.\n-Database Schema: Detailed tables and relationships (Supabase structures).\n-User Journeys: Step-by-step flow for each user type.\n-Key Features: Specific functionality for the MVP.\n-UI/UX Guidance: Clean, modern design instructions'),
        ("מה מקבלים", "בקשה ארוכה באנגלית, עם כל מה ש-Lovable צריך לדעת. מעתיקים אותה כמו שהיא"),
    ]))
    + lg_sec("שלב 2: שולחים ל-Lovable", vc_list([
        ("מדביקים", "פותחים פרויקט חדש ב-Lovable ומדביקים את הבקשה"),
        ("מוסיפים בסוף", "\"האתר בעברית, מימין לשמאל (RTL)\""),
        ("מצרפים תמונה", "גוררים לתיבת הכתיבה את התמונה מ-Stitch או את צילום המסך מפרק 6, ושולחים"),
    ]))
    + lg_sec("שלב 3: מחברים Supabase", split("assets/images/guide/" + LG + "ch6-cloud.jpg", "Lovable מבקש לחבר ענן או Supabase", [
        ("Lovable שואל איפה לשמור את המידע", "לא בוחרים בכפתור הכחול Lovable Cloud, כי קשה להוציא משם את המידע אחר כך"),
        ("לוחצים Connect it here", "יוצרים פרויקט חדש ב-Supabase ומאשרים. פרק 4 מסביר את זה בפירוט"),
        ("שולחים שוב את הבקשה", "אחרי החיבור מדביקים את הבקשה שוב עם התמונה. על כל טבלה לוחצים Always allow (תמיד לאשר)")])),
    extra=lg_video(7, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    8, "איך כותבים ל-Lovable בקשה שהוא מבין נכון כבר מהפעם הראשונה, וחוסכים תיקונים וקרדיטים.",
    [],
    "בפרק הבא בונים מערכת שלמה מההתחלה ועד הסוף",
    head_lead=False,
    top='<div class="lg-intro-block"><p class="lg-intro">איך כותבים ל-Lovable בקשה שהוא מבין נכון כבר מהפעם הראשונה.</p>'
    + '<p class="lg-intro-sub">כל הודעה שכותבים ל-Lovable נקראת פרומפט. Lovable לא קורא מחשבות: הוא עושה בדיוק את מה שכתבתם, גם אם התכוונתם למשהו אחר. בקשה לא ברורה נגמרת בתיקונים, וכל תיקון עולה קרדיטים. בעמוד הזה: ארבע דרכים לכתוב בקשה, דוגמה לכל אחת, טיפים שמונעים מ-Lovable לשבור את מה שכבר עובד, ואיך שולחים כמה שינויים בהודעה אחת.</p></div>'
    + lg_sec("ארבע דרכים לכתוב בקשה", vc_list([
        ("טופס מסודר", "כותבים את הבקשה בארבעה חלקים קבועים: רקע (מה בונים), משימה (מה לעשות עכשיו), איך (סגנון ודרישות), ומגבלות (מה אסור). כך Lovable לא צריך לנחש כלום"),
        ("שיחה חופשית", "כותבים כמו שמדברים, בלי מבנה קבוע. מתאים לבקשות קטנות ופשוטות"),
        ("AI משפר את הבקשה", "מסבירים ל-ChatGPT מה רוצים, ומבקשים: \"תכתוב לי מזה פרומפט ל-Lovable\". ChatGPT כותב בקשות מפורטות יותר ממה שרובנו כותבים"),
        ("לומדים מטעות", "אחרי שמשהו נשבר ו-Lovable תיקן אותו, מבקשים ממנו לכתוב מה השתבש ואיך הוא תיקן. שומרים את זה, כדי לבקש נכון בפעם הבאה"),
    ]))
    + lg_sec("דוגמאות", vc_list([
        ("טופס מסודר", "\"רקע: אני בונה אתר הזמנות למסעדה.<br>משימה: תבנה טופס הזמנה עם שם, טלפון ושעת הגעה.<br>איך: עיצוב מודרני ומותאם לטלפון.<br>מגבלות: בלי ספריות חיצוניות.\""),
        ("שיחה חופשית", "\"תבנה לי טופס הזמנה למסעדה עם שם, טלפון ושעת הגעה. שיהיה מודרני ומותאם לטלפון, בלי ספריות חיצוניות.\""),
        ("AI משפר את הבקשה", "שולחים ל-ChatGPT: \"אני רוצה לבנות פורטל קורסים לבית ספר תיכון: תלמידים נכנסים ולומדים, למורים יש גישה לציונים, והמנהל רואה הכל. תכתוב לי פרומפט מפורט ל-Lovable.\""),
        ("לומדים מטעות", "שולחים ל-Lovable אחרי תיקון: \"תסכם לי במילים פשוטות מה לא עבד, למה, ואיך תיקנת את זה. אני רוצה לשמור את זה לפעם הבאה.\""),
    ]))
    + lg_sec("טיפים ששווים זהב", vc_list([
        ("אומרים גם מה לא לשנות", "Lovable נוטה לשנות יותר ממה שביקשתם. לכן כותבים בבקשה גם במה לא לגעת, למשל: \"תשנה רק את הכותרת, בלי לגעת בשאר העמוד\""),
        ("מבקשים שינוי מינימלי", "מוסיפים לבקשה: \"תבדוק אם השינוי משפיע על דברים אחרים, ותעשה רק את המינימום\""),
        ("בבקשת עיצוב: לא נוגעים בפעולות", "בסוף כל בקשה שקשורה לעיצוב מוסיפים: \"בלי לשנות לוגיקה, דאטה בייס או פונקציונליות. שינויים ויזואליים בלבד\". כך הכפתורים והטפסים ממשיכים לעבוד"),
    ]))
    + lg_sec("כמה בקשות בהודעה אחת", vc_list([
        ("לא שינוי אחד בכל הודעה", "כל הודעה עולה קרדיטים. וכששולחים שינויים קטנים כל אחד לחוד, התוצאה יוצאת פחות אחידה"),
        ("5 עד 10 שינויים קשורים בהודעה אחת", "כש-Lovable רואה את כל השינויים יחד, הוא עושה אותם בבת אחת ובצורה אחידה, עם פחות טעויות"),
        ("דוגמה", "\"בצע את השינויים הבאים:<br>1. שפר את הריווחים ויישר את התפריט העליון.<br>2. תתאים את אזור הפתיחה בעמוד הבית לטלפון.<br>3. שפר את הניגודיות של הכפתורים בכל האתר.<br>4. הוסף אפקט ריחוף (hover) לכפתורים.<br>5. הגדל את הכותרות בטלפון.<br>אין לשנות לוגיקה או פונקציונליות. שינויים ויזואליים בלבד.\""),
    ])),
    extra=lg_video(8, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    9, "כל מה שלמדנו עד עכשיו, בפעולה: בונים מההתחלה מערכת אמיתית לדיג'יי של חתונות, בפחות משעה.",
    [("הרעיון", "הדיג'יי פותח במערכת אירוע לכל חתונה, ושולח לזוג קישור. בקישור הזוג ממלא אילו שירים לנגן בחופה, בשבירת הכוס ובסלואו, ואילו שירים אסור לנגן"),
     ("שלושה סוגי משתמשים", "אתם, מנהלי המערכת, רואים הכל. כל דיג'יי רואה רק את האירועים שלו. וכל זוג ממלא רק את הטופס של החתונה שלו"),
     ("איך המערכת מרוויחה", "כל דיג'יי מקבל 5 אירועים בחינם. מהאירוע השישי הוא צריך לשלם מנוי")],
    "בפרק הבא מעצבים את המערכת שבנינו",
    head_lead=False,
    top='<div class="lg-intro-block"><p class="lg-intro">בונים מההתחלה ועד הסוף מערכת אמיתית לדיג&#39;יי של חתונות, בפחות משעה.</p><p class="lg-intro-sub">בפרק הזה כל מה שלמדנו בפרקים 5 עד 7 מתחבר. עוברים לפי הסדר: מכינים את הבקשה עם ChatGPT, מחברים Supabase, בודקים את המערכת כמו משתמש אמיתי, מתקנים מה שלא עובד ומוסיפים עוד דברים. לא צריך להבין כל שלב לעומק, מספיק לעשות אותו כמו שכתוב.</p></div>',
    flow=lg_sec("מכינים את הבקשה", vc_list([
        ("מוצאים רעיון", "אם אין לכם רעיון, שואלים את ChatGPT: \"תציע לי מערכת לא מסובכת שאין עדיין בשוק\""),
        ("עונים על שלוש השאלות", "מדביקים ל-ChatGPT את התבנית מפרק 6 ומבקשים: \"תמלא את הסוגריים לפי הרעיון שלנו\""),
        ("כותבים את הבקשה הראשונה", "שולחים ל-ChatGPT את הפרומפט מפרק 7 עם התשובות. ChatGPT גם הציע שם למערכת: ביטליסט"),
    ]) + split("assets/images/guide/" + LG + "ch8-dribbble.jpg", "דוגמת עיצוב מאתר Dribbble", [
        ("תמונה להשראה", "נכנסים ל-⟦go:dribbble.com⟧, אתר עם הרבה דוגמאות עיצוב, ומחפשים \"dashboard\". מצלמים עיצוב שאהבתם, ומוסיפים לבקשה: \"צירפתי תמונה, תעצב בסגנון שלה\"")]))
    + lg_sec("מחברים Supabase", split("assets/images/guide/" + LG + "ch8-newproject.jpg", "יצירת פרויקט חדש ב-Supabase", [
        ("שם הפרויקט", "כל שם שתרצו, למשל ביטליסט"),
        ("סיסמה", "לוחצים Generate a password, ו-Supabase ממציא סיסמה חזקה. מעתיקים אותה ושומרים בצד"),
        ("אזור (Region)", "בוחרים Frankfurt (פרנקפורט). זה השרת הקרוב ביותר לישראל, ולכן האתר יהיה מהיר יותר"),
        ("יוצרים", "לוחצים Create new project, ומחברים את הפרויקט ל-Lovable כמו בפרק 7")]))
    + tip("אחרי החיבור שולחים שוב את הבקשה עם התמונה, ומאשרים ל-Lovable לשנות את הדאטה בייס.")
    + lg_sec("מכבים את אישור המייל, רק בזמן הבדיקות", split("assets/images/guide/" + LG + "ch8-email.jpg", "הגדרות ההתחברות ב-Supabase", [
        ("Authentication (התחברות)", "נכנסים ב-Supabase לתפריט Authentication"),
        ("Sign In / Providers", "נכנסים ל-Email ומכבים את Confirm email. כך אפשר להירשם לאתר לבדיקה, בלי לחכות למייל אישור בכל פעם")]))
    + tip("לפני שהאתר עולה לאוויר, מדליקים את אישור המייל בחזרה.")
    + lg_sec("בודקים כמו משתמש אמיתי", split("assets/images/guide/" + LG + "ch8-couple.jpg", "הטופס שהזוג ממלא", [
        ("נכנסים בתור הזוג", "מעתיקים מהאירוע את הקישור שהדיג'יי שולח לזוג, ופותחים אותו בחלון חדש. ממלאים שירים וקישורים לספוטיפיי"),
        ("בודקים בתור הדיג'יי", "שומרים, נכנסים שוב בתור הדיג'יי, ובודקים שכל מה שהזוג מילא הגיע")]))
    + lg_sec("כשמשהו לא עובד", vc_list([
        ("מתארים בדיוק מה עשיתם", "\"לחצתי על \"אירוע חדש\", הוספתי שם ותאריך, לחצתי על הכפתור, והאירוע לא נוצר.\""),
        ("ומה בדיוק רציתם שיקרה", "\"בדשבורד של הדיג'יי לא רואים את הקישורים שהזוג שם. ואחרי שהזוג לוחץ שמירה, הוא צריך לעבור לעמוד שאומר שהדיג'יי קיבל הכל.\""),
        ("לא עבד? מנסים להבין מתי זה קורה", "בדוגמה הקישור לא הופיע רק כשהזוג לא כתב שם של שיר. כשמבינים מתי הבעיה קורה, אפשר לכתוב ל-Lovable בקשה מדויקת"),
    ]))
    + lg_sec("הופכים את עצמכם למנהל", split("assets/images/guide/" + LG + "ch8-role.jpg", "טבלת התפקידים ב-Supabase", [
        ("Table Editor (עורך הטבלאות)", "נכנסים לתפריט הזה ב-Supabase. כאן רואים את כל הטבלאות של המערכת"),
        ("user_roles", "הטבלה שבה כתוב מה התפקיד של כל משתמש: דיג'יי, זוג או מנהל"),
        ("התפקיד", "לוחצים פעמיים על dj בשורה שלכם, ומחליפים ל-super_admin (מנהל ראשי). אם המסך באתר לא השתנה, מבקשים מ-Lovable לבנות עמוד מנהל")]))
    + lg_sec("מוסיפים עוד דברים", vc_list([
        ("ניהול לקוחות (CRM)", "\"תוסיף לי ניהול לקוחות בתוך המערכת: שמות המתחתנים, אולם, תאריך, שעת הגעה, שעת חופה, סכום העסקה, כמה שולם ובאיזו צורת תשלום.\""),
        ("מה מוצג בדשבורד", "\"במקום כמות השירים, תציג לי בדשבורד את ההכנסה החודשית והשנתית.\""),
    ]))
    + tip("בגרסה הראשונה לא מתעכבים על כל פרט קטן בעיצוב. קודם דואגים שהכל יעבוד, נותנים לכמה דיג'ייז לנסות, ומשפרים לפי מה שהם אומרים."),
    extra=lg_video(9, "צפו בשיעור מהקורס"),
)




build_lg_chapter(
    10, "איך מסבירים ל-Lovable איך האתר צריך להיראות: מראים לו דוגמאות, לוקחים רכיבים מוכנים, ומתקנים טקסט בעצמכם בלי קרדיטים.",
    [("Lovable לא מעתיק אחד לאחד", "כשמצרפים לו צילום של אתר, הוא בונה משהו דומה בערך ב-70%. ככל שהעיצוב בתמונה פשוט יותר, התוצאה קרובה יותר"),
     ("בונים חלק אחרי חלק", "לא מצלמים עמוד שלם. מצלמים חלק אחד, למשל רק את החלק העליון של העמוד, בונים אותו, ורק אז עוברים לחלק הבא"),
     ("צבע מוביל אחד", "בוחרים צבע חזק אחד לכל האתר, ולא שניים. כותבים ל-Lovable: \"זה הצבע המוביל של כל האתר\"")],
    "בפרק הבא מחליטים מה פתוח לכולם ומה רק למשלמים",
    flow=lg_sec("אתרים להשראה: מצלמים ומצרפים", vc_list([
        ("Craftwork", "אוסף של אתרים מוכנים, מסודרים לפי נושא. מצלמים חלק שאהבתם ומצרפים ל-Lovable ⟦go:craftwork.design⟧"),
        ("Dribbble", "עשרות אלפי עיצובים של אתרים ואפליקציות. מחפשים לפי נושא, למשל \"surf\" או \"dashboard\" ⟦go:dribbble.com⟧"),
        ("Godly", "אתרים אמיתיים עם עיצוב מיוחד, מסודרים לפי סגנון ⟦go:godly.website⟧"),
        ("Mobbin", "צילומי מסך של אפליקציות מוכרות כמו Airbnb, Spotify ו-Uber. מתאים במיוחד כשבונים לטלפון ⟦go:mobbin.com⟧"),
        ("Figma ו-Canva", "תבניות עיצוב שאפשר לשנות בהן צבעים וטקסטים, להוריד כתמונה ולצרף ל-Lovable"),
    ]))
    + lg_sec("רכיבים מוכנים: מעתיקים קוד", split("assets/images/guide/" + LG + "ch9-reactbits.jpg", "רקע מונפש באתר React Bits", [
        ("Code (קוד)", "באתרים ⟦go:reactbits.dev⟧ ו-⟦go:21st.dev⟧ יש רכיבים מוכנים, כמו רקע זז או כפתור עם אנימציה. בוחרים רכיב, לוחצים על הלשונית Code, מעתיקים את הקוד ומדביקים אותו ב-Lovable"),
        ("הרכיב", "בצילום: רקע זז. Lovable מכניס אותו לאתר בדיוק כמו שהוא, ונשאר רק להחליף את הטקסט")]))
    + tip("לא כותבים ל-Lovable \"ימינה\" או \"שמאלה\". הוא עובד באנגלית, משמאל לימין, ולכן הצדדים מתבלבלים לו. כותבים: \"תחליף בין הצדדים\".")
    + lg_sec("מתקנים טקסט בעצמכם, בלי קרדיטים", split("assets/images/guide/" + LG + "ch9-code.jpg", "חיפוש מילה בקוד ב-Lovable", [
        ("קוד (Code)", "לוחצים על האייקון של הקוד למעלה (&lt;/&gt;)"),
        ("מחפשים את המילה", "לוחצים Ctrl+F ומקלידים את המילה שרוצים לשנות"),
        ("מחליפים ושומרים", "משנים רק את המילה עצמה, בלי לגעת בשום דבר אחר, ולוחצים Save. זה לא עולה קרדיטים")]))
    + lg_sec("פונטים וצבעים", vc_list([
        ("פונטים בעברית", "ממליצים לקנות פונט ייחודי לאתר שלכם, ולא להשאיר את פונט ברירת המחדל שכל AI שם, או פונטים שכולם כבר שחקו. ב-Fontly (פונטלי) הפונטים ממש זולים ⟦go:fontly.co.il⟧"),
        ("לגלות צבע ופונט מאתר אחר", "מתקינים בכרום תוסף שמזהה צבע (Color Picker) או פונט (WhatFont). לוחצים על האתר, מעתיקים את הקוד של הצבע או את שם הפונט, ושולחים ל-Lovable"),
    ])),
    extra=lg_video(10, "צפו בשיעור הראשון") .replace('</div>', '', 1) + lg_video(11, "צפו בשיעור השני").replace('\n                <div class="more-btns">', '', 1),
)


build_lg_chapter(
    22, "אתר שבו המוצר נפתח לחלקים כשגוללים למטה, כמו באתרים של אפל. בונים אותו מסרטון שמפרקים לתמונות.",
    [("איך זה עובד", "סרטון בנוי מהרבה תמונות שמוצגות מהר, אחת אחרי השנייה. מפרקים סרטון קצר לכ-240 תמונות, וכשהגולש גולל, האתר מחליף ביניהן, ונראה שהמוצר זז"),
     ("מתי כדאי", "באתר תדמית, בתיק עבודות או בהשקה של מוצר, כשרוצים שהגולש יתרשם"),
     ("מתי לא כדאי", "בחנות או באתר מכירה. 240 תמונות זה הרבה, ובטלפון עם אינטרנט איטי העמוד יכול להיטען 10 עד 20 שניות")],
    "בפרק הבא פותחים חשבון סטרייפ, כדי לקבל תשלומים",
    head_lead=False,
    top='<div class="lg-intro-block"><p class="lg-intro">בונים אתר שבו המוצר נפתח לחלקים כשגוללים למטה, כמו באתרים של אפל.</p><p class="lg-intro-sub">האפקט נראה מסובך, אבל מאחוריו טריק פשוט: סרטון קצר שמפרקים להרבה תמונות, והאתר מחליף ביניהן בזמן הגלילה. הפרק נראה ארוך כי יש בו ארבעה כלים, אבל כל כלי עושה דבר אחד: יוצרים תמונות, הופכים אותן לסרטון, מפרקים ומקטינים, ונותנים ל-Lovable.</p></div>',
    flow=lg_sec("ארבעה כלים, אחד אחרי השני", vc_list([
        ("Google Whisk", "כלי חינמי של גוגל ליצירת תמונות. יוצרים בו שתי תמונות: המוצר שלם, והמוצר מפורק לחלקים"),
        ("Google Flow", "כלי של גוגל ליצירת סרטונים. הופך את שתי התמונות לסרטון שבו המוצר נפתח"),
        ("EZGIF", "מפרק את הסרטון לתמונות (Video to PNG) ⟦go:ezgif.com⟧"),
        ("Image Compressor", "מקטין את המשקל של התמונות בלי לפגוע באיכות, כדי שהאתר ייטען מהר. בערך מ-400 מגה ל-70 ⟦go:imagecompressor.com⟧"),
    ]))
    + lg_sec("שלב 1: שתי תמונות ב-Google Whisk", vc_list([
        ("המוצר שלם", "נכנסים ל-Whisk: ⟦go:labs.google/fx/tools/whisk⟧. מעתיקים את הפרומפט, ומחליפים את [PRODUCT] בשם המוצר באנגלית", 'Ultra-high-quality product shot of [PRODUCT].\nPure solid black background (uniform, no gradients), clean studio environment.\nHyper-realistic 3D render with premium materials and realistic textures.\nSoft, controlled studio lighting with subtle reflections.\nSharp focus on the product, shallow depth of field.\nCinematic 4K quality, luxury tech aesthetic.\nCentered composition, minimalist modern style.\nNo text, no logos.'),
        ("המוצר מפורק", "אותו דבר עם הפרומפט השני. אם התמונה יצאה מוזרה, מנסים שוב", 'Ultra-high-quality exploded view of [PRODUCT].\nPure solid black background, clean studio environment.\nDisassemble into real, existing components only — no new parts, no invented geometry.\nSeparate components clearly while preserving exact position, orientation, and proportions.\nReveal both outer and inner parts. Fully opened, not partially disassembled.\nHyper-realistic 3D render, premium materials, soft studio lighting.\nCinematic 4K quality, minimalist modern composition. No text, no logos.'),
    ])
      + split("assets/images/guide/" + LG + "ch22-whisk.jpg", "יצירת תמונה ב-Google Whisk", [
        ("הפרומפט", "מדביקים את הפרומפט בתיבה"),
        ("שולחים", "לוחצים על החץ"),
        ("בוחרים", "Whisk מחזיר שתי תמונות. בוחרים את היפה יותר ומורידים אותה")]))
    + lg_sec("שלב 2: סרטון ב-Google Flow", vc_list([
        ("בוחרים תמונת התחלה ותמונת סוף", "נכנסים ל-Flow: ⟦go:labs.google/fx/tools/flow⟧. בוחרים את התמונה של המוצר השלם כהתחלה, ואת המפורק כסוף, ובוחרים סרטון אחד לרוחב"),
        ("מדביקים את הפרומפט", "", 'STRICT mechanical exploded view of the SAME product.\nDisassemble ONLY into real, existing physical components\n(outer shell, internal structure, modules, connectors, fasteners, internal parts).\n\nEach component must be separated from its exact original position\nand arranged in a clean vertical stack (Z-axis), with even spacing.\n\nAll parts perfectly aligned, same direction, exact proportions and real materials.\nNO new parts. NO duplicates. NO invented geometry. NO stylization.\nLooks like a real engineering exploded diagram.\nKeep the exact original background unchanged.'),
        ("אם אין למוצר חלקים פנימיים", "מוסיפים בסוף גם את השורה הזאת, כדי שלא ימציא חלקים", 'Only include components that are physically visible or logically expected inside the real product.\nDo NOT generate abstract layers, symbolic parts, or duplicated segments.'),
    ]) + flow([("ככה זה נראה", "בצילום: המבורגר שנפתח לשכבות. מורידים את הסרטון למחשב.", LG + "ch10-flow.jpg")]))
    + lg_sec("שלב 3: מפרקים ומקטינים", split("assets/images/guide/" + LG + "ch22-ezgif.jpg", "פירוק הסרטון לתמונות ב-EZGIF", [
        ("Frame rate", "נכנסים ל-⟦go:ezgif.com⟧, בוחרים Video to PNG ומעלים את הסרטון. כאן בוחרים 30 תמונות לשנייה"),
        ("Convert to PNG", "לוחצים להמרה. יוצאות בערך 240 תמונות"),
        ("Download frames as ZIP", "מורידים את כל התמונות בקובץ אחד, ופותחים אותו במחשב")])
      + split("assets/images/guide/" + LG + "ch22-compress.jpg", "הקטנת התמונות ב-Image Compressor", [
        ("Select files", "נכנסים ל-⟦go:imagecompressor.com⟧, בוחרים את כל התמונות (או גוררים אותן לכאן), ומורידים אותן בחזרה כשהן קטנות יותר")]))
    + lg_sec("שלב 4: מעלים ל-Supabase", split("assets/images/guide/" + LG + "ch10-bucket.jpg", "העלאת התמונות לתיקייה ב-Supabase", [
        ("Storage (אחסון)", "נכנסים ב-Supabase לתפריט Storage. כאן שומרים קבצים"),
        ("תיקייה ציבורית", "לוחצים New bucket (תיקייה חדשה), נותנים לה שם ומסמנים Public, כדי שהאתר יוכל להציג את התמונות"),
        ("Upload files", "מעלים את כל התמונות לתיקייה. זה לוקח כמה דקות")]))
    + lg_sec("שלב 5: הבקשה ל-Lovable", vc_list([
        ("שולחים את הפרומפט", "פותחים פרויקט חדש ב-Lovable ומחברים אותו ל-Supabase. בשורה FIRST image url מדביקים את הקישור לתמונה הראשונה בתיקייה שב-Supabase", 'Create a scroll-driven animation using an image sequence\nof a product disassembling (exploded view).\n\nCORE IDEA:\nAs the user scrolls, the animation plays frame-by-frame,\nrecreating a smooth mechanical disassembly.\n\nIMAGE SEQUENCE:\n- Use images named: frame-001 → frame-XXX\n- Load all frames dynamically in correct order\n- Located in folder: FRAME\n- FIRST image url: [ ADD HERE ]\n\nCRITICAL BEHAVIOR:\n- Scroll controls animation progress (0 → 1 maps to frame index)\n- Scrolling down = forward, up = backward\n\nRENDERING:\n- Use HTML5 Canvas (NOT <img>)\n- Preload all images into an array\n- drawImage + requestAnimationFrame for smooth 60fps'),
        ("מבקשים לייפות", "", "תוריד את כל הרקעים הלבנים, תעשה את הדף כהה, ובזמן הגלילה תציג כותרות וחצים לחלקים של המוצר."),
        ("מקטינים עוד, כדי שהעמוד ייטען מהר", "", 'Compress the photo to WebP at ~1600px wide and re-upload to a new bucket so the page loads much faster.'),
    ]) + split("assets/images/guide/" + LG + "ch22-lovable.jpg", "הדבקת הפרומפט ב-Lovable", [
        ("FIRST image url", "במקום [ ADD HERE ] מדביקים את הקישור לתמונה הראשונה. ב-Supabase לוחצים על התמונה הראשונה בתיקייה ומעתיקים את הקישור שלה"),
        ("שולחים", "לוחצים על החץ")])
      + flow([("התוצאה", "בכל גלילה ההמבורגר נפתח עוד שכבה, וליד כל שכבה מופיע השם שלה.", LG + "ch22-scroll.mp4")])),
    extra=lg_video(23, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    4, "Supabase שומר את כל המידע של האתר ועושה את העבודה שמאחורי הקלעים. פותחים בו חשבון בחינם ומחברים אותו ל-Lovable.",
    [("דאטה בייס (Database)", "הטבלאות שבהן נשמר המידע של האתר, למשל משתמשים, מוצרים והזמנות"),
     ("התחברות (Authentication)", "החלק שמטפל בהרשמה, בהתחברות ובשחזור סיסמה, ובודק מי נכנס לאתר"),
     ("אחסון (Storage)", "המקום שבו נשמרים קבצים: תמונות, סרטונים ומסמכים"),
     ("עדכון בזמן אמת (Realtime)", "מעדכן את המסך אצל הגולש ברגע שמשהו משתנה, בלי שהוא צריך לרענן. למשל השליח שזז על המפה באפליקציית משלוחים")],
    "בפרק הבא בוחרים תבנית ומתחילים ממנה",
    flow=lg_sec("למה לא Lovable Cloud", vc_list([
        ("Lovable Cloud", "שירות של Lovable ששומר את המידע אצלם. נוח, אבל קשה להוציא ממנו את המידע אם תרצו לעבור למקום אחר"),
        ("Supabase", "חשבון משלכם, בחינם בהתחלה. המידע תמיד שלכם, ואפשר לקחת אותו לכל מקום"),
        ("מה אנחנו בוחרים", "Supabase. כך האתר והמידע באמת שלכם"),
    ]))
    + lg_sec("פותחים חשבון", vc_list([
        ("נרשמים", "נכנסים ל-⟦go:supabase.com⟧, לוחצים Start your project ונרשמים עם מייל וסיסמה. מאשרים את המייל שנשלח אליכם"),
        ("יוצרים ארגון (Organization)", "ארגון הוא התיקייה הראשית שבה יהיו כל הפרויקטים שלכם. נותנים לו שם ובוחרים בחבילה החינמית (Free)"),
        ("יוצרים פרויקט", "נותנים שם, לוחצים Generate a password כדי לקבל סיסמה, ובוחרים אזור Frankfurt"),
    ]))
    + lg_sec("מחברים ל-Lovable", split("assets/images/guide/" + LG + "ch11-link.jpg", "חיבור ארגון Supabase ל-Lovable", [
        ("בוחרים את הארגון", "כש-Lovable יבקש לחבר מקום לשמור את המידע (בפרק 7), לוחצים Connect it here ובוחרים את הארגון שיצרתם ב-Supabase"),
        ("ממשיכים", "לוחצים Continue ובוחרים את הפרויקט. מעכשיו Lovable יוצר בו טבלאות לבד, כשצריך")]))
    + lg_sec("מכבים את אישור המייל, רק בזמן הבנייה", split("assets/images/guide/" + LG + "ch11-confirm.jpg", "כיבוי אישור מייל ב-Supabase", [
        ("Sign In / Providers", "ב-Supabase נכנסים ל-Authentication, ואז ל-Sign In / Providers"),
        ("Confirm email", "מכבים את האפשרות הזאת. כך אפשר להירשם לאתר לבדיקה, בלי לאשר מייל בכל פעם"),
        ("שומרים", "לוחצים Save changes. לפני שהאתר עולה לאוויר, מדליקים אותה בחזרה")]))
    + lg_sec("יוצרים משתמש לבד", split("assets/images/guide/" + LG + "ch11-adduser.jpg", "יצירת משתמש חדש ב-Supabase", [
        ("מייל", "ב-Authentication נכנסים ל-Users, לוחצים Add user ומקלידים מייל"),
        ("סיסמה", "כל סיסמה שתבחרו. איתה מתחברים לאתר"),
        ("אישור אוטומטי", "משאירים את Auto Confirm User מסומן, כדי שהמשתמש יאושר בלי מייל"),
        ("יוצרים", "לוחצים Create user. מאותה רשימה אפשר גם למחוק משתמשים")]))
    + tip("כדי לבנות באתר הרשמה והתחברות מספיקה בקשה אחת: \"תגדיר לי מערכת הרשמה והתחברות עם מייל וסיסמה\". Lovable בונה לבד את המסכים ואת הטבלאות."),
    extra=lg_video(4, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    21, "מערכת ניהול מאחורי האתר, כמו בוורדפרס: מסך שבו הלקוח מוסיף, עורך ומוחק תוכן לבד, בלי להיכנס ל-Lovable.",
    [("למה צריך", "לא נותנים ללקוח לעבוד ישירות ב-Lovable. מספיקה בקשה אחת לא מדויקת, והאתר יכול להישבר"),
     ("מה מקבלים", "כניסה עם מייל וסיסמה, ומסך שבו הלקוח מנהל את התוכן של האתר: נכסים, מוצרים, מנות או מאמרים"),
     ("כמה זה עולה", "בדוגמה כאן בערך 22 קרדיטים, פחות מ-30 שקל. ומערכת כזאת אפשר למכור ללקוח בכמה אלפי שקלים")],
    "בפרק הבא בונים אתר שזז בגלילה, כמו באתרים של אפל",
    flow=lg_sec("מבקשים מ-ChatGPT פרומפט", vc_list([
        ("מה מבקשים", "כותבים או מקליטים ל-ChatGPT מה רוצים, ומבקשים ממנו פרומפט ל-Lovable, למשל: \"אני צריך לבנות ב-Lovable אתר לחברת נדל\"ן: עמוד בית, עמוד נכסים ועמוד יצירת קשר. בנוסף אני רוצה מערכת ניהול כמו וורדפרס, שבה מוסיפים, עורכים ומוחקים נכסים. לכל נכס: תמונה ראשית, גלריה, כותרת, תיאור, מחיר, כתובת, ואפשרות למחיר מבצע שמוצג גדול, כשהמחיר הרגיל קטן ומחוק. תכתוב לי פרומפט מפורט ל-Lovable.\""),
    ]) + split("assets/images/guide/" + LG + "ch21-gpt.jpg", "הקלטת בקשה ב-ChatGPT", [
        ("מקליטים או כותבים", "אפשר ללחוץ על המיקרופון ולדבר, ChatGPT הופך את הדיבור לטקסט"),
        ("שולחים", "לוחצים על החץ")])
      + split("assets/images/guide/" + LG + "ch21-gptans.jpg", "הפרומפט ש-ChatGPT כתב", [
        ("שני חלקים", "ChatGPT מחלק את הפרומפט לאתר עצמו ולמערכת הניהול (Admin Dashboard, לוח הבקרה של המנהל)"),
        ("כתובת הניהול", "מערכת הניהול נפתחת בכתובת של האתר עם admin בסוף")]))
    + lg_sec("בונים ב-Lovable", split("assets/images/guide/" + LG + "ch21-paste.jpg", "הדבקת הפרומפט ב-Lovable", [
        ("מדביקים", "מעתיקים את כל מה ש-ChatGPT כתב ומדביקים ב-Lovable"),
        ("שולחים", "ChatGPT כבר תכנן הכל, אז לא צריך מצב Plan. שולחים ישר")])
      + vc_list([("מחברים Supabase", "כש-Lovable מבקש מקום לשמור את הנכסים, מחברים Supabase (פרק 4)")]))
    + lg_sec("נכנסים כמנהלים", split("assets/images/guide/" + LG + "ch21-login.jpg", "עמוד הכניסה למערכת הניהול", [
        ("אימייל", "המייל שלכם"),
        ("סיסמה", "הסיסמה שבחרתם"),
        ("כניסה", "נכנסים"),
        ("הרשמה", "בפעם הראשונה לוחצים כאן ונרשמים")])
      + split("assets/images/guide/" + LG + "ch21-noadmin.jpg", "הודעה שאין הרשאת ניהול", [
        ("אין לכם הרשאת ניהול", "בפעם הראשונה זה מה שתראו: אתם רשומים, אבל המערכת עוד לא יודעת שאתם המנהלים")])
      + vc_list([("מבקשים הרשאת ניהול", "שולחים ל-Lovable:", "נרשמתי עם המייל שלי ואין לי הרשאת ניהול. תן למייל הזה הרשאת ניהול.")])
      + split("assets/images/guide/" + LG + "ch21-granted.jpg", "Lovable נותן הרשאת ניהול", [
        ("ההרשאה עברה", "Lovable מאשר שהמייל שלכם הוא המנהל. כל מי שיירשם אחריכם יהיה משתמש רגיל"),
        ("כניסת מנהל", "באתר נוסף כפתור שמוביל למערכת הניהול")])
      + split("assets/images/guide/" + LG + "ch21-dash.jpg", "מסך הפתיחה של מערכת הניהול", [
        ("התפריט", "סקירה, נכסים, מבצעים, פניות והגדרות"),
        ("המספרים", "כמה נכסים יש, כמה מומלצים, כמה מבצעים וכמה פניות חדשות")]))
    + lg_sec("ככה נראית מערכת הניהול", split("assets/images/guide/" + LG + "ch12-admin.jpg", "מסך הוספת נכס במערכת הניהול", [
        ("התפריט", "החלקים של מערכת הניהול: סקירה, נכסים, מבצעים, פניות והגדרות"),
        ("הפרטים", "השדות שממלאים על כל נכס: כותרת, תיאור, כתובת, מחיר, מספר חדרים ושטח"),
        ("תמונות", "מעלים כמה תמונות, ובוחרים את התמונה הראשית בלחיצה על הכוכב"),
        ("שומרים", "לוחצים שמירה, והנכס מופיע באתר מיד, בלי לפרסם מחדש")]))
    + flow([("והנה הוא באתר", "הנכס החדש מופיע ברשימה, עם המחיר והפרטים.", LG + "ch12-site.jpg")])
    + lg_sec("מה עוד אפשר להוסיף", vc_list([
        ("בלוג", "\"תוסיף למערכת הניהול בלוג: כותרת, תמונה ותוכן. כל מאמר שאוסיף יופיע אוטומטית בעמוד בלוג באתר.\""),
        ("פניות למייל", "\"כל פנייה שמגיעה מטופס יצירת קשר תישלח גם למייל של בעל האתר.\""),
        ("פרטי העסק", "בהגדרות של מערכת הניהול משנים טלפון וכתובת, והם מתעדכנים בכל האתר"),
    ])),
    extra=lg_video(24, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    11, "לפני שמחברים תשלום, מחליטים מה בחינם ומה בתשלום. נותנים לאנשים לנסות בחינם, ומבקשים לשלם רק כשהם כבר משתמשים במערכת.",
    [("לשלם מהיום הראשון", "הכי פשוט לבנות, אבל רוב האנשים לא ישלמו על מערכת שהם עוד לא ניסו"),
     ("ניסיון אחד בחינם", "משתמשים במערכת פעם אחת בחינם, ומהפעם השנייה משלמים"),
     ("חינם עד גבול", "כל המערכת פתוחה, אבל עם הגבלה על הכמות, למשל עד 3 אירועים. מי שרוצה יותר משלם"),
     ("מה אנחנו בוחרים", "חינם עד גבול. מי שכבר התרגל למערכת ונעזר בה, ישלם כמה עשרות שקלים כדי להמשיך")],
    "בפרק הבא מחברים תשלומים למערכת",
    flow=lg_sec("שלב אחרי שלב", split("assets/images/guide/" + LG + "ch11-knowledge.jpg", "מסך Knowledge בהגדרות הפרויקט", [
        ("Knowledge", "בהגדרות הפרויקט נכנסים ל-Knowledge, הזיכרון הקבוע של Lovable"),
        ("מדביקים את האפיון", "מדביקים כאן את מסמך האפיון מפרק 7. כך Lovable זוכר את התוכנית, ושינוי גדול לא ישבור את מה שכבר עובד")])
        + vc_list([
        ("מבקשים עמוד חבילות", "", "תבנה עמוד שמציג את החבילות באתר: חבילה חינמית עד 3 אירועים, וחבילת פרו בתשלום ללא הגבלת אירועים."),
    ]) + split("assets/images/guide/" + LG + "ch11-pricing.jpg", "עמוד החבילות ש-Lovable בנה", [
        ("הבקשה", "מה שכתבנו ל-Lovable בצ'אט"),
        ("חינמית", "עד 3 אירועים, בלי לשלם"),
        ("פרו", "בלי הגבלה, בתשלום חודשי")])
        + vc_list([
        ("מפעילים את ההגבלה", "", "כל משתמש שאין לו חבילת פרו מוגבל ל-3 אירועים. כשהוא מנסה להוסיף את הרביעי, תציג לו הודעה עם כפתור \"שדרג עכשיו\"."),
    ]) + split("assets/images/guide/" + LG + "ch13-limit.jpg", "מסך האירועים של המערכת", [
        ("אירוע חדש", "לוחצים ומנסים להוסיף אירוע רביעי. אמורה להופיע הודעה שהגעתם למגבלה, עם כפתור שדרוג"),
        ("ניהול מנוי", "Lovable הוסיף את הכפתור הזה לבד. דרכו המשתמש משלם, מחליף כרטיס אשראי או מבטל את המנוי")]))
    + tip("באגים קטנים שמוצאים בדרך רושמים בצד, ושולחים את כולם יחד בהודעה אחת. זה חוסך קרדיטים."),
    extra=lg_video(12, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    23, "Stripe (סטרייפ) היא חברה שמאפשרת לגבות תשלומים באתר. היא לא עובדת ישירות עם ישראל, ולכן פותחים דרכה חברה אמריקאית.",
    [("היתרונות", "פותחים חשבון פעם אחת, ומחברים אליו כמה אתרים שרוצים. אין דמי מנוי חודשיים, ואפשר לגבות מלקוחות בכל העולם. גם ChatGPT ו-Lovable עצמה גובות דרך סטרייפ"),
     ("החסרונות", "עמלה של 2.9% ועוד 30 סנט על כל תשלום, וצריך לפתוח חברה בארה\"ב"),
     ("כמה זה עולה", "פתיחת החברה עולה 500 דולר, או 400 דרך קישור הנחה. אחר כך, עם רואה חשבון ודוחות שנתיים, בערך 1,000 עד 2,000 דולר בשנה"),
     ("האפשרות האחרת", "חברת סליקה ישראלית. אנחנו ממליצים על PayPlus (פיי פלוס) ⟦go:aff.pays.plus/4a5a168f-b3db-424f-bbf7-8f390e7b4580?ref=|PayPlus⟧")],
    "סיימתם את המדריך, כולל פרקי הבונוס",
    flow=tip("הפרק הזה ארוך ומורכב, ולכן אנחנו ממליצים לעבור עליו יחד עם הסרטון מהקורס.") + lg_video(22, "צפו בשיעור מהקורס")
    + lg_sec("יוצרים חשבון סטרייפ", split("assets/images/guide/" + LG + "ch23-signup.jpg", "טופס יצירת חשבון בסטרייפ", [
        ("Email", "האימייל שלכם. לכאן יגיעו כל העדכונים על החברה"),
        ("Full name", "השם המלא, כמו בדרכון"),
        ("Password", "סיסמה חזקה, ושומרים אותה במקום בטוח"),
        ("Create account", "לוחצים ליצירת החשבון. אם נכנסתם דרך קישור הנחה, רואים למעלה שהמחיר 400 דולר")]))
    + lg_sec("פותחים חברה עם Stripe Atlas", split("assets/images/guide/" + LG + "ch23-letsgo.jpg", "מסך הפתיחה של Stripe Atlas", [
        ("Let's go!", "Stripe Atlas הוא השירות של סטרייפ לפתיחת חברה. לוחצים כאן כדי להתחיל")])
        + split("assets/images/guide/" + LG + "ch14-atlas.jpg", "טופס פתיחת חברה ב-Stripe Atlas", [
        ("ממלאים לפי הסדר", "שם החברה, תיאור, מי הבעלים ומה התפקידים. בודקים כל פרט, כי קשה לשנות אחר כך")])
        + split("assets/images/guide/" + LG + "ch23-pay.jpg", "דף התשלום של Stripe Atlas", [
        ("ההנחה", "קוד ההנחה כבר מופיע כאן, ומוריד 100 דולר"),
        ("Card", "פרטי כרטיס האשראי"),
        ("Pay", "לוחצים לתשלום, וסטרייפ מתחילים לטפל בניירת")]))
    + lg_sec("מה קורה אחרי התשלום", split("assets/images/guide/" + LG + "ch23-progress.jpg", "מסך ההתקדמות של Stripe Atlas", [
        ("Application review", "סטרייפ בודקים את הבקשה. לוקח יום"),
        ("Incorporation", "החברה נפתחת, עם כתובת במדינת דלאוור בארה\"ב. לוקח יום-יומיים"),
        ("Tax ID (EIN)", "המספר של החברה מול רשויות המס בארה\"ב. מגיע תוך חודש לכל היותר"),
        ("Next steps", "הצעדים הבאים. עוברים עליהם לפי הסדר")]))
    + lg_sec("מפעילים תשלומים", split("assets/images/guide/" + LG + "ch14-activate.jpg", "המסך הראשי של סטרייפ", [
        ("Continue activating", "במסך הראשי של סטרייפ לוחצים כאן, וממשיכים לפי השלבים שסטרייפ מציג")])
        + split("assets/images/guide/" + LG + "ch23-secure.jpg", "הגנה על החשבון בסטרייפ", [
        ("Add passkey", "מפתח כניסה בטלפון. סורקים את הברקוד, והטלפון מזהה את הפנים שלכם בכל כניסה"),
        ("Continue", "ממשיכים. סטרייפ נותנים קוד גיבוי, ושומרים אותו למקרה שהטלפון ילך לאיבוד")]))
    + lg_sec("פותחים חשבון בנק אמריקאי", split("assets/images/guide/" + LG + "ch23-bank.jpg", "השוואת חשבונות בנק בסטרייפ", [
        ("Set up now", "פותחים חשבון בנק של סטרייפ עצמה. הכסף מהתשלומים נכנס ישר לשם, בלי עוד גורם באמצע")])
        + split("assets/images/guide/" + LG + "ch23-idphone.jpg", "אימות זהות דרך הטלפון", [
        ("סורקים בטלפון", "סורקים את הברקוד, ומצלמים את הדרכון. רישיון נהיגה ישראלי לא מתקבל")])
        + vc_list([
        ("מחכים", "החשבון נפתח תוך כמה ימים"),
        ("בודקים את המייל", "אם חסר מסמך, סטרייפ שולחים מייל עם קישור. נכנסים ומעלים"),
    ])),
    extra=lg_video(22, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    12, "מחברים את סטרייפ למערכת. כל מי שלוחץ \"שדרג עכשיו\" עובר לדף תשלום, ומשלם כל חודש. צריך חשבון סטרייפ, ופרק 23 מסביר איך פותחים אותו.",
    [("מפתח API", "קוד סודי שסטרייפ נותן לכם. Lovable משתמש בו כדי לחבר את האתר לחשבון הסטרייפ שלכם ולגבות תשלומים"),
     ("שומרים עליו", "מי שיש לו את המפתח יכול לגשת לכסף בחשבון. לא שולחים אותו לאף אחד, ומדביקים אותו רק ב-Lovable")],
    "בפרק הבא מוסיפים התחברות עם גוגל",
    flow=lg_sec("שלב 1: מבקשים מ-Lovable", vc_list([
        ("כותבים ל-Lovable", "מסבירים בדיוק מה רוצים, גם אם זה מרגיש כמו חזרה על מה שכבר אמרתם", "אני רוצה לחבר סליקה של Stripe למערכת. רק מי שמשלם יהיה משתמש פרו. אחרי שמשתמש הגיע ל-3 אירועים ולחץ \"שדרג עכשיו\", הוא יעבור לדף תשלום של חבילת פרו."),
    ]))
    + lg_sec("שלב 2: יוצרים מפתח בסטרייפ", split("assets/images/guide/" + LG + "ch15-keys.jpg", "מסך המפתחות בסטרייפ", [
        ("Developers (מפתחים)", "נכנסים ל-⟦go:dashboard.stripe.com⟧ ולוחצים כאן, בתחתית המסך"),
        ("Create restricted key", "יוצרים מפתח מוגבל, שיכול לעשות רק את מה שצריך, ולכן בטוח יותר")])
      + split("assets/images/guide/" + LG + "ch12-use.jpg", "בחירת סוג השימוש במפתח", [
        ("Providing this key to another website", "בוחרים באפשרות הזאת, כי המפתח הולך למערכת חיצונית"),
        ("Continue", "ממשיכים")])
      + split("assets/images/guide/" + LG + "ch12-name.jpg", "שם וכתובת למפתח", [
        ("Name", "שם למפתח, למשל שם האתר"),
        ("URL", "הכתובת של האתר ב-Lovable. אחר כך לוחצים Create restricted key בתחתית החלון")])
      + split("assets/images/guide/" + LG + "ch12-copy.jpg", "המפתח החדש בסטרייפ", [
        ("המפתח", "לוחצים עליו ומעתיקים. סטרייפ מציג אותו רק פעם אחת"),
        ("Done", "סוגרים את החלון")]))
    + lg_sec("שלב 3: מדביקים ב-Lovable", split("assets/images/guide/" + LG + "ch12-paste.jpg", "הדבקת המפתח של סטרייפ ב-Lovable", [
        ("Enable Stripe", "Lovable פותח חלון ומבקש את המפתח. מדביקים אותו כאן"),
        ("Submit", "לוחצים. אחר כך Lovable מבקש אישור ליצור את המנוי בסטרייפ בעצמו. בהתחלה קובעים מחיר של 2 שקלים, כדי לבדוק עם הכרטיס שלכם בלי לשלם הרבה")]))
    + lg_sec("שלב 4: בודקים", split("assets/images/guide/" + LG + "ch12-checkout.jpg", "דף התשלום של סטרייפ", [
        ("המחיר", "לוחצים \"שדרג עכשיו\" באתר, ומגיעים לדף התשלום של סטרייפ"),
        ("Subscribe", "משלמים בכרטיס שלכם וחוזרים למערכת. אם אפשר להוסיף אירועים בלי הגבלה, הכל עובד")])
      + split("assets/images/guide/" + LG + "ch12-trans.jpg", "רשימת העסקאות בסטרייפ", [
        ("Transactions (עסקאות)", "בסטרייפ, כל תשלום מופיע כאן עם כל הפרטים")]))
    + lg_sec("אם זה לא עובד", vc_list([
        ("שילמתי ועדיין רואה \"שדרג\"", "", "שילמתי וחזרתי למערכת, אבל אני עדיין רואה את הכפתור \"שדרג לפרו\" ואי אפשר להוסיף אירועים. תבדוק למה ותתקן. ותדאג שמי ששילם יקבל פרו אוטומטית, בלי רענון."),
    ]))
    + tip("אפשר לבנות כמה חבילות, למשל: עד 3 אירועים בחינם, עד 20 אירועים ב-20 דולר, ועד 50 אירועים ב-100 דולר. מבקשים מ-Lovable, והוא בונה."),
    extra=lg_video(13, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    13, "כפתור \"התחברות עם Google\" חוסך לגולשים להמציא סיסמה חדשה. Lovable בונה את הכפתור, ואתם מחברים את גוגל ל-Supabase.",
    [("מה צריך", "שני קודים שגוגל נותן: Client ID ו-Client Secret. מדביקים אותם ב-Supabase, וכך הוא יכול לעבוד מול גוגל"),
     ("כמה זמן", "בערך 10 דקות, פעם אחת לכל אתר")],
    "בפרק הבא שולחים את הטופס של האתר למייל",
    flow=lg_sec("שלב 1: Lovable בונה את הכפתור", split("assets/images/guide/" + LG + "ch13-button.jpg", "Lovable בנה כפתור התחברות עם Google", [
        ("כותבים ל-Lovable", "", "אני רוצה לאפשר התחברות עם Google באתר."),
        ("הכפתור מוכן", "Lovable מוסיף לעמוד ההתחברות כפתור \"התחבר עם Google\". הוא עוד לא עובד, כי גוגל ו-Supabase עוד לא מכירים זה את זה")]))
    + lg_sec("שלב 2: מדליקים את גוגל ב-Supabase", split("assets/images/guide/" + LG + "ch13-providers.jpg", "רשימת דרכי ההתחברות ב-Supabase", [
        ("Authentication", "נכנסים לפרויקט ב-⟦go:supabase.com⟧, ולוחצים בתפריט על Authentication"),
        ("Sign In / Providers", "זו הרשימה של כל הדרכים להתחבר לאתר"),
        ("Google", "גוללים למטה ולוחצים על Google")])
      + split("assets/images/guide/" + LG + "ch13-toggle.jpg", "הדלקת התחברות עם Google ב-Supabase", [
        ("מדליקים", "לוחצים על המתג Enable Sign in with Google, עד שהוא ירוק"),
        ("מעתיקים את Callback URL", "לוחצים Copy ליד הכתובת, ושומרים אותה בצד. משאירים את החלון פתוח, כי נחזור אליו")]))
    + lg_sec("שלב 3: פותחים פרויקט בגוגל", split("assets/images/guide/" + LG + "ch13-gproject.jpg", "פרויקט חדש ב-Google Cloud", [
        ("פרויקט חדש", "נכנסים ל-⟦go:console.cloud.google.com⟧ עם חשבון הגוגל שלכם. לוחצים על שם הפרויקט למעלה, ואז New project, ונותנים לו את שם האתר"),
        ("OAuth consent screen", "בתפריט APIs & Services לוחצים על OAuth consent screen. זה המסך שהגולש רואה כשהוא מתחבר עם גוגל")]))
    + lg_sec("שלב 4: מגדירים את מסך ההתחברות של גוגל", split("assets/images/guide/" + LG + "ch13-getstarted.jpg", "Get started ב-Google Auth Platform", [
        ("Get started", "לוחצים על הכפתור הכחול")])
      + split("assets/images/guide/" + LG + "ch13-config.jpg", "ארבעת שלבי ההגדרה בגוגל", [
        ("App Information", "שם האתר, והמייל שלכם", None, "assets/images/guide/" + LG + "ch13-appinfo.jpg"),
        ("Audience", "בוחרים External, האפשרות השנייה, כדי שכל אחד יוכל להתחבר", None, "assets/images/guide/" + LG + "ch13-audience.jpg"),
        ("Contact Information", "שוב המייל שלכם", None, "assets/images/guide/" + LG + "ch13-contact.jpg"),
        ("Finish", "מסמנים שמסכימים, לוחצים Continue ואז Create", None, "assets/images/guide/" + LG + "ch13-finish.jpg")]))
    + lg_sec("שלב 5: יוצרים מפתח בגוגל", split("assets/images/guide/" + LG + "ch13-client.jpg", "יצירת מפתח OAuth בגוגל", [
        ("Clients", "בתפריט משמאל לוחצים Clients, ואז Create client"),
        ("Application type", "בוחרים Web application"),
        ("Name", "כותבים את שם האתר")])
      + split("assets/images/guide/" + LG + "ch16-google.jpg", "הכתובות במפתח של גוגל", [
        ("הכתובת של האתר", "בשדה Authorized JavaScript origins כותבים את הכתובת של האתר, למשל https://bob.co.il"),
        ("כתובת החזרה", "בשדה Authorized redirect URIs מדביקים את Callback URL שהעתקתם בשלב 2"),
        ("יוצרים", "לוחצים Create. גוגל מציג שני קודים: Client ID ו-Client Secret")]))
    + lg_sec("שלב 6: מדביקים את הקודים ב-Supabase", split("assets/images/guide/" + LG + "ch13-keys.jpg", "הדבקת הקודים מגוגל ב-Supabase", [
        ("Client IDs", "חוזרים לחלון של Supabase שהשארתם פתוח, ומדביקים כאן את Client ID"),
        ("Client Secret", "מדביקים כאן את Client Secret"),
        ("Save", "לוחצים Save. ליד Google ברשימה יופיע Enabled")]))
    + lg_sec("שלב 7: מעדכנים את כתובת האתר", split("assets/images/guide/" + LG + "ch13-url.jpg", "URL Configuration ב-Supabase", [
        ("Authentication", "ב-Supabase נשארים ב-Authentication"),
        ("URL Configuration", "משנים את Site URL לכתובת של האתר שלכם, ולוחצים Save. לפעמים עוברות כמה שעות עד שההתחברות מתחילה לעבוד")]))
    + lg_sec("מוסיפים פרופיל", vc_list([
        ("עמוד פרופיל", "", "תיצור עמוד פרופיל אישי בדשבורד, עם כל הפרטים שאפשר לקבל מגוגל, ושדה לטלפון."),
    ])),
    extra=lg_video(14, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    14, "בוורדפרס ובוויקס פניות מטופס באתר מגיעות למייל לבד. ב-Lovable צריך לחבר לשם כך שירות לשליחת מיילים, בשם Resend.",
    [("למה צריך את Resend", "Lovable לא יודע לשלוח מיילים בעצמו. Resend הוא שירות ששולח מיילים בשם האתר. הוא חינמי בהתחלה, ופותחים בו חשבון בדקה")],
    "בפרק הבא עושים את הפינישים האחרונים",
    flow=lg_sec("שלב 1: מבקשים טופס", vc_list([
        ("כותבים ל-Lovable", "", "תבנה לי דף צור קשר עם טופס: שם, טלפון, מייל והודעה. אני רוצה שהפרטים יישלחו אליי למייל.")])
      + split("assets/images/guide/" + LG + "ch14-form.jpg", "דף צור קשר ש-Lovable בנה", [
        ("הטופס מוכן", "Lovable בונה דף עם הטופס. הוא עוד לא שולח מיילים, כי חסר לו Resend")]))
    + lg_sec("שלב 2: פותחים חשבון ב-Resend", split("assets/images/guide/" + LG + "ch14-resend.jpg", "האתר של Resend", [
        ("Get Started", "נכנסים ל-⟦go:resend.com⟧, לוחצים Get Started, נרשמים ומאשרים את המייל שנשלח אליכם")]))
    + lg_sec("שלב 3: יוצרים מפתח", split("assets/images/guide/" + LG + "ch14-apikey.jpg", "יצירת מפתח ב-Resend", [
        ("API Keys", "בתפריט משמאל נכנסים ל-API Keys (מפתחות)"),
        ("Add API Key", "לוחצים, נותנים שם, בוחרים Full access (גישה מלאה), ומעתיקים את המפתח")]))
    + lg_sec("שלב 4: מדביקים ב-Lovable", split("assets/images/guide/" + LG + "ch14-secret.jpg", "הדבקת המפתח ב-Lovable", [
        ("Add Secret", "Lovable פותח חלון קטן ומבקש את המפתח. מדביקים אותו כאן"),
        ("Submit", "לוחצים, ואחר כך כותבים ל-Lovable לאיזה מייל לשלוח את הפניות")]))
    + lg_sec("שלב 5: בודקים", split("assets/images/guide/" + LG + "ch14-mail.jpg", "הפנייה הגיעה למייל", [
        ("הפנייה הגיעה", "שולחים פנייה מהאתר ובודקים את המייל. בפעם הראשונה היא כנראה תגיע לתיקיית הספאם, ושם מסמנים אותה \"לא ספאם\"")])),
    extra=tip("בחשבון החינמי של Resend אפשר לשלוח רק למייל שאיתו נרשמתם. כדי לשלוח לכל מייל, מחברים ב-Resend את הכתובת של האתר (הדומיין).")
    + lg_video(16, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    19, "כדי לחבר כתובת משלכם, ושתהיה לכם האפשרות להפסיק לשלם ל-Lovable כל חודש, מחברים את האתר לאחסון חיצוני.",
    [("האתר בבעלותכם", "הקבצים של האתר נשמרים אצלכם, ולא רק בתוך Lovable"),
     ("יש גיבויים", "אם משהו נשבר, אפשר לחזור לגרסה קודמת של האתר"),
     ("בלי מנוי Pro", "ב-Lovable חיבור כתובת משלכם דורש חבילת Pro. באחסון חיצוני לא צריך אותה")],
    "בפרק הבא מחברים Cloudflare",
    flow=lg_sec("מחברים את הכתובת ב-4CODE", split("assets/images/guide/" + LG + "ch19-domains.jpg", "עמוד הדומיינים של הפרויקט ב-4CODE", [
        ("דומיינים", "בפרויקט ב-4CODE לוחצים על הלשונית דומיינים, ומוסיפים את הכתובת שלכם"),
        ("שתי רשומות", "4CODE מציג שתי רשומות. מכל אחת מעתיקים את הסוג, השם והערך")]))
    + lg_sec("מדביקים את הרשומות אצל רשם הדומיין", split("assets/images/guide/" + LG + "ch19-registrar.jpg", "איור: הוספת רשומות DNS אצל רשם הדומיין", [
        ("הוסף רשומה", "נכנסים לאתר שממנו קניתם את הכתובת, ופותחים את ניהול ה-DNS של הדומיין. אצל כל רשם השם קצת שונה"),
        ("שתי השורות", "מוסיפים שורה לכל רשומה: בוחרים את הסוג, ומדביקים את השם ואת הערך מ-4CODE"),
        ("שמור", "שומרים. אם תחברו בהמשך Cloudflare (פרק 20), הרשומות יעברו לשם")])
      + vc_list([
        ("מחכים", "בדרך כלל זה עובד אחרי כמה דקות, ולפעמים לוקח עד 72 שעות"),
        ("אין לכם עדיין כתובת?", "אפשר לקנות אותה ישירות ב-4CODE ⟦go:4code.co.il⟧"),
    ])),
    extra=lg_video(15, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    15, "שני דברים לפני שמעלים את האתר לאוויר או מוסרים אותו ללקוח: איך הוא נראה כששולחים את הקישור, ובדיקת אבטחה.",
    [],
    "בפרק הבא מחברים Google Analytics",
    flow=lg_sec("תמונה וטקסט לשיתוף", split("assets/images/guide/" + LG + "ch15-wa.jpg", "קישור לאתר בוואטסאפ", [
        ("איפה זה מופיע", "כששולחים קישור לאתר בוואטסאפ או בפייסבוק, מופיעים לידו תמונה, כותרת ותיאור. אם לא משנים, יופיעו שם הפרטים של Lovable")])
      + split("assets/images/guide/" + LG + "ch15-edit.jpg", "הגדרות הפרסום ב-Lovable", [
        ("Publish", "לוחצים Publish למעלה"),
        ("Website info", "לוחצים על העיפרון ליד Website info (פרטי האתר)")])
      + split("assets/images/guide/" + LG + "ch15-info.jpg", "פרטי האתר לשיתוף", [
        ("Icon & title", "סמל קטן, בדרך כלל הלוגו, ושם האתר"),
        ("Description", "תיאור קצר של האתר"),
        ("Social image", "התמונה הגדולה שמופיעה ליד הקישור. מעלים תמונה משלכם"),
        ("Done", "שומרים, ומפרסמים שוב")]))
    + lg_sec("בדיקת אבטחה, בחינם", split("assets/images/guide/" + LG + "ch19-security.jpg", "מסך בדיקת האבטחה ב-Lovable", [
        ("Security (אבטחה)", "פותחים את Security (תחת More)"),
        ("Update (בדיקה מחדש)", "Lovable סורק את האתר ומחפש בעיות אבטחה. זה בחינם"),
        ("Try to fix all (לתקן הכל)", "Lovable מתקן את כל הבעיות בעצמו. גם זה בחינם")]))
    + lg_sec("כשנשארות אזהרות", vc_list([
        ("אדום: חובה לתקן", "שגיאות (Errors) הן בעיות חשובות. מתקנים עד שלא נשארות"),
        ("צהוב: לשיקולכם", "אזהרות (Warnings) מומלץ לתקן, אבל זה לא חובה"),
        ("לא מבינים אזהרה?", "מצלמים אותה ושואלים את ChatGPT אם זה חשוב. אם לא, לוחצים Ignore (להתעלם)"),
    ])),
    extra=lg_video(17, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    16, "Google Analytics הוא כלי חינמי של גוגל שמראה כמה אנשים נכנסים לאתר, מאיפה הם מגיעים, כמה זמן נשארים ואילו עמודים רואים.",
    [("למה צריך", "כך יודעים מה עובד באתר ומה לא. אם הרבה אנשים נכנסים לעמוד ויוצאים מהר, משהו בו לא עובד. ואם עמוד מקבל הרבה כניסות, כדאי להשקיע בו"),
     ("כמה זמן", "פחות מ-10 דקות. הנתונים מתחילים להופיע תוך 48 שעות")],
    "בפרק הבא מעבירים פרויקט ללקוח",
    flow=lg_sec("שלב 1: פותחים חשבון", split("assets/images/guide/" + LG + "ch16-ga-start.jpg", "פתיחת חשבון ב-Google Analytics", [
        ("יצירת חשבון", "נכנסים ל-⟦go:analytics.google.com⟧ ולוחצים יצירת חשבון. נותנים לחשבון שם, למשל שם העסק")]))
    + lg_sec("שלב 2: פרטי האתר", split("assets/images/guide/" + LG + "ch16-ga-property.jpg", "מדינה ומטבע ב-Google Analytics", [
        ("מדינה", "כותבים את שם האתר, ובחיפוש בוחרים ישראל"),
        ("מטבע", "בוחרים שקל"),
        ("הבא", "בשני המסכים הבאים בוחרים את סוג העסק ומה רוצים להשיג מהאתר, לפי מה שנכון לכם")]))
    + lg_sec("שלב 3: מאשרים את התנאים", split("assets/images/guide/" + LG + "ch16-ga-terms.jpg", "אישור התנאים של Google Analytics", [
        ("מדינה", "בוחרים ישראל"),
        ("תיבת הסימון", "מסמנים אותה"),
        ("אני מסכים", "לוחצים, וממשיכים")]))
    + lg_sec("שלב 4: בוחרים אתר", split("assets/images/guide/" + LG + "ch16-ga-platform.jpg", "בחירת פלטפורמה ב-Google Analytics", [
        ("אתר", "לוחצים על אתר, כי מחברים אתר ולא אפליקציה")]))
    + lg_sec("שלב 5: הכתובת של האתר", split("assets/images/guide/" + LG + "ch16-ga-stream.jpg", "הכתובת של האתר ב-Google Analytics", [
        ("כתובת האתר", "כותבים את הכתובת, בלי https, למשל bob.co.il"),
        ("שם", "שם לאתר, כל שם שתבחרו"),
        ("יצירה והמשך", "לוחצים, וגוגל מציג את קוד המעקב")]))
    + lg_sec("שלב 6: מעתיקים את הקוד", split("assets/images/guide/" + LG + "ch16-ga-code.jpg", "קוד המעקב של גוגל", [
        ("העתקה", "לוחצים על הכפתור ליד הקוד. משאירים את החלון פתוח"),
        ("Test installation", "את הכפתור הזה לוחצים רק בשלב 8")]))
    + lg_sec("שלב 7: מדביקים ב-Lovable", vc_list([
        ("מעתיקים את הבקשה", "ומדביקים אחריה את הקוד שגוגל נתן", "אני רוצה להתקין Google Analytics באתר שלי. זה הקוד שגוגל נתן לי, תתקין אותו בכל העמודים:")])
      + split("assets/images/guide/" + LG + "ch16-ga-lovable.jpg", "הדבקת הקוד ב-Lovable", [
        ("שולחים", "הבקשה והקוד נשלחים ל-Lovable בהודעה אחת"),
        ("Publish", "כש-Lovable מסיים, לוחצים Publish כדי שהשינוי יעלה לאתר")]))
    + lg_sec("שלב 8: בודקים שזה עובד", split("assets/images/guide/" + LG + "ch16-ga-confirm.jpg", "גוגל מצא את הקוד באתר", [
        ("ההודעה הירוקה", "חוזרים לגוגל ולוחצים Test installation. אם הכל תקין, מופיעה הודעה שהקוד נמצא באתר. אם לא, מחכים דקה ובודקים שוב"),
        ("Confirm", "לוחצים לאישור")])
      + split("assets/images/guide/" + LG + "ch16-ga-home.jpg", "דף הבית של Google Analytics", [
        ("עדיין אין נתונים", "זה תקין. חוזרים אחרי 48 שעות, והנתונים כבר שם")])),
    extra=lg_video(20, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    20, "Cloudflare מגן על האתר, משפר את המהירות שלו, ואפשר להתחיל בחינם.",
    [("אבטחה", "חוסם מתקפות ותוכנות אוטומטיות זדוניות (בוטים) לפני שהן מגיעות לאתר"),
     ("מהירות", "שומר עותקים של האתר בשרתים בכל העולם, וכל גולש מקבל את האתר מהשרת הקרוב אליו"),
     ("יציבות", "האתר נשאר באוויר גם כשנכנסים אליו הרבה אנשים בבת אחת, או כשיש מתקפה")],
    "סיימתם את המדריך. בפרקי הבונוס: מערכת ניהול, עיצוב מתקדם ופתיחת חשבון סטרייפ",
    flow=lg_sec("שלב 1: פותחים חשבון", split("assets/images/guide/" + LG + "ch20-start.jpg", "האתר של Cloudflare", [
        ("Start for free", "נכנסים ל-⟦go:cloudflare.com⟧, לוחצים ונרשמים. בוחרים בחבילה החינמית (Free)")]))
    + lg_sec("שלב 2: מוסיפים את הכתובת", split("assets/images/guide/" + LG + "ch20-domains.jpg", "התפריט של Cloudflare", [
        ("Domains", "בתפריט משמאל לוחצים Domains, ואז Add a domain")])
      + split("assets/images/guide/" + LG + "ch20-add.jpg", "הוספת כתובת ב-Cloudflare", [
        ("הכתובת", "מקלידים את הכתובת של האתר"),
        ("Import DNS records automatically", "משאירים את האפשרות הזאת מסומנת. Cloudflare מעתיק לבד את הרשומות שכבר יש"),
        ("Continue", "ממשיכים, ובוחרים בחבילה החינמית")]))
    + lg_sec("שלב 3: מחליפים שרתי שמות (Nameservers)", split("assets/images/guide/" + LG + "ch21-cloudflare.jpg", "הוראות החלפת שרתי השמות ב-Cloudflare", [
        ("שני השרתים של Cloudflare", "שרתי השמות קובעים מי מנהל את הכתובת. לוחצים Click to copy ליד כל אחד"),
        ("הישנים", "השרתים שמסומנים באדום הם הישנים, ואותם מחליפים")])
      + split("assets/images/guide/" + LG + "ch20-registrar.jpg", "החלפת שרתי השמות אצל רשם הדומיין", [
        ("מדביקים", "באתר שבו קניתם את הכתובת מוחקים את שרתי השמות הישנים, ומדביקים במקומם את שני השרתים של Cloudflare"),
        ("שומרים", "לוחצים עדכון או שמירה. לפעמים החברה שולחת מייל לאישור השינוי")]))
    + lg_sec("שלב 4: מחכים", split("assets/images/guide/" + LG + "ch20-wait.jpg", "Cloudflare מחכה לשינוי", [
        ("Check nameservers now", "חוזרים ל-Cloudflare. בדרך כלל זה עובד אחרי שעה-שעתיים, ולפעמים עד יום. אפשר ללחוץ כאן כדי לבדוק שוב")])
      + split("assets/images/guide/" + LG + "ch20-active.jpg", "האתר מחובר ל-Cloudflare", [
        ("מחובר", "כשהחיבור עובד, כתוב כאן שהאתר עובר דרך Cloudflare"),
        ("DNS", "נכנסים לכאן ובודקים שהרשומות מ-4CODE נמצאות ברשימה")]))
    + lg_sec("אחרי החיבור", vc_list([
        ("ענן כתום או אפור", "ליד כל רשומה יש ענן. כתום (Proxied) אומר שהגולשים עוברים דרך Cloudflare ומקבלים את ההגנה והמהירות. אפור (DNS only) אומר שהרשומה רק מפנה לאתר, בלי Cloudflare באמצע"),
        ("אם האתר לא נפתח אחרי המעבר", "מעבירים את הענן לאפור, מחכים ש-4CODE יסיים להנפיק לאתר אישור אבטחה (SSL), ואז מחזירים לכתום"),
        ("הודעה על יותר מדי הפניות", "אם הדפדפן מציג \"too many redirects\", נכנסים ב-Cloudflare ל-SSL/TLS ובוחרים Full (strict)"),
    ]))
    + lg_sec("מה בעצם עשינו", vc_list([
        ("החלפנו את שרתי השמות", "מעכשיו Cloudflare מנהל את הכתובת, וההגדרות אצל החברה שבה קניתם כבר לא משפיעות"),
        ("הרשומות עברו לבד", "Cloudflare העתיק את הרשומות, כולל שתי הרשומות מ-4CODE. בכל זאת בודקים בלשונית DNS שהן שם, ומוסיפים מה שחסר"),
        ("גם רשומות של מייל", "אם יש לכם מייל על הכתובת, כמו info@bob.co.il, בודקים שגם הרשומות שלו (MX) שם. אחרת המיילים יפסיקו להגיע"),
    ])),
    extra=lg_video(21, "צפו בשיעור מהקורס"),
)


build_lg_bonus(9, "תוסף ל-Lovable שמאפשר לבנות בלי לשרוף קרדיטים",
    flow=lg_sec("איך זה עובד", vc_list([
        ("מחברים את הפרויקט ל-GitHub", "GitHub הוא מחסן שבו נשמר עותק של הקוד של האתר. דרכו התוסף משנה את האתר"),
        ("מורידים את התוסף מהאתר הרשמי", "Push It, כפתור קטן שנכנס לכרום"),
        ("כותבים לתוסף במקום ל-Lovable", "אותן בקשות, בלי שיורדים קרדיטים מהחשבון ב-Lovable"),
    ]))
    + lg_sec("מחברים את הפרויקט ל-GitHub", split("assets/images/guide/" + LG + "bonus-git.jpg", "הגדרות Git בפרויקט ב-Lovable", [
        ("More", "בתוך הפרויקט לוחצים למעלה על More (עוד)"),
        ("Developer", "בתפריט שנפתח לוחצים Developer (מפתחים)"),
        ("Git", "לוחצים Git"),
        ("GitHub", "בוחרים GitHub")])
      + split("assets/images/guide/" + LG + "bonus-connect.jpg", "בחירת חשבון GitHub", [
        ("Connect", "לוחצים Connect (חיבור) ליד החשבון שלכם. אם עוד אין לכם חשבון, Add connection פותח חשבון חדש")])
      + split("assets/images/guide/" + LG + "bonus-synced.jpg", "הפרויקט מחובר ל-GitHub", [
        ("Connected", "מופיע ירוק: הפרויקט מחובר"),
        ("ההודעה למטה", "Lovable מודיע שהקוד הועתק ל-GitHub")]))
    + lg_sec("נרשמים ל-Push It", vc_list([
        ("נכנסים לאתר", "⟦go:push-it.co.il|push-it.co.il⟧"),
    ]) + split("assets/images/guide/" + LG + "bonus-plans.jpg", "בחירת מסלול ותשלום ב-Push It", [
        ("המסלול", "בוחרים את המסלול שמתאים לכם"),
        ("אימייל וסיסמה", "פותחים חשבון"),
        ("התנאים", "מסמנים שקראתם את תנאי השימוש"),
        ("אמצעי תשלום", "Apple Pay, Google Pay או כרטיס אשראי"),
        ("תשלום", "לוחצים ומשלמים")])
      + split("assets/images/guide/" + LG + "bonus-key.jpg", "האזור האישי ב-Push It", [
        ("הורדה ל-Chrome", "אחרי התשלום עוברים לאזור האישי. לוחצים כאן כדי להתקין את התוסף"),
        ("העתקה", "מעתיקים את מפתח הרישיון. זה כמו קוד כניסה שמראה לתוסף ששילמתם")]))
    + lg_sec("מתקינים את התוסף", split("assets/images/guide/" + LG + "bonus-store.jpg", "התוסף בחנות של Chrome", [
        ("האייקון", "בחנות של Chrome לוחצים \"הוספה ל-Chrome\" ומאשרים. האייקון של Push It מופיע ליד שורת הכתובת"),
        ("ההודעה", "Chrome מאשר שהתוסף נוסף")])
      + split("assets/images/guide/" + LG + "bonus-license.jpg", "הגדרות התוסף בתוך הפרויקט", [
        ("פותחים את התוסף", "חוזרים לפרויקט ב-Lovable ולוחצים על האייקון של Push It"),
        ("מפתח הרישיון", "מדביקים כאן את המפתח שהעתקתם"),
        ("שמירת מפתח", "לוחצים לשמור"),
        ("המאגר", "התוסף מוצא לבד את הפרויקט ב-GitHub. בודקים שזה השם של הפרויקט שלכם")]))
    + lg_sec("מבקשים שינוי", split("assets/images/guide/" + LG + "bonus-prompt.jpg", "כתיבת בקשה בתוסף", [
        ("מה רוצים לשנות", "כותבים את הבקשה כמו שהייתם כותבים ל-Lovable"),
        ("קדימה, לדרך!", "שולחים. התוסף עושה את השינוי ושומר אותו ב-GitHub")])
      + vc_list([("דוגמה", "תחליף את הצבע הכחול של האתר לצבע צהוב כמו הצ'יפס שיש בתמונה בדף הבית")])
      + split("assets/images/guide/" + LG + "bonus-result.jpg", "האתר אחרי השינוי", [
        ("הכפתור", "הכפתור הכחול נהיה צהוב"),
        ("הלוגו", "גם הלוגו והתפריט קיבלו את הצבע החדש. Lovable מושך את השינוי מ-GitHub לבד")]))
    + tip("שינויים קטנים כותבים לתוסף, ואת הקרדיטים של Lovable שומרים לדברים שרק הוא יודע לעשות, כמו לחבר מסד נתונים."))


build_lg_chapter(
    17, "איך מוסיפים אנשים לעבודה על הפרויקט בלי לתת להם את הסיסמה שלכם, ואיך מעבירים פרויקט ללקוח כך שיהיה שלו.",
    [("סביבת עבודה (Workspace)", "החשבון המשותף ב-Lovable: כמה אנשים עובדים בו על כמה פרויקטים, וכולם משתמשים באותם קרדיטים"),
     ("מנהל (Admin)", "יכול לעשות הכל, כולל להוסיף ולהסיר אנשים"),
     ("עורך (Editor)", "יכול לבנות ולשנות פרויקטים, אבל לא לנהל את סביבת העבודה"),
     ("צופה (Viewer)", "יכול רק לראות, בלי לשנות כלום")],
    "בפרק הבא מוציאים את האתר לשרת משלכם",
    flow=lg_sec("מזמינים אנשים לכל הפרויקטים", split("assets/images/guide/" + LG + "ch17-menu.jpg", "התפריט של סביבת העבודה", [
        ("Settings", "לוחצים למעלה משמאל על שם סביבת העבודה. Settings פותח את ההגדרות שלה"),
        ("Invite members", "קיצור דרך להזמנת אנשים")])
      + split("assets/images/guide/" + LG + "ch17-invite.jpg", "הזמנת אנשים לסביבת העבודה", [
        ("People", "בהגדרות נכנסים ל-People (אנשים)"),
        ("Invite members", "לוחצים להזמנה"),
        ("Email", "המייל של האדם"),
        ("Role", "התפריט שבו בוחרים תפקיד: Admin, Editor או Viewer"),
        ("Invite", "שולחים. מתאים למעצב או למתכנת שעובד איתכם על כל הפרויקטים")]))
    + lg_sec("משתפים פרויקט אחד", split("assets/images/guide/" + LG + "ch17-share.jpg", "חלון השיתוף של פרויקט", [
        ("Share", "לוחצים Share בתוך הפרויקט"),
        ("Add people", "כותבים את המייל של האדם. הוא יקבל גישה רק לפרויקט הזה"),
        ("Create invite link", "יוצר קישור הזמנה לפרויקט. כל מי שמקבל את הקישור יכול להצטרף, ולכן שולחים אותו רק למי שצריך")])
      + split("assets/images/guide/" + LG + "ch17-roles.jpg", "בחירת תפקיד בשיתוף פרויקט", [
        ("התפקיד", "בוחרים Admin, Editor או Viewer"),
        ("Invite", "שולחים את ההזמנה. יש שם גם קישור הזמנה, אבל כל מי שמקבל אותו יכול להצטרף, ולכן עדיף להזמין לפי מייל")]))
    + lg_sec("מעבירים פרויקט ללקוח", vc_list([
        ("לפני הכל", "הלקוח פותח חשבון ב-Lovable. את ההזמנה הוא שולח מהחשבון שלו, ואת ההעברה אתם עושים מהחשבון שלכם"),
    ]) + split("assets/images/guide/" + LG + "ch17-cpeople.jpg", "הלקוח נכנס לאנשים בסביבת העבודה שלו", [
        ("People", "הלקוח נכנס להגדרות של סביבת העבודה שלו ולוחץ People (אנשים)"),
        ("Invite members", "לוחץ להזמין אדם חדש")])
      + split("assets/images/guide/" + LG + "ch17-cinvite.jpg", "הלקוח מזמין את בונה האתר במייל", [
        ("Email", "הלקוח כותב כאן את המייל שלכם, של מי שבנה את האתר"),
        ("Role", "בוחר Admin (מנהל), כדי שתוכלו להעביר אליו את הפרויקט"),
        ("Invite", "שולח לכם את ההזמנה")])
      + split("assets/images/guide/" + LG + "ch17-joined.jpg", "אישור ההזמנה לסביבת העבודה של הלקוח", [
        ("מאשרים את ההזמנה", "מגיע אליכם מייל מ-Lovable. לוחצים בו על הכפתור ומאשרים. עכשיו סביבת העבודה של הלקוח מופיעה אצלכם בתפריט למעלה"),
        ("הצטרפתם", "מופיעה הודעה שעברתם לסביבת העבודה של הלקוח")])
      + split("assets/images/guide/" + LG + "ch17-psettings.jpg", "הגדרות הפרויקט ב-Lovable", [
        ("Project settings", "חוזרים לסביבת העבודה שלכם, פותחים את הפרויקט ונכנסים להגדרות הפרויקט"),
        ("סביבת העבודה הנוכחית", "כאן רואים איפה הפרויקט נמצא עכשיו: אצלכם")])
      + vc_list([
        ("Transfer (העברת הפרויקט)", "גוללים לתחתית ההגדרות ולוחצים Transfer. בוחרים את סביבת העבודה של הלקוח ומאשרים. עכשיו הפרויקט יושב אצל הלקוח"),
        ("Transfer ownership (העברת הבעלות)", "באותו מקום לוחצים Transfer ownership, בוחרים את הלקוח ומאשרים. עכשיו הלקוח הוא הבעלים של הפרויקט"),
        ("למה שתי העברות", "הראשונה מעבירה את הפרויקט למקום של הלקוח, והשנייה הופכת את הלקוח לבעלים שלו"),
    ])
      + split("assets/images/guide/" + LG + "ch17-done.jpg", "ההודעה שהבעלות הועברה", [
        ("הבעלות הועברה", "מופיעה הודעה למטה. מעכשיו הפרויקט של הלקוח, ואתם נשארים בסביבת העבודה שלו כדי להמשיך לעבוד עליו")]))
    + tip("כל פרויקט ללקוח בונים בסביבת עבודה נפרדת, ומעבירים אותו בסוף. כך הפרויקטים של לקוחות שונים לא מתערבבים."),
    extra=lg_video(18, "צפו בשיעור מהקורס"),
)


build_lg_chapter(
    18, "מעבירים את האתר מ-Lovable לשרת אחר. כך האתר נשאר באוויר גם אם תפסיקו לשלם ל-Lovable.",
    [("למה", "האתר באמת שלכם, ולא תלוי בחברה אחת"),
     ("GitHub", "אתר שבו שומרים קוד. Lovable שומר שם עותק של כל הקוד של האתר, ומשם השרת החדש לוקח אותו"),
     ("4CODE", "חברה ישראלית עם שרתים בארץ ותמיכה בעברית, שמעלה את האתר לאוויר מתוך GitHub")],
    "בפרק הבא מחברים כתובת משלכם לאתר",
    flow=lg_sec("שלב 1: מחברים GitHub", split("assets/images/guide/" + LG + "ch18-git.jpg", "חיבור GitHub ב-Lovable", [
        ("Git", "ב-Lovable פותחים את התפריט More, ובהגדרות לוחצים Git"),
        ("GitHub", "לוחצים ומחברים חשבון GitHub. אם אין לכם, נרשמים בחינם. מעכשיו Lovable שומר שם את הקוד")]))
    + lg_sec("שלב 2: פותחים חשבון ב-4CODE", split("assets/images/guide/" + LG + "ch18-4code.jpg", "האתר של 4CODE", [
        ("מעלים לאוויר", "נכנסים ל-⟦go:4code.co.il⟧, לוחצים ונרשמים. הפרויקט הראשון בחינם, ויש חבילת פרו עם גיבויים ותמיכה")]))
    + lg_sec("שלב 3: מביאים את הפרויקט", split("assets/images/guide/" + LG + "ch18-github.jpg", "ייבוא פרויקט מ-GitHub ב-4CODE", [
        ("GitHub", "בפרויקט חדש בוחרים GitHub"),
        ("חיבור GitHub", "מחברים את החשבון, ובוחרים את הפרויקט מהרשימה")])
      + split("assets/images/guide/" + LG + "ch23-4code.jpg", "פריסת אתר ב-4CODE", [
        ("הפרויקט מ-GitHub", "4CODE כבר מילא את כל הפרטים לבד. לא משנים שום הגדרה"),
        ("פריסה", "לוחצים, ותוך דקה-שתיים האתר באוויר")]))
    + lg_sec("שלב 4: האתר באוויר", split("assets/images/guide/" + LG + "ch18-live.jpg", "האתר עלה ב-4CODE", [
        ("הכתובת הזמנית", "4CODE נותן לאתר כתובת זמנית. בפרק הבא מחברים כתובת משלכם, ואז אפשר לבטל את המנוי ל-Lovable"),
        ("פעיל", "הסימן הירוק אומר שהאתר עובד")])),
    extra=lg_video(19, "צפו בשיעור מהקורס"),
)


# =====================================================================
# מאמרים
# =====================================================================
import html as _html

ARTICLES = []  # (קובץ, כותרת, תקציר, דקות קריאה)

ARTICLE_JS = '''<script>
document.querySelectorAll('[data-copy-from]').forEach(function (b) {
    b.addEventListener('click', function () {
        navigator.clipboard.writeText(document.getElementById(b.dataset.copyFrom).textContent);
        b.textContent = 'הועתק ✓';
        setTimeout(function () { b.textContent = 'העתקה'; }, 2000);
    });
});
document.addEventListener('click', function (e) {
    var img = e.target.closest ? e.target.closest('.fshot img') : null;
    if (!img) return;
    var o = document.createElement('div'); o.className = 'lightbox';
    o.innerHTML = '<img src="' + img.src + '" alt="">'; o.onclick = function () { o.remove(); };
    document.body.appendChild(o);
});
</script>'''


def steps(items):
    """שלבים ממוספרים בלי צילומי מסך. כל שלב: כותרת + פסקאות."""
    out = []
    for i, (title, paras, *img) in enumerate(items, 1):
        body = "".join(f"<p>{x}</p>" for x in paras)
        shot = f'<div class="fshot"><img src="assets/images/guide/{img[0]}" alt="{title}" loading="lazy"></div>' if img else ""
        out.append(f'<li class="fstep"><div class="ftext"><span class="tile">{i}</span><div><h3>{title}</h3>{body}</div></div>{shot}</li>')
    return f'<ol class="flow">{"".join(out)}</ol>'


def table(head, rows):
    """טבלת השוואה. עטופה בקופסה שגוללת לצדדים אם היא רחבה מהמסך."""
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def faq_html(items):
    """שאלות נפוצות. seo_build.py הופך אותן אוטומטית לנתונים מובנים (FAQPage)."""
    return '<div class="faq">' + "".join(
        f'<details class="card"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


def duo(items):
    """כרטיסי השוואה זה לצד זה. כל פריט: (תגית, כותרת, משפט)."""
    return '<div class="duo">' + "".join(
        f'<div class="duo-c{" hl" if i else ""}"><span class="duo-tag">{t}</span><h3>{h}</h3><p>{x}</p></div>'
        for i, (t, h, x) in enumerate(items)) + '</div>'


def plans(items):
    """כרטיסי מחיר. כל פריט: (שם, מחיר, הערה, האם כלול)."""
    return '<div class="plans">' + "".join(
        f'<div class="plan{" yes" if ok else ""}"><b>{n}</b><strong>{pr}</strong><small>{note}</small><span class="plan-ok">{"קלוד קוד כלול ✓" if ok else "בלי קלוד קוד"}</span></div>'
        for n, pr, note, ok in items) + '</div>'


ILL_BUILD = """<div class="ill" aria-hidden="true">
    <div class="ill-msg"><small>אתם כותבים:</small><span>תבנה לי אתר לנגרייה שלי, עם תמונות של עבודות וטופס יצירת קשר</span></div>
    <div class="ill-go"><i></i>קלוד קוד בונה<i></i></div>
    <div class="ill-site">
        <div class="ill-bar"><span></span><span></span><span></span><em>nagariya.co.il</em></div>
        <div class="ill-top"><b>נגרות יוסי</b><span>רהיטים בהזמנה אישית</span><em>צרו קשר</em></div>
        <div class="ill-gal"><i></i><i></i><i></i></div>
        <div class="ill-form"><i></i><i></i><em>שליחה</em></div>
    </div>
</div>"""

ILL_BACKUP = """<div class="ill ill-bk" aria-hidden="true">
    <div class="bk-box gh"><b>GitHub</b><span>אתר הנגרייה</span><span>יומן תורים</span><span>חנות</span></div>
    <div class="bk-go"><i></i><em>כל לילה ב-3:00</em><i></i></div>
    <div class="bk-box dr"><b>Google Drive</b><span>אתר-הנגרייה.zip</span><span>יומן-תורים.zip</span><span>חנות.zip</span></div>
</div>"""


ILL_PRICE = """<div class="ill ill-pr" aria-hidden="true">
    <div class="pr-bill">
        <small>החשבון החודשי שלכם</small>
        <div class="pr-row"><span>מנוי Claude Pro</span><b>20$</b></div>
        <div class="pr-row"><span>קלוד קוד</span><b class="ok">כלול ✓</b></div>
        <div class="pr-row"><span>הקורס של Free AI</span><b class="ok">0$</b></div>
        <div class="pr-sum"><span>סה״כ לחודש</span><strong>20$</strong></div>
    </div>
    <div class="pr-tags"><span>Free · בלי קלוד קוד</span><span class="hl">Pro · 20$</span><span>Max · 100$</span><span>Ultra · 200$</span></div>
</div>"""


ILL_VIBE = """<div class="ill ill-vb" aria-hidden="true">
    <div class="ill-msg"><small>אתם אומרים:</small><span class="vb-t1">תבנה לי דף לסטודיו פילאטיס, עם מערכת שעות וכפתור הרשמה</span></div>
    <div class="ill-site vb-site">
        <div class="ill-bar"><span></span><span></span><span></span><em>pilates-noa.co.il</em></div>
        <div class="ill-top"><b>הסטודיו של נועה</b><span>פילאטיס בקבוצות קטנות</span><em class="vb-cta">להרשמה</em></div>
        <div class="vb-week"><i>א׳ 08:00</i><i>ג׳ 19:00</i><i>ה׳ 18:30</i></div>
    </div>
    <div class="vb-fix"><span>תעשה את כפתור ההרשמה גדול יותר</span><b>עודכן ✓</b></div>
</div>"""


ILL_SKILLS = """<div class="ill ill-sk" aria-hidden="true">
    <div class="sk-panel">
        <div class="sk-h"><b>סקילים</b><span>מופעלים אצלכם</span></div>
        <div class="sk-row"><em>XLSX</em><span>Excel<small>טבלאות וגרפים</small></span><i class="sk-sw on"></i></div>
        <div class="sk-row"><em>DOCX</em><span>Word<small>מסמכים וחוזים</small></span><i class="sk-sw on"></i></div>
        <div class="sk-row sk-new"><em>ZIP</em><span>בדיקת אבטחה לאתר<small>הורד מ-Free AI</small></span><i class="sk-sw"></i></div>
    </div>
    <div class="ill-msg"><small>אתם כותבים:</small><span>תכין לי טבלת הוצאות לחודש, עם גרף</span></div>
    <div class="vb-fix sk-use"><span>קלוד בחר לבד בסקיל Excel</span><b>expenses.xlsx ✓</b></div>
</div>"""


ILL_CLAUDE = """<div class="ill ill-cl" aria-hidden="true">
    <div class="cl-chat">
        <div class="ill-bar"><span></span><span></span><span></span><em>claude.ai</em></div>
        <div class="cl-me">תכתוב הודעה מנומסת לבעל הדירה שהמזגן התקלקל</div>
        <div class="cl-ans"><b>קלוד</b><p>היי יוסי, רציתי לעדכן שהמזגן בסלון הפסיק לקרר מאתמול. מתי נוח לך לשלוח טכנאי?</p></div>
    </div>
    <div class="cl-dev"><span>בדפדפן</span><span>במחשב</span><span>בטלפון</span></div>
</div>"""


ILL_PROMPT = """<div class="ill ill-pm" aria-hidden="true">
    <div class="pm-weak"><small>במקום:</small><s>תכתוב פוסט</s></div>
    <div class="pm-card">
        <small>כותבים:</small>
        <p><em>מי אני</em>יש לי מאפייה קטנה ברחובות</p>
        <p><em>מה צריך</em>פוסט לפייסבוק על חלות לשישי</p>
        <p><em>בשביל מי</em>לקוחות קבועים מהשכונה</p>
        <p><em>איך</em>3 שורות, חם, בלי סימני קריאה</p>
    </div>
    <div class="vb-fix pm-done"><span>קלוד כתב פוסט שאפשר לפרסם</span><b>מוכן ✓</b></div>
</div>"""


ILL_VS = """<div class="ill ill-vs" aria-hidden="true">
    <div class="ill-msg"><small>אותה בקשה לשלושה כלים:</small><span>תבנה לי דף לחנות הפרחים שלי</span></div>
    <div class="vs-row">
        <div class="vs-c vs-hl"><b>קלוד קוד</b><small>כותבים בעברית</small><p class="vs-say">בניתי דף עם תמונות ומחירים. רוצה לראות?</p><em>הדף מוכן ✓</em></div>
        <div class="vs-c"><b>קרסר</b><small>עורך קוד</small><p class="vs-code"><i></i><i></i><i></i><i></i></p><em>קוד על המסך</em></div>
        <div class="vs-c"><b>קודקס</b><small>של OpenAI</small><p class="vs-code"><i></i><i></i><i></i></p><em>קוד על המסך</em></div>
    </div>
</div>"""


ILL_FIX = """<div class="ill ill-fx" aria-hidden="true">
    <div class="fx-err"><small>ההודעה במסך:</small><span dir="ltr">You've hit your session limit · resets 3:45pm</span></div>
    <div class="fx-mean"><em>מה זה אומר</em><span>נגמרה המכסה של 5 השעות. שום דבר לא התקלקל</span></div>
    <div class="vb-fix fx-do"><span>ב-15:45 ממשיכים מאותה נקודה</span><b>עובד שוב ✓</b></div>
</div>"""


ILL_MCP = """<div class="ill ill-mc" aria-hidden="true">
    <div class="ill-msg"><small>אתם כותבים לקלוד:</small><span>מה יש לי מחר ביומן? ותענה לדנה שאני מאשר</span></div>
    <div class="mc-hub">
        <div class="mc-core"><b>קלוד</b><small>שקע אחד</small></div>
        <div class="mc-list">
            <div class="mc-row"><em>MCP</em><span>Google Calendar</span><small>קרא 3 פגישות</small></div>
            <div class="mc-row"><em>MCP</em><span>Gmail</span><small>כתב טיוטה לדנה</small></div>
            <div class="mc-row"><em>MCP</em><span>Notion</span><small>מחובר</small></div>
        </div>
    </div>
    <div class="vb-fix mc-do"><span>מחר: 3 פגישות. הטיוטה לדנה מחכה לכם</span><b>מוכן ✓</b></div>
</div>"""

ILL_LIVE = """<div class="ill ill-lv" aria-hidden="true">
    <div class="ill-msg"><small>אתם כותבים לקלוד קוד:</small><span>תעלה את האתר של הנגרייה לאוויר</span></div>
    <div class="lv-log">
        <div class="lv-row"><em>1</em><span>שמרתי את הקבצים ב-GitHub</span><b>✓</b></div>
        <div class="lv-row"><em>2</em><span>העליתי את האתר לשרת</span><b>✓</b></div>
        <div class="lv-row"><em>3</em><span>בדקתי שהאתר נפתח</span><b>✓</b></div>
    </div>
    <div class="vb-fix lv-do"><span>האתר באוויר: <bdi dir="ltr">nagariya-dani.co.il</bdi></span><b>פועל ✓</b></div>
</div>"""

ILL_COWORK = """<div class="ill ill-cw" aria-hidden="true">
    <div class="cw-pair">
        <div class="cw-card"><b>קלוד קוד</b><small>בונה</small>
            <div class="cw-row"><span>אתר לנגרייה</span><em>✓</em></div>
            <div class="cw-row"><span>טופס יצירת קשר</span><em>✓</em></div>
        </div>
        <div class="cw-card"><b>Cowork</b><small>מסדר</small>
            <div class="cw-row"><span>טבלת הוצאות</span><em>✓</em></div>
            <div class="cw-row"><span>מצגת לפגישה</span><em>✓</em></div>
        </div>
    </div>
    <div class="vb-fix cw-do"><span>אותו מנוי, אותה אפליקציה</span><b>Pro ומעלה</b></div>
</div>"""

ILL_EXAMPLES = """<div class="ill ill-ex" aria-hidden="true">
    <div class="ill-msg"><small>אתם כותבים לקלוד קוד:</small><span>תבנה לי מחשבון הצעת מחיר לפרגולות</span></div>
    <div class="ex-grid">
        <div class="ex-card"><b>אתר לנגרייה</b><i class="ex-pic"></i><i class="ex-ln"></i><i class="ex-ln s"></i></div>
        <div class="ex-card"><b>יומן תורים</b><div class="ex-cal"><i></i><i class="on"></i><i></i><i></i><i class="on"></i><i></i></div></div>
        <div class="ex-card"><b>מחשבון מחיר</b><div class="ex-calc"><span>4 מטר</span><strong>₪6,800</strong></div></div>
        <div class="ex-card"><b>תקציב משפחתי</b><div class="ex-bars"><i style="height:40%"></i><i style="height:75%"></i><i style="height:55%"></i><i style="height:90%"></i></div></div>
    </div>
    <div class="vb-fix ex-do"><span>10 רעיונות, בלי שורת קוד אחת</span><b>בעברית ✓</b></div>
</div>"""

ILL_TIPS = """<div class="ill ill-tp" aria-hidden="true">
    <div class="ill-msg"><small>אתם כותבים:</small><span>בעמוד הבית, תגדיל את הכותרת ותשנה את הכפתור לכתום</span></div>
    <div class="tp-list">
        <div class="tp-row"><code>Esc</code><span>עוצר אותו באמצע</span></div>
        <div class="tp-row"><code>/rewind</code><span>מחזיר אחורה</span></div>
        <div class="tp-row"><code>/clear</code><span>מתחילים נקי</span></div>
        <div class="tp-row"><code>Shift+Tab</code><span>קודם תוכנית, אחר כך בנייה</span></div>
    </div>
    <div class="vb-fix tp-do"><span>8 טיפים לעבודה רגועה</span><b>בלי לבזבז מנוי ✓</b></div>
</div>"""

ILL_WHISPER = """<div class="ill ill-wh" aria-hidden="true">
    <div class="wh-file"><span class="wh-play">▶</span><div class="wh-wave"><i style="height:30%"></i><i style="height:55%"></i><i style="height:80%"></i><i style="height:45%"></i><i style="height:95%"></i><i style="height:60%"></i><i style="height:35%"></i><i style="height:70%"></i><i style="height:90%"></i><i style="height:50%"></i><i style="height:25%"></i><i style="height:65%"></i><i style="height:85%"></i><i style="height:40%"></i><i style="height:75%"></i><i style="height:55%"></i><i style="height:30%"></i><i style="height:60%"></i><i style="height:45%"></i><i style="height:20%"></i></div><b>שיחה עם לקוח.m4a</b></div>
    <div class="wh-lines">
        <div class="wh-row"><code>00:02</code><span>היי, רציתי לשאול על הצעת המחיר</span></div>
        <div class="wh-row"><code>00:07</code><span>בטח, שלחתי לך אתמול במייל</span></div>
        <div class="wh-row"><code>00:11</code><span>ראיתי. אפשר להוריד קצת?</span></div>
    </div>
    <div class="vb-fix wh-do"><span>Whisper, בחינם על המחשב</span><b>תומך בעברית ✓</b></div>
</div>"""

ILL_BASE44 = """<div class="ill ill-b4" aria-hidden="true">
    <div class="b4-pair">
        <div class="b4-card"><b>Base44</b><small>בונה באתר שלהם</small>
            <div class="b4-row"><span>צ'אט בדפדפן</span><em>✓</em></div>
            <div class="b4-row"><span>אירוח כלול</span><em>✓</em></div>
        </div>
        <div class="b4-card"><b>קלוד קוד</b><small>בונה אצלכם</small>
            <div class="b4-row"><span>קבצים שלכם</span><em>✓</em></div>
            <div class="b4-row"><span>אתם לוקחים איתכם</span><em>✓</em></div>
        </div>
    </div>
    <div class="vb-fix b4-do"><span>שניהם בונים מבקשה בעברית</span><b>ההבדל: של מי הבית</b></div>
</div>"""

ILL_ONLINE = """<div class="ill ill-on" aria-hidden="true">
    <div class="on-bar"><i></i><i></i><i></i><code>claude.ai/code</code></div>
    <div class="on-rows">
        <div class="on-row"><b>1</b><span>כותבים מה רוצים לשנות</span></div>
        <div class="on-row"><b>2</b><span>קלוד עובד על מחשב שלו, בענן</span></div>
        <div class="on-row"><b>3</b><span>חוזרים ומוצאים שינויים מוכנים</span></div>
    </div>
    <div class="vb-fix on-do"><span>אפשר לסגור את הלשונית</span><b>הוא ממשיך לעבוד ✓</b></div>
</div>"""

ILL_CLAUDEMD = """<div class="ill ill-cm" aria-hidden="true">
    <div class="cm-file"><div class="cm-name"><code>CLAUDE.md</code><small>פתק שנשאר בתיקייה</small></div>
        <ol><li>הצבעים באתר: חום וירוק</li><li>כל הטקסטים בעברית</li><li>לשאול אותי לפני שמוחקים קובץ</li></ol></div>
    <div class="ill-go"><i></i>קלוד קורא בתחילת כל שיחה<i></i></div>
    <div class="cm-pair">
        <div class="cm-day"><small>אתמול</small><span>חום וירוק</span></div>
        <div class="cm-day"><small>היום</small><span>חום וירוק, בלי שאמרתם</span></div>
    </div>
    <div class="vb-fix cm-do"><span>הוא כבר יודע</span><b>בלי להסביר שוב ✓</b></div>
</div>"""

ILL_HOOKS = """<div class="ill ill-hk" aria-hidden="true">
    <div class="hk-flow">
        <div class="hk-step"><small>קלוד מתכנן לערוך</small><span>.env</span></div>
        <div class="hk-gate"><code>hook</code><span>בודק לפני</span></div>
        <div class="hk-step hk-no"><small>התוצאה</small><span>נחסם ✕</span></div>
    </div>
    <div class="hk-note"><code>Notification</code><span>קלוד מחכה לכם: קופצת התראה</span></div>
    <div class="vb-fix hk-do"><span>כלל שמתקיים תמיד</span><b>לא תלוי במצב רוח של המודל ✓</b></div>
</div>"""

ILL_VSCHAT = """<div class="ill ill-vc" aria-hidden="true">
    <div class="vc-pair">
        <div class="vc-box"><small>צ'אט</small><span>עונה לכם</span><em>"איך כותבים מייל?"</em></div>
        <div class="vc-box vc-hl"><small>Code</small><span>עושה בשבילכם</span><em>"תבנה לי דף"</em></div>
    </div>
    <div class="vc-folder"><code>תיקייה במחשב</code><span>קלוד קוד עובד בתוכה ומשנה קבצים</span></div>
    <div class="vc-pair vc-do"><div class="vb-fix"><span>אותו חשבון</span><b>אותו קלוד ✓</b></div></div>
</div>"""

ILL_CLEAR = """<div class="ill ill-cc" aria-hidden="true">
    <div class="cc-bar"><small>השיחה מלאה</small><div class="cc-fill"><i></i></div><span>85%</span></div>
    <div class="cc-pair">
        <div class="cc-box"><code>/clear</code><span>דף חלק</span><em>משימה חדשה</em></div>
        <div class="cc-box cc-hl"><code>/compact</code><span>תקציר</span><em>ממשיכים באותה משימה</em></div>
    </div>
    <div class="vb-fix cc-do"><span>CLAUDE.md נשאר בשני המקרים</span><b>הפתק לא נמחק ✓</b></div>
</div>"""

ILL_SUB = """<div class="ill ill-sa" aria-hidden="true">
    <div class="sa-main"><small>השיחה שלכם</small><span>"תבדוק את כל האתר"</span></div>
    <div class="sa-row">
        <div class="sa-box"><code>Explore</code><em>קורא קבצים</em></div>
        <div class="sa-box sa-hl"><b class="sa-he">הסוכן שלכם</b><em>חלון נפרד</em></div>
        <div class="sa-box"><code>Plan</code><em>מתכנן</em></div>
    </div>
    <div class="vb-fix sa-do"><span>חוזר אליכם רק</span><b>סיכום קצר ✓</b></div>
</div>"""

ILL_INIT = """<div class="ill ill-in" aria-hidden="true">
    <div class="in-cmd"><code>/init</code><span>קלוד קוד קורא את הפרויקט</span></div>
    <div class="in-file">
        <small>CLAUDE.md</small>
        <div class="in-line"><b>בנייה</b><em>איך מריצים את האתר</em></div>
        <div class="in-line"><b>בדיקות</b><em>איך בודקים שהכל עובד</em></div>
        <div class="in-line"><b>כללים</b><em>איך כותבים אצלכם</em></div>
    </div>
    <div class="vb-fix in-do"><span>עכשיו נשאר לתקן ידנית</span><b>טיוטה, לא סופי ✓</b></div>
</div>"""

ILL_CTX = """<div class="ill ill-cx" aria-hidden="true">
    <div class="cx-bar"><small>חלון ההקשר</small>
        <div class="cx-track"><i class="cx-a">הוראות</i><i class="cx-b">קבצים</i><i class="cx-c">השיחה</i><i class="cx-d"></i></div>
        <div class="cx-leg"><span>מקום פנוי</span><code>/context</code></div>
    </div>
    <div class="cx-cmd"><code>/compact</code><span>מכווץ לסיכום, ומפנה מקום</span></div>
    <div class="vb-fix cx-do"><span>השולחן לא מתמלא</span><b>המשימה ממשיכה ✓</b></div>
</div>"""

ILL_RTL = """<div class="ill ill-rt" aria-hidden="true">
    <div class="rt-pair">
        <div class="rt-win rt-bad"><small>לפני</small><div class="rt-app"><div class="rt-main"><i></i><i></i><i></i></div><div class="rt-side"><i></i><i></i><i></i></div></div></div>
        <div class="rt-win rt-ok"><small>אחרי</small><div class="rt-app"><div class="rt-side"><i></i><i></i><i></i></div><div class="rt-main"><i></i><i></i><i></i></div></div></div>
    </div>
    <div class="rt-mid"><span>קיצור דרך עם</span><code>--lang=en-US</code></div>
    <div class="vb-fix rt-do"><span>שפת Windows לא משתנה</span><b>הסיידבר חזר שמאלה ✓</b></div>
</div>"""

ILL_AGENT = """<div class="ill ill-ag" aria-hidden="true">
    <div class="ag-goal"><small>המטרה שלכם</small><span>"תארגן לי את הקבצים בתיקייה"</span></div>
    <div class="ag-loop">
        <div class="ag-step"><b>1</b><em>מתכנן</em></div>
        <div class="ag-step"><b>2</b><em>פותח קבצים</em></div>
        <div class="ag-step"><b>3</b><em>בודק מה יצא</em></div>
    </div>
    <div class="vb-fix ag-do"><span>הוא מחליט לבד על הצעדים</span><b>זה סוכן ✓</b></div>
</div>"""

ILL_GSC = """<div class="ill ill-gs" aria-hidden="true">
    <div class="gs-url"><small>הכתובת שלכם</small><span>bob.co.il</span></div>
    <div class="gs-list">
        <div class="gs-row"><b>1</b><em>מאמתים שהאתר שלכם</em></div>
        <div class="gs-row"><b>2</b><em>שולחים מפת אתר</em></div>
        <div class="gs-row"><b>3</b><em>מבקשים אינדוקס</em></div>
    </div>
    <div class="vb-fix gs-do"><span>גוגל קרא את העמוד</span><b>באינדקס ✓</b></div>
</div>"""

ILL_VS = """<div class="ill ill-vs" aria-hidden="true">
    <div class="vs-q"><small>השאלה שלכם</small><span>"תסכם לי את המסמך הזה"</span></div>
    <div class="vs-pair">
        <div class="vs-box"><b>קלוד</b><em>תשובה א</em><i></i><i></i></div>
        <div class="vs-box"><b>ChatGPT</b><em>תשובה ב</em><i></i><i></i></div>
    </div>
    <div class="vb-fix vs-do"><span>מנסים את אותה בקשה בשניהם</span><b>בוחרים מה שמתאים לכם ✓</b></div>
</div>"""

_ART_PENDING = []  # המאמרים נכתבים רק אחרי שכולם ידועים, בשביל "עוד מאמרים"


def build_article(name, title, desc, mins, body, seo_title=None, lead="", visual="", date=""):
    """מאמר: חלק פתיחה גרפי (כמו בדף הבית), ואחריו כל <h2> הופך למקטע ממוספר משלו, עם תוכן עניינים צדדי."""
    ARTICLES.append((name, title, desc, mins))
    import home2
    if date: home2.ARTICLE_DATES[name] = date
    _ART_PENDING.append((name, title, desc, mins, body, seo_title, lead, visual, date))


# קווי החוטים בפס הסיום (כמו בפס "קורס קלוד קוד, בחינם ובעברית" בדף הבית)
_CTA_LINES = "".join(
    f'<path d="M{-40 + i * 9} 300 C {120 + i * 14} {210 - i * 6}, {200 + i * 10} {60 + i * 4}, {460 + i * 6} {-20 + i * 3}" stroke="{c}" />'
    for i, c in enumerate(["#D97757", "#E6BB35", "#D43B2D", "#D97757", "#E6BB35", "#C2603F", "#D97757", "#E6BB35", "#D43B2D", "#D97757"]))

ARTICLE2_JS = '''<script>
(function () {
    var bar = document.querySelector('.a2-progress i'), body = document.querySelector('.a2-body');
    var links = [].slice.call(document.querySelectorAll('.a2-toc a[href^="#"]'));
    function onScroll() {
        if (body && bar) {
            var r = body.getBoundingClientRect(), h = r.height - innerHeight * .6;
            bar.style.transform = 'scaleX(' + Math.min(1, Math.max(0, -r.top / (h > 0 ? h : 1))) + ')';
        }
        var cur = null;
        links.forEach(function (a) { var s = document.querySelector(a.getAttribute('href')); if (s && s.getBoundingClientRect().top < innerHeight * .35) cur = a; });
        links.forEach(function (a) { a.classList.toggle('on', a === cur); });
    }
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
    document.querySelectorAll('.a2-sh-copy').forEach(function (b) {
        b.addEventListener('click', function () {
            navigator.clipboard.writeText(b.dataset.url); b.classList.add('done');
            setTimeout(function () { b.classList.remove('done'); }, 1800);
        });
    });
    // שאלות נפוצות: נפתחות ונסגרות בתנועה רכה (גובה + שקיפות), במקום קפיצה
    var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    document.querySelectorAll('.a2 .faq details').forEach(function (d) {
        var sum = d.querySelector('summary'), busy = null;
        sum.addEventListener('click', function (e) {
            if (calm || !d.animate) return;
            e.preventDefault();
            if (busy) busy.cancel();
            var from = d.offsetHeight, opening = !d.open;
            if (opening) d.open = true;
            var to = opening ? d.scrollHeight : sum.offsetHeight + 1;
            var ans = d.querySelector('p');
            if (ans) ans.animate(opening ? [{ opacity: 0, transform: 'translateY(-6px)' }, { opacity: 1, transform: 'none' }]
                                         : [{ opacity: 1 }, { opacity: 0 }], { duration: opening ? 420 : 200, easing: 'cubic-bezier(.16,1,.3,1)' });
            d.style.overflow = 'hidden';
            busy = d.animate([{ height: from + 'px' }, { height: to + 'px' }], { duration: opening ? 420 : 320, easing: 'cubic-bezier(.16,1,.3,1)' });
            busy.onfinish = function () { if (!opening) d.open = false; d.style.overflow = ''; busy = null; };
        });
    });
    document.querySelectorAll('.a2-mtoc a').forEach(function (a) { a.addEventListener('click', function () { a.closest('details').open = false; }); });
})();
</script>'''


_SHARE_ICONS = {
    "whatsapp": '<path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.08-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.31l-.34-.2-3.56.93.95-3.47-.22-.36a9.4 9.4 0 0 1-1.44-5.02c0-5.2 4.23-9.43 9.44-9.43a9.4 9.4 0 0 1 9.43 9.44c0 5.2-4.24 9.43-9.45 9.43m8.03-17.46A11.3 11.3 0 0 0 12.05.72C5.79.72.7 5.8.7 12.06c0 2 .52 3.95 1.52 5.67L.6 23.6l6.02-1.58a11.3 11.3 0 0 0 5.42 1.38h.01c6.26 0 11.35-5.09 11.35-11.34 0-3.03-1.18-5.88-3.32-8.02"/>',
    "facebook": '<path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.5h-2.8V24C19.62 23.1 24 18.1 24 12.07"/>',
    "x": '<path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.58-6.63 7.58H.48l8.6-9.83L0 1.15h7.59l5.24 6.93zm-1.29 19.5h2.04L6.48 3.24H4.3z"/>',
    "linkedin": '<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13M7.12 20.45H3.56V9h3.56zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0"/>',
    "telegram": '<path d="M11.94 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0zm4.96 7.22c.1 0 .32.02.46.14.12.1.15.23.17.33.01.06.03.24.02.38-.18 1.9-.96 6.5-1.36 8.63-.17.9-.5 1.2-.82 1.23-.7.06-1.23-.46-1.9-.9-1.06-.7-1.65-1.13-2.68-1.8-1.19-.79-.42-1.22.26-1.92.18-.19 3.25-2.98 3.31-3.23.01-.03.01-.15-.06-.21-.07-.06-.17-.04-.25-.02-.1.02-1.79 1.14-5.06 3.35-.48.33-.91.49-1.3.48-.43-.01-1.25-.24-1.86-.44-.75-.24-1.35-.37-1.3-.79.03-.22.33-.44.89-.66 3.5-1.52 5.83-2.53 6.99-3.01 3.33-1.39 4.02-1.63 4.47-1.64"/>',
    "mail": '<path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M3 5h18v14H3zM3 6l9 7 9-7"/>',
    "copy": '<path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M9 9h11v11H9zM5 15H4V4h11v1"/>',
}


def _share(name, title):
    from urllib.parse import quote
    url = "https://free-ai.co.il/" + name.removesuffix(".html")
    u, t = quote(url, safe=""), quote(title, safe="")
    links = [
        ("whatsapp", "וואטסאפ", f"https://wa.me/?text={t}%20{u}"),
        ("facebook", "פייסבוק", f"https://www.facebook.com/sharer/sharer.php?u={u}"),
        ("x", "X", f"https://twitter.com/intent/tweet?url={u}&text={t}"),
        ("linkedin", "לינקדאין", f"https://www.linkedin.com/sharing/share-offsite/?url={u}"),
        ("telegram", "טלגרם", f"https://t.me/share/url?url={u}&text={t}"),
        ("mail", "מייל", f"mailto:?subject={t}&body={u}"),
    ]
    ico = lambda k: f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{_SHARE_ICONS[k]}</svg>'
    out = "".join(f'<a class="a2-sh a2-sh-{k}" href="{h}" target="_blank" rel="noopener" aria-label="שיתוף ב{lab}" title="{lab}">{ico(k)}</a>' for k, lab, h in links)
    out += f'<button type="button" class="a2-sh a2-sh-copy" data-url="{url}" aria-label="העתקת הקישור" title="העתקת הקישור">{ico("copy")}</button>'
    return f'<div class="a2-card a2-share"><b>שתפו את המאמר</b><div class="a2-sh-row">{out}</div></div>'


# ניסוי: כותרות במשקל הכי עבה, וטקסט משני קטן ב-1px ובמשקל 200 (site/assets/css/m2-inner.css, .a2-exp)
_ART_EXP = {"article-what-is-claude-code.html"}


def _write_article(name, title, desc, mins, body, seo_title, lead, visual, date):
    import home2
    chunks = [c.strip() for c in re.split(r'(?=<h2>)', body) if c.strip()]
    secs, toc = [], []
    for k, c in enumerate(chunks, 1):
        m = re.match(r'<h2>(.*?)</h2>', c, re.S)
        sid = f"s{k}"
        if m:
            h = re.sub(r'<[^>]+>', '', m.group(1)).strip()
            c = c.replace(m.group(0), f'<div class="a2-head"><span class="a2-num">{k:02d}</span><h2>{m.group(1)}</h2></div>', 1)
            toc.append(f'<li><a href="#{sid}"><span>{k}</span>{h}</a></li>')
        c = re.sub(r'(<div class="note-box"><b>[^<]*?):</b>', r'\1</b>', c)
        secs.append(f'<section class="a2-sec" id="{sid}">{c}</section>')
    toc_ol = f'<ol>{"".join(toc)}</ol>'
    others = [(i, n, t, mn) for i, (n, t, d, mn) in enumerate(ARTICLES) if n != name][:4]
    side_more = band = ""
    if others:
        side_more = '<div class="a2-card a2-smore"><b>מאמרים נוספים</b><ul>' + "".join(
            f'<li><a href="{n}"><img src="{home2._cover(n, i)}" alt="" loading="lazy" decoding="async"><span>{t}<small>{mn} דקות קריאה</small></span></a></li>'
            for i, n, t, mn in others) + '</ul><a href="articles.html" class="a2-all">לכל המאמרים ←</a></div>'
        cards = "".join(
            f'<a class="ac" href="{n}"><img src="{home2._cover(n, i)}" alt="" loading="lazy" decoding="async">'
            f'<span class="ac-b"><h3 class="ac-t">{t}</h3>{home2._meta(n, mn)}</span></a>'
            for i, n, t, mn in others[:3])
        band = ('<section class="a2-band a2-more"><div class="a2-wrap a2-pad">'
                '<div class="a2-band-head"><h2>עוד מאמרים</h2><a href="articles.html" class="a2-link">לכל המאמרים ←</a></div>'
                f'<div class="m2-arts">{cards}</div></div></section>')
    main = f'''<div class="a2-progress" aria-hidden="true"><i></i></div>
    <main class="a2{' a2-exp' if name in _ART_EXP else ''}">
        <div class="a2-wrap a2-grid">
            <div class="a2-body">
                <details class="a2-card a2-mtoc"><summary>בעמוד הזה</summary>{toc_ol}</details>
                {"".join(secs)}
            </div>
            <aside class="a2-side" aria-label="שיתוף ומאמרים נוספים"><div class="a2-stick">
                {_share(name, title)}
                <nav class="a2-card a2-toc" aria-label="תוכן העניינים"><b>בעמוד הזה</b>{toc_ol}</nav>
                {side_more}
            </div></aside>
        </div>
        {band}
        <section class="a2-band a2-cta"><div class="a2-wrap a2-pad">
            <svg class="a2-cta-lines" viewBox="0 0 460 300" fill="none" aria-hidden="true" preserveAspectRatio="none">{_CTA_LINES}</svg>
            <div><h2>רוצים לבנות דברים כאלה בעצמכם?</h2><p>הקורס חינמי ובעברית, ולא צריך לדעת לתכנת.</p></div>
            <div class="a2-cta-btns"><a href="guide-1.html" class="a2-btn">להתחיל ללמוד בחינם</a><a href="guide-1.html" class="a2-btn ghost">למדריך הכתוב</a></div>
        </div></section>
    </main>'''
    (SITE / name).write_text(home2.inner_page(f"{seo_title or title} | Free AI", desc, "", title, lead, visual, main,
                                              meta=[("clock", f"{mins} דקות קריאה")] + ([("cal", date)] if date else []),
                                              script=ARTICLE_JS + ARTICLE2_JS, legacy_v=CSS_VERSION))
    print(f"{name} done")


_HE_MONTHS = ["ינואר", "פברואר", "מרץ", "אפריל", "מאי", "יוני", "יולי", "אוגוסט", "ספטמבר", "אוקטובר", "נובמבר", "דצמבר"]


def _date_key(d):
    """'2 בדצמבר 2026' -> (2026, 12, 2). בלי תאריך: הכי ישן."""
    m = re.match(r'(\d+) ב(\S+) (\d{4})', d or "")
    return (int(m.group(3)), _HE_MONTHS.index(m.group(2)) + 1, int(m.group(1))) if m and m.group(2) in _HE_MONTHS else (0, 0, 0)


def build_articles_index():
    # הכי חדש למעלה. באותו תאריך: מה שנכתב אחרון בקובץ הזה ראשון
    import home2
    order = {a[0]: i for i, a in enumerate(ARTICLES)}
    ARTICLES.sort(key=lambda a: (_date_key(home2.ARTICLE_DATES.get(a[0])), order[a[0]]), reverse=True)
    for _a in _ART_PENDING:
        _write_article(*_a)
    import home_mint
    cards = "".join(
        f'<a href="{n}" class="card art-card"><h2>{t}</h2><p class="muted">{d}</p><span class="go">לקריאה ←</span></a>'
        for n, t, d, m in ARTICLES)
    import home2
    (SITE / "articles.html").write_text(home2.inner_page(
        "מאמרים על בינה מלאכותית ואוטומציה בעברית – Free AI", "מדריכים קצרים בעברית לבנייה ואוטומציה עם בינה מלאכותית, בלי לדעת לתכנת.",
        "", "מאמרים", "מדריכים קצרים שאפשר לעשות היום, בלי לדעת לתכנת.", home2.articles_visual(ARTICLES), home2.articles_main(ARTICLES),
        btn2=("guide-1.html", "למדריך הכתוב", "book"), legacy_v=CSS_VERSION))
    print("articles.html done")


build_article(
    "article-what-is-claude-code.html",
    "מה זה Claude Code (קלוד קוד)? הסבר למתחילים בלי ידע בתכנות",
    "מה זה Claude Code? קלוד קוד הוא כלי של Anthropic שבונה אתרים ומערכות לפי מה שכותבים לו בעברית. מה זה, כמה עולה ואיך מתחילים, בלי לדעת לתכנת.",
    6,
    f'''
            <h2>קלוד קוד בדימוי אחד</h2>
            {duo([
                ("קלוד (הצ'אט)", "יועץ", "יושב איתכם, עונה ונותן רעיונות, אבל לא נוגע בכלום."),
                ("קלוד קוד", "בעל מקצוע", "לוקח את הכלים, בונה, מתקן, ומראה לכם מה עשה."),
            ])}
            <p>קוד הוא המתכון שהמחשב קורא כדי להציג אתר, וקלוד קוד כותב אותו בשבילכם.</p>

            <h2>איך קלוד קוד עובד</h2>
            {rows_html([
                ("אתם כותבים מה רוצים", "בעברית רגילה, כמו הודעה לחבר"),
                ("הוא מתכנן", "מחליט אילו עמודים וקבצים צריך"),
                ("הוא בונה", "כותב את הקוד ויוצר את הקבצים לבד"),
                ("הוא בודק", "מריץ את מה שבנה ומתקן טעויות"),
                ("אתם מבקשים שינוי", '"תגדיל את הכותרת", "תוסיף טופס"'),
                (None, "דוגמאות"),
                ("אתר תדמית לנגר", "תמונות עבודות, שירותים וטופס"),
                ("יומן תורים לספרית", "לקוחות קובעים תור לבד"),
                ("גיבוי אוטומטי לקבצים", '<a href="article-github-backup.html">גיבוי הפרויקטים ל-Google Drive</a>'),
            ])}
            <p class="more-link">עוד רעיונות: <a href="article-claude-code-examples.html">קלוד קוד דוגמאות: 10 דברים שאפשר לבנות</a>.</p>

            <h2>מה ההבדל בין קלוד לקלוד קוד</h2>
            {table(["", "קלוד (הצ'אט)", "קלוד קוד"], [
                ["מה עושה", "עונה, מסביר וכותב טקסט", "בונה ומשנה אתרים ומערכות"],
                ["נוגע בקבצים?", "לא", "כן, יוצר ומשנה לבד"],
                ["מה מקבלים", "תשובה על המסך", "אתר או כלי שעובד"],
                ["מתי משתמשים", "מייל, פוסט, רעיון", "אתר, דף נחיתה, מערכת לעסק"],
                ["איפה לוחצים", "הלשונית Chat", "הלשונית Code"],
            ])}
            <div class="fshot"><img src="assets/images/guide/claude-install-5.png" alt="איך נראה קלוד קוד: באפליקציה של קלוד בוחרים בלשונית Code" loading="lazy"></div>

            <h2>Claude Code, קלודקוד, CLI: אותו דבר</h2>
            {rows_html([
                ("Claude Code", "השם באנגלית, כך הוא כתוב באתר של Anthropic"),
                ("קלוד קוד, קלודקוד, קלוד קודס", "אותו כלי, רק כתיב אחר בעברית"),
                ("CLI", "קיצור של חלון פקודות: מקלידים לו במקום ללחוץ על כפתורים. זו רק אחת הדרכים להפעיל אותו"),
                ("טרמינל", "השם של אותו חלון פקודות, בדרך כלל שחור"),
            ])}
            <div class="note-box"><b>למתחילים:</b> מתחילים באפליקציה שיש בה כפתורים, ולא צריך לפתוח טרמינל בכלל.</div>

            <h2>איפה עובדים עם קלוד קוד</h2>
            {rows_html([
                ("אפליקציה במחשב", "Mac או Windows, הכי פשוט"),
                ("בדפדפן", "⟦go:claude.ai/code⟧, בלי התקנה"),
                ("בטלפון", "האפליקציה של קלוד ל-iPhone ול-Android"),
                ("בטרמינל", "חלון פקודות שחור, למתכנתים"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> האפליקציה במחשב, כי הכול בלחיצות.</div>
            <p class="more-link">שמעתם גם על קרסר או קודקס? <a href="article-claude-code-vs-codex-cursor.html">קלוד קוד, קודקס או קרסר: מה ההבדל</a>. ועל Copilot של GitHub? <a href="article-claude-code-vs-copilot.html">קלוד קוד או Copilot</a>.</p>
            <p class="more-link">מתלבטים בין צ'אטים בכלל? <a href="article-claude-vs-chatgpt.html">קלוד או ChatGPT</a>, או <a href="article-muse-vs-claude.html">מיוז או קלוד</a>.</p>
            <p class="more-link">רוצים לבנות אתר? <a href="article-build-website-with-ai.html">בניית אתר עם AI בחינם ובעברית</a>.</p>
            <p class="more-link">ורוצים אפליקציה? <a href="article-build-app-with-ai.html">בניית אפליקציה עם AI</a>.</p>
            <p class="more-link">כותבים בעברית? <a href="article-claude-in-hebrew.html">קלוד בעברית: האם הוא עובד</a>.</p>
            <p class="more-link">ומה עם Cowork? <a href="article-claude-code-vs-cowork.html">מה ההבדל בין קלוד קוד לקלוד Cowork</a>. ומה ההבדל מהצ'אט? <a href="article-claude-code-vs-claude-chat.html">קלוד קוד או קלוד בצ'אט</a>.</p>
            <p class="more-link">התחלתם ומשהו לא עובד? <a href="article-claude-code-not-working.html">קלוד קוד לא עובד: הבעיות הנפוצות ואיך פותרים אותן</a>.</p>

            <h2>כמה עולה קלוד קוד</h2>
            {plans([
                ("Free", "0$", "לחודש", False),
                ("Pro", "20$", "לחודש (17$ בתשלום שנתי)", True),
                ("Max", "100$", "לחודש, הרבה יותר שימוש", True),
                ("Ultra", "200$", "לחודש, הכי הרבה שימוש", True),
            ])}
            <p class="art-src">נכון ל-18 בנובמבר 2026, לפי <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>. למתחילים מספיק Pro.</p>
            <p class="more-link">כל המנויים וההבדלים ביניהם: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>האם צריך לדעת לתכנת?</h2>
            {duo([
                ("לא צריך", "לדעת קוד", "מסבירים במילים מה בונים ובשביל מי."),
                ("מספיק", "עברית רגילה", 'אפשר גם לדבר במיקרופון.'),
            ])}
            <p class="more-link">לעבודה כזאת קוראים וייב קודינג: <a href="article-vibe-coding.html">מה זה וייב קודינג</a>.</p>

            <h2>איך מתחילים לעבוד עם קלוד קוד</h2>
            {rows_html([
                ("פותחים חשבון קלוד", 'ונרשמים למנוי Pro'),
                ("מתקינים את האפליקציה", 'מ-⟦go:claude.com/download⟧'),
                ("פותחים חשבון GitHub", 'כאן נשמרים הפרויקטים'),
                ("בונים פרויקט ראשון", 'כותבים בקשה ורואים אותו בונה'),
            ])}
            <p class="more-link">מעדיפים וידאו? <a href="course.html">קורס קלוד קוד בעברית, בחינם</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם קלוד קוד בחינם?", "לא. צריך מנוי בתשלום של קלוד, לפחות Pro ב-20$ לחודש (נכון ל-18 בנובמבר 2026). הקורס והמדריך שלנו חינמיים."),
                ("האם קלוד קוד עובד בעברית?", "כן. כותבים לו בעברית רגילה, והוא עונה ובונה אתרים בעברית. ככה עשינו בכל המדריך."),
                ("צריך לדעת לתכנת כדי להשתמש בקלוד קוד?", "לא. מסבירים לו במילים מה רוצים, והוא כותב את הקוד בעצמו."),
                ("איך מורידים את קלוד קוד למחשב?", "מורידים את האפליקציה של קלוד מ-⟦go:claude.com/download⟧, מתחברים, ולוחצים על הלשונית Code. יש מדריך מלא בפרק 4."),
                ("אפשר לעבוד עם קלוד קוד מהטלפון?", "כן. קלוד קוד זמין גם באפליקציה של קלוד ל-iPhone ול-Android."),
                ("מה זה claude code cli?", "זו הדרך להפעיל את קלוד קוד מחלון פקודות (טרמינל). אותו כלי בדיוק, בלי כפתורים. למתחילים עדיף האפליקציה, שם הכול בלחיצות."),
                ("קלודקוד וקלוד קוד זה אותו דבר?", "כן. אותו כלי של Anthropic, רק כתיב אחר בעברית. השם הרשמי הוא Claude Code."),
                ("מאיפה מתחילים אם אני בכלל לא יודע לתכנת?", 'פותחים את האפליקציה, בוחרים בלשונית Code ומבקשים משהו קטן, למשל דף אחד על העסק. אחרי זה <a href="course.html">הקורס החינמי</a> מוביל צעד אחר צעד.'),
                ("יש קורס קלוד קוד בעברית?", "כן. אצלנו יש קורס קלוד קוד חינמי בעברית, עם שיעורי וידאו ומדריך כתוב."),
            ])}
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">התיעוד הרשמי של קלוד קוד</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>.</p>'''
,
    seo_title="מה זה Claude Code? קלוד קוד למתחילים, הסבר פשוט בעברית",
    lead="Claude Code, בעברית קלוד קוד, הוא כלי של חברת Anthropic שבונה בשבילכם אתרים ומערכות לפי מה שאתם כותבים לו במילים רגילות. אתם מסבירים מה רוצים, והוא כותב את הקוד ובודק שהכול עובד.",
    visual=ILL_BUILD,
    date="24 בדצמבר 2026",
)

build_article(
    "article-claude-code-price.html",
    "כמה עולה קלוד קוד? ומה אפשר בחינם",
    "כמה עולה קלוד קוד (Claude Code) לחודש? כל המנויים והמחירים מהמקור הרשמי, מה כלול בכל אחד, ואיזה מנוי מספיק למתחילים.",
    5,
    f'''
            <h2>המחירון של קלוד קוד</h2>
            {plans([
                ("Free", "0$", "לחודש", False),
                ("Pro", "20$", "לחודש (17$ בתשלום שנתי)", True),
                ("Max", "100$", "לחודש, פי 5 מ-Pro", True),
                ("Ultra", "200$", "לחודש, פי 10 מ-Pro", True),
            ])}
            <p class="art-src">נכון ל-23 בנובמבר 2026, לפי <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>. המחירים בדולרים.</p>

            <h2>מה ההבדל בין המנויים</h2>
            <p>כל המנויים בתשלום נותנים את אותו קלוד קוד. ההבדל הוא רק כמה עבודה מקבלים, כמו חבילת גלישה בטלפון.</p>
            {table(["", "Pro", "Max", "Ultra"], [
                ["מחיר לחודש", "20$", "100$", "200$"],
                ["כמה עבודה", "הבסיס", "פי 5 מ-Pro", "פי 10 מ-Pro בשבוע"],
                ["מגבלת 5 שעות", "יש", "יש (פי 5)", "אין"],
                ["למי", "מתחילים ופרויקט אחד", "עבודה כל יום", "עבודה כל היום, כמה פרויקטים"],
            ])}
            <p class="more-link">מה זה מגבלת 5 שעות ואיפה רואים כמה נשאר: <a href="guide-11.html">כמה נשאר מהמנוי</a>.</p>
            <p class="more-link">מה קורה כשהמכסה נגמרת, ומה זה קרדיטים: <a href="article-claude-usage-credits.html">מנוי, מכסה וקרדיטים בקלוד</a>.</p>

            <h2>איזה מנוי מתאים לכם</h2>
            {rows_html([
                ("רק מתחילים", "Pro. בונים אתר ראשון ולומדים בלי לשרוף כסף"),
                ("המכסה נגמרת כל יום", "Max. ככה זה מרגיש כשעובדים על העסק כמה שעות ביום"),
                ("עובדים על כמה פרויקטים בבת אחת", "Ultra, אבל רק אחרי שראיתם ש-Max לא מספיק"),
                (None, "דוגמאות"),
                ("אתר תדמית לנגר", "Pro מספיק. בונים בכמה ערבים"),
                ("חנות עם יומן תורים ומסך ניהול", "מתחילים ב-Pro, ועוברים ל-Max אם נתקעים בהמתנה"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> Pro בתשלום חודשי. משדרגים רק כשהמכסה באמת עוצרת אתכם.</div>

            <h2>חודשי או שנתי</h2>
            {duo([
                ("חודשי", "20$ בחודש", "משלמים כל חודש ומבטלים מתי שרוצים."),
                ("שנתי", "17$ בחודש", "חוסכים 3$ בחודש, אבל משלמים 200$ מראש."),
            ])}
            <p>בחודש הראשון עוד לא יודעים אם זה בשבילכם. לכן מתחילים בחודשי.</p>

            <h2>מה כן בחינם</h2>
            {rows_html([
                ("קלוד הרגיל (הצ'אט)", "יש מסלול Free, אבל בלי קלוד קוד ועם מעט שימוש"),
                ("הקורס והמדריך שלנו", '<a href="course.html">קורס קלוד קוד בעברית</a> ו<a href="guide-1.html">מדריך כתוב</a>, בחינם'),
                ("GitHub", 'המקום שבו נשמרים הפרויקטים. <a href="guide-5.html">פותחים חשבון בחינם</a>'),
            ])}
            <p>קלוד קוד עצמו לא חינמי. מי שכותב "קלוד קוד בחינם" מתכוון בדרך כלל לצ'אט, ושם אי אפשר לבנות אתר שעובד.</p>

            <h2>איך חוסכים במכסה</h2>
            {rows_html([
                ("בוחרים מודל חסכוני", 'Sonnet לעבודה הרגילה, Opus רק לדברים גדולים. <a href="guide-9.html">בחירת המודל</a>'),
                ("מבקשים כמה תיקונים בהודעה אחת", "שלושה תיקונים באותו עמוד בהודעה אחת, לא בשלוש"),
                ("פותחים שיחה חדשה לכל משימה", "שיחה ארוכה מאוד צורכת יותר בכל הודעה"),
            ])}

            <h2>מנוי לצוות או לחברה</h2>
            {table(["", "Team רגיל", "Team Premium", "Enterprise"], [
                ["מחיר למושב", "25$ (20$ בשנתי)", "125$ (100$ בשנתי)", "20$ בשנתי + שימוש"],
                ["כמה אנשים", "2 עד 150", "2 עד 150", "מ-20 מושבים"],
                ["קלוד קוד", "כלול", "כלול", "כלול"],
            ])}
            <p>ב-Enterprise משלמים גם לפי כמה עובדים בפועל. Anthropic מדווחת שבחברות כאלה הממוצע הוא בערך 13$ ליום עבודה למפתח (<a href="https://code.claude.com/docs/en/costs" target="_blank" rel="noopener">מקור</a>).</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם קלוד קוד בחינם?", "לא. צריך מנוי בתשלום, לפחות Pro ב-20$ לחודש. במסלול Free של קלוד אין קלוד קוד (נכון ל-23 בנובמבר 2026)."),
                ("כמה עולה קלוד קוד לחודש?", "20$ במנוי Pro, או 17$ לחודש בתשלום שנתי. Max עולה 100$ ו-Ultra עולה 200$."),
                ("מה קורה כשנגמרת המכסה?", "מחכים שהיא תתמלא מחדש, או עוברים למודל שצורך פחות, כמו Sonnet."),
                ("משלמים בשקלים או בדולרים?", "המחירים של Anthropic בדולרים, וחברת האשראי ממירה אותם לשקלים."),
                ("איך פותחים מנוי?", 'נרשמים ב-⟦go:claude.ai⟧ ובוחרים Pro. יש מדריך צעד אחרי צעד <a href="guide-3.html">בפרק פתיחת החשבון</a>.'),
                ("יש קורס קלוד קוד בחינם?", 'כן. <a href="course.html">הקורס שלנו</a> חינמי ובעברית. משלמים רק על המנוי של קלוד.'),
            ])}
            <p class="more-link">רוצים להבין קודם מה מקבלים? <a href="article-what-is-claude-code.html">מה זה קלוד קוד, בהסבר פשוט</a>.</p>
            <p class="more-link">מתלבטים בין כמה כלים? <a href="article-claude-code-vs-codex-cursor.html">קלוד קוד, קודקס או קרסר: מה מתאים למי שלא מתכנת</a>. ומה לגבי Copilot? <a href="article-claude-code-vs-copilot.html">קלוד קוד או Copilot</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>, <a href="https://code.claude.com/docs/en/costs" target="_blank" rel="noopener">תיעוד העלויות של קלוד קוד</a>. נבדק ב-23 בנובמבר 2026.</p>'''
,
    seo_title="קלוד קוד מחיר: כמה עולה Claude Code ומה בחינם",
    lead="קלוד קוד לא חינמי: הוא מגיע עם מנוי בתשלום של קלוד, והזול ביותר הוא Pro ב-20$ לחודש. למתחילים זה מספיק, ומשדרגים רק כשהמכסה נגמרת.",
    visual=ILL_PRICE,
    date="23 בנובמבר 2026",
)

build_article(
    "article-vibe-coding.html",
    "מה זה וייב קודינג, ואיך עושים את זה עם קלוד קוד",
    "וייב קודינג הוא בנייה של אתרים ותוכנות בלי לכתוב קוד: מסבירים במילים מה רוצים, וה-AI כותב. מה זה, איך מתחילים עם קלוד קוד, ומתי זה נתקע.",
    5,
    f'''
            <h2>וייב קודינג במשפט אחד</h2>
            <p>וייב קודינג (Vibe Coding) הוא לבנות תוכנה בלי לכתוב קוד בעצמכם. אתם אומרים מה אתם רוצים, ה-AI כותב, ואתם מסתכלים על התוצאה ומבקשים תיקונים.</p>
            <p>זה כמו לעבוד עם קבלן שיפוצים. אתם לא מחזיקים פטיש. אתם אומרים "פה מטבח, פה חלון גדול", בודקים מה יצא, ואומרים מה להזיז.</p>
            <p>גם Anthropic, החברה שמאחורי קלוד, מתארת את זה ככה: מתארים את התוצאה במילים, וה-AI מטפל בכל הפרטים (<a href="https://www.anthropic.com/research/impact-software-development" target="_blank" rel="noopener">מקור</a>).</p>

            <h2>וייב קודינג מול תכנות רגיל</h2>
            {table(["", "תכנות רגיל", "וייב קודינג"], [
                ["מי כותב את הקוד", "אתם, שורה אחרי שורה", "ה-AI"],
                ["מה אתם עושים", "כותבים פקודות בשפת תכנות", "מסבירים בעברית ובודקים את התוצאה"],
                ["כמה זמן ללמוד", "חודשים עד שנים", "ערב אחד כדי להתחיל"],
                ["דף נחיתה לעסק", "כמה ימים", "שעה-שעתיים של שיחה"],
                ["כשמשהו לא עובד", "מחפשים את השגיאה בקוד", "מתארים מה לא עובד ומבקשים לתקן"],
            ])}

            <h2>מה אפשר לבנות</h2>
            {rows_html([
                ("אתר לעסק", "דף נחיתה, אתר תדמית, גלריית עבודות וטופס יצירת קשר"),
                ("כלי לעבודה", "יומן תורים, רשימת לקוחות, מחשבון הצעות מחיר"),
                ("משהו בשביל הבית", "תקציב משפחתי, רשימת קניות משותפת, משחק לילדים"),
                (None, "דוגמאות"),
                ("מה כתבנו", '"תבנה לי דף לסטודיו פילאטיס, עם מערכת שעות וכפתור הרשמה שנשלח לוואטסאפ"'),
                ("מה קיבלנו", "דף עם תמונה, שלושה שיעורים בשבוע וכפתור שעובד, בפחות מעשר דקות"),
                ("התיקון הראשון", '"תעשה את הכפתור גדול יותר ותוסיף מחירים". עוד דקה'),
            ])}
            <p class="more-link">עוד 10 רעיונות עם מה שכותבים לו: <a href="article-claude-code-examples.html">קלוד קוד דוגמאות</a>. ואיך עובדים איתו חלק: <a href="article-claude-code-tips.html">8 טיפים למתחילים</a>. ועוד: <a href="article-claude-code-hooks.html">hooks, כללים שרצים תמיד</a>.</p>

            <h2>איך מתחילים עם קלוד קוד</h2>
            <p>קלוד קוד (Claude Code) הוא הכלי של Anthropic לווייב קודינג. הוא בונה את הקבצים בעצמו, במקום לתת לכם קוד להעתיק. בניתוח של Anthropic, ב-79% מהשיחות בקלוד קוד הכלי ביצע את העבודה לבד.</p>
            {steps([
                ("פותחים חשבון ומנוי", ['צריך מנוי בתשלום, הזול הוא Pro ב-20$ לחודש. <a href="article-claude-code-price.html">כל המחירים</a>.']),
                ("מתקינים את האפליקציה", ['אפליקציה רגילה למחשב, Mac או Windows. <a href="guide-4.html">איך מתקינים</a>.']),
                ("כותבים מה רוצים לבנות", ['כמו שמסבירים לבן אדם: מה בונים, בשביל מי, ומה צריך להופיע. <a href="guide-18.html">איך כותבים בקשה טובה</a>.']),
                ("מסתכלים ומתקנים", ['פותחים את מה שנבנה ומבקשים שינויים, אחד-אחד או כמה ביחד. <a href="guide-19.html">הבנייה הראשונה, צעד אחרי צעד</a>.']),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> קלוד קוד באפליקציה למחשב. היא בונה את כל האתר בשבילכם, ולא צריך לפתוח מסך שחור עם פקודות.</div>

            <h2>כלי וייב קודינג</h2>
            {duo([
                ("צ'אט רגיל", "ChatGPT או קלוד בצ'אט", "נותנים לכם קוד להעתיק. את השאר, לשמור ולהעלות לאוויר, אתם עושים לבד."),
                ("כלי שבונה", "קלוד קוד", "יוצר את הקבצים, שומר אותם ב-GitHub ומעדכן את האתר אחרי כל בקשה."),
            ])}
            <p>אפשר להתחיל עם הצ'אט ולראות איך זה מרגיש. אבל ברגע שרוצים אתר שבאמת עולה לאוויר, צריך כלי שבונה.</p>
            <p class="more-link">יש גם כלים שבונים באתר שלהם, כמו Base44. <a href="article-claude-code-vs-base44.html">קלוד קוד או Base44: מה ההבדל</a>.</p>
            <p class="more-link">רוצים בלי להתקין? <a href="article-claude-code-online.html">קלוד קוד אונליין: עובדים מהדפדפן</a>.</p>

            <h2>איפה זה נתקע</h2>
            {rows_html([
                ("בקשה כללית מדי", '"תבנה לי אתר" מביא אתר כללי. ככל שמפרטים יותר, מקבלים קרוב יותר למה שרציתם'),
                ("הרבה שינויים בבת אחת", "שינוי אחד שובר משהו אחר. מבקשים בצעדים ובודקים אחרי כל אחד"),
                ("סיסמאות ומידע של לקוחות", 'פה לא סומכים על "נראה בסדר". מבקשים מקלוד לבדוק אבטחה לפני שמעלים'),
                ("שיחה ארוכה מאוד", "קלוד מתחיל לשכוח מה סיכמתם בהתחלה. פותחים שיחה חדשה לכל משימה"),
            ])}
            <p class="more-link">משהו נתקע? <a href="guide-23.html">מה עושים כשמשהו לא עובד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("צריך לדעת לתכנת כדי לעשות וייב קודינג?", "לא. צריך לדעת להסביר מה רוצים ולבדוק אם מה שיצא עובד."),
                ("אפשר לעשות וייב קודינג בעברית?", "כן. כותבים לקלוד קוד בעברית, והאתר יוצא בעברית ומימין לשמאל."),
                ("וייב קודינג זה בחינם?", 'הכלים שבונים עולים כסף. קלוד קוד מתחיל ב-20$ לחודש (נכון ל-25 בנובמבר 2026). <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.'),
                ("ילדים יכולים לעשות וייב קודינג?", "כן, עם מבוגר לידם. מי שיודע לקרוא ולכתוב יכול לבקש משחק פשוט ולראות אותו נבנה."),
                ("יש קורס וייב קודינג בעברית?", 'כן. <a href="course.html">קורס קלוד קוד בעברית</a> שלנו חינמי, ובנוי למי שלא תכנת אף פעם.'),
                ("מה הקשר בין וייב קודינג לקלוד קוד?", 'וייב קודינג הוא שיטת העבודה, וקלוד קוד הוא כלי שעושה אותה. <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.'),
            ])}
            <p class="art-src">מקורות: <a href="https://www.anthropic.com/research/impact-software-development" target="_blank" rel="noopener">Anthropic Economic Index על פיתוח תוכנה</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>. נבדק ב-25 בנובמבר 2026.</p>'''
,
    seo_title="מה זה וייב קודינג (Vibe Coding)? הסבר פשוט בעברית",
    lead="וייב קודינג הוא לבנות אתר או תוכנה בלי לכתוב קוד: אומרים במילים מה רוצים, וה-AI בונה. עם קלוד קוד אפשר להתחיל כבר הערב, גם בלי שום ידע בתכנות.",
    visual=ILL_VIBE,
    date="25 בנובמבר 2026",
)

build_article(
    "article-claude-skills.html",
    "10 סקילים שכדאי להתקין בקלוד",
    "אילו סקילים (Claude Skills) כדאי להפעיל בקלוד ובקלוד קוד: ארבעה של Anthropic, שלושה שמגיעים עם קלוד קוד ועוד שלושה. מה כל אחד עושה ואיך מתקינים.",
    5,
    f'''
            <h2>סקיל במשפט אחד</h2>
            <p>סקיל (Skill) הוא דף הוראות שמלמד את קלוד לעשות משימה אחת כמו מומחה. קלוד טוען אותו לבד כשהבקשה שלכם מתאימה, ככה שלא צריך להסביר כל פעם מחדש איך עושים טבלה באקסל או בודקים אבטחה (<a href="https://claude.com/docs/skills/overview" target="_blank" rel="noopener">מקור</a>).</p>
            <p>חשבו על עובד חדש שמקבל תיקייה של נהלים. הוא לא קורא את כולה בבוקר. הוא פותח את הדף הנכון כשמגיעה משימה. <a href="guide-14.html">הסבר מלא על מיומנויות בקלוד</a>.</p>

            <h2>הרשימה</h2>
            {rows_html([
                (None, "ארבעה ש-Anthropic כבר בנתה"),
                ("Excel", "טבלאות, חישובים וגרפים. מבקשים \"תכין לי טבלת הוצאות עם גרף\" ומקבלים קובץ xlsx אמיתי"),
                ("Word", "מסמכים מעוצבים: הצעת מחיר, חוזה פשוט, מכתב ללקוח"),
                ("PowerPoint", "מצגת שלמה מתוך כמה שורות של תוכן, או תיקון למצגת קיימת"),
                ("PDF", "יוצר קובצי PDF, ומוציא טקסט וטבלאות מתוך PDF שקיבלתם"),
                (None, "שלושה שמגיעים עם קלוד קוד"),
                ('<span dir="ltr">/init</span>', "קורא את הפרויקט וכותב לקלוד קובץ CLAUDE.md: דף הכרות שהוא קורא בתחילת כל משימה"),
                ('<span dir="ltr">/code-review</span>', "עובר על השינויים האחרונים ומחפש באגים לפני שהם מגיעים לאתר"),
                ('<span dir="ltr">/security-review</span>', "בודק את השינויים שעוד לא עלו ומחפש פרצות אבטחה"),
                (None, "ועוד שלושה שכדאי להוסיף"),
                ("skill-creator", "סקיל שבונה סקילים. מסבירים לו בעברית מה אתם עושים כל שבוע, והוא כותב מזה סקיל"),
                ("בדיקת אבטחה לאתר", '<a href="skill-security.html">הסקיל שלנו</a>. בודק את כל האתר, לא רק את השינוי האחרון, ומסביר בעברית מה לתקן'),
                ("בדיקת מהירות לאתר", '<a href="skill-site-speed.html">הסקיל שלנו</a>. אצלנו דף הבית בטלפון עלה מציון של 45 לציון של 72, תוך עשר דקות'),
            ])}

            <h2>איפה כל סקיל עובד</h2>
            {table(["סקיל", "בצ'אט של קלוד", "בקלוד קוד", "צריך להתקין?"], [
                ["Excel, Word, PowerPoint, PDF", "כן", "לא", "לא, רק להפעיל"],
                ['<span dir="ltr">/init</span>, <span dir="ltr">/code-review</span>, <span dir="ltr">/security-review</span>', "לא", "כן", "לא, כבר שם"],
                ["skill-creator", "כן", "כן", "כן"],
                ["הסקילים של Free AI", "כן", "כן", "כן, קובץ ZIP"],
            ])}
            <p>ארבעת סקילי הקבצים של Anthropic לא זמינים בקלוד קוד, רק בצ'אט (<a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview" target="_blank" rel="noopener">מקור</a>). בשביל טבלה או מצגת פותחים שיחה רגילה.</p>

            <h2>איך מתקינים סקיל</h2>
            {steps([
                ("מדליקים יצירת קבצים", ["בהגדרות של קלוד, תחת Capabilities, מפעילים את Code execution and file creation. בלי זה סקילים לא רצים."]),
                ("מפעילים את הסקילים של Anthropic", ["נכנסים ל-Customize ואז Skills, ומדליקים את המתג ליד כל סקיל."]),
                ("מעלים סקיל שהורדתם", ['באותו מקום לוחצים + ומעלים את קובץ ה-ZIP. <a href="guide-16.html">איך מתקינים סקיל, צעד אחרי צעד ובסרטון</a>.']),
                ("מבקשים כרגיל", ["כותבים מה רוצים בעברית. קלוד בוחר את הסקיל לבד, או שכותבים / ואת שם הסקיל."]),
            ])}

            <h2>איך בונים סקיל בעצמכם</h2>
            <p>בקלוד קוד סקיל הוא תיקייה אחת עם קובץ אחד בשם <span dir="ltr">SKILL.md</span>. אין מה להתקין (<a href="https://code.claude.com/docs/en/skills" target="_blank" rel="noopener">מקור</a>).</p>
            {steps([
                ("פותחים תיקייה עם שם הסקיל", ['בתיקיית <span dir="ltr">~/.claude/skills/</span> לכל הפרויקטים שלכם, או ב-<span dir="ltr">.claude/skills/</span> בתוך פרויקט אחד. בווינדוס זו תיקיית <span dir="ltr">.claude</span> בתוך תיקיית המשתמש.']),
                ("כותבים את הקובץ", ['בראש הקובץ שורת <span dir="ltr">name</span> ושורת <span dir="ltr">description</span> בין שני קווי <span dir="ltr">---</span>. ה-description אומר לקלוד מתי להשתמש בסקיל. מתחתיהן כותבים את ההוראות בעברית.']),
                ("מפעילים", ['כותבים <span dir="ltr">/</span> ואת שם הסקיל, או פשוט מבקשים את המשימה וקלוד טוען אותו לבד.']),
            ])}
            <p>לא רוצים לכתוב לבד? מבקשים מ-skill-creator שיכתוב את זה איתכם בשיחה.</p>

            <h2>על מה לשים לב</h2>
            {rows_html([
                ("מתקינים רק ממקור מוכר", 'Anthropic כותבת את זה במפורש: סקיל זדוני יכול לגרום לקלוד להריץ דברים שלא קשורים למה שהוא אמור לעשות (<a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview" target="_blank" rel="noopener">מקור</a>)'),
                ("עדיף סקיל לכל משימה", "סקיל אחד שעושה חמישה דברים נטען ברגעים הלא נכונים. כמה קטנים עובדים טוב יותר"),
                ("לא צריך עשרים", "כל סקיל מופעל רק כשהוא מתאים, אבל רשימה ארוכה קשה לזכור. מתחילים מהארבעה של Anthropic ומוסיפים כשיש צורך"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> Excel ו-Word של Anthropic לעבודה היומיומית, ו<a href="skill-security.html">בדיקת האבטחה</a> שלנו לפני שכל אתר עולה לאוויר. זה מכסה את רוב מה שמתחילים צריכים.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה skills בקלוד?", "הוראות כתובות שמלמדות את קלוד משימה מסוימת. הוא קורא אותן רק כשהן מתאימות לבקשה."),
                ("איך מוסיפים סקילים לקלוד?", 'בהגדרות: Customize ואז Skills. מדליקים סקיל קיים, או לוחצים + ומעלים ZIP. <a href="guide-16.html">המדריך המלא</a>.'),
                ("סקילים זה בחינם?", 'לפי מרכז העזרה של Anthropic, סקילים זמינים בכל המסלולים, גם ב-Free, כשיצירת קבצים מופעלת (<a href="https://support.claude.com/en/articles/12512180-using-skills-in-claude" target="_blank" rel="noopener">מקור</a>, נבדק ב-25 בנובמבר 2026). קלוד קוד עצמו דורש מנוי, <a href="article-claude-code-price.html">כמה הוא עולה</a>.'),
                ("יש סקילים לקלוד בעברית?", 'כן. <a href="skills.html">הסקילים שלנו</a> כתובים בעברית ומחזירים תשובות בעברית, ומורידים אותם בחינם.'),
                ("מה ההבדל בין סקיל ל-MCP?", 'סקיל הוא ידע: הוא מלמד את קלוד איך לעבוד. MCP הוא חיבור: הוא נותן לקלוד גישה לחשבון, כמו Gmail או יומן. <a href="article-what-is-mcp.html">מה זה MCP</a>.'),
                ("איפה תיקיית הסקילים של קלוד קוד?", 'סקילים אישיים נשמרים ב-<span dir="ltr">~/.claude/skills/</span>, וסקילים של פרויקט ב-<span dir="ltr">.claude/skills/</span> בתוך הפרויקט (<a href="https://code.claude.com/docs/en/skills" target="_blank" rel="noopener">מקור</a>).'),
                ("מה ההבדל בין סקיל לפקודת / (command)?", "כמעט אין. לפי התיעוד של Anthropic, פקודות מותאמות אישית אוחדו לסקילים: קובץ פקודה ישן ממשיך לעבוד, וסקיל יכול לצרף קבצים נוספים."),
                ("אפשר לבנות סקיל משלי?", "כן. skill-creator בונה אותו איתכם בשיחה. מתארים משימה שאתם עושים שוב ושוב, והוא כותב את ההוראות."),
            ])}
            <p class="more-link">רוצים ללמוד לבנות עם קלוד קוד מההתחלה? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="more-link">סקיל לפרסום בפייסבוק ובגוגל: <a href="article-claude-meta-ads.html">קמפיין ממומן עם קלוד</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/docs/skills/overview" target="_blank" rel="noopener">סקירת הסקילים של Claude</a>, <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview" target="_blank" rel="noopener">תיעוד Agent Skills</a>, <a href="https://support.claude.com/en/articles/12512180-using-skills-in-claude" target="_blank" rel="noopener">מרכז העזרה של Anthropic</a>, <a href="https://code.claude.com/docs/en/skills" target="_blank" rel="noopener">סקילים בקלוד קוד</a>. נבדק ב-24 בדצמבר 2026.</p>'''
,
    seo_title="10 סקילים לקלוד (Claude Skills) שכדאי להתקין",
    lead="להתחיל מארבעת הסקילים ש-Anthropic כבר בנתה: Excel, Word, PowerPoint ו-PDF. אחריהם שלושה שמגיעים עם קלוד קוד, ועוד שלושה לבנייה ולבדיקה של אתרים.",
    visual=ILL_SKILLS,
    date="24 בדצמבר 2026",
)

build_article(
    "article-what-is-claude.html",
    "מה זה קלוד (Claude) ואיך מתחילים",
    "קלוד (Claude) הוא עוזר בינה מלאכותית של Anthropic. כותבים לו בעברית ומקבלים תשובה, מסמך או טבלה. מה הוא יודע, כמה עולה ואיך מתחילים בחינם.",
    5,
    f"""
            <h2>קלוד במשפט אחד</h2>
            <p>קלוד (Claude) הוא בינה מלאכותית שמדברים איתה בכתב. שואלים שאלה או מבקשים משהו, בעברית רגילה, ותוך כמה שניות מקבלים תשובה, מכתב, סיכום או טבלה.</p>
            <p>תחשבו על חבר שקרא כמעט כל ספר ואתר שיש, יושב לידכם 24 שעות ביממה ולא מתעייף משאלות. את קלוד בנתה חברה אמריקאית בשם Anthropic. הוא לא של גוגל ולא של OpenAI.</p>
            <p>מאחורי קלוד יש כמה "מוחות" (דגמים) בגדלים שונים: Opus 5.5 הכי חזק, Sonnet 5.5 מהיר וחכם, ו-Haiku 5.5 הכי מהיר (<a href="https://platform.claude.com/docs/en/about-claude/models/overview" target="_blank" rel="noopener">מקור</a>). <a href="guide-9.html">איך בוחרים ביניהם</a>.</p>

            <h2>מה עושים איתו</h2>
            {rows_html([
                ("לכתוב", "מייל לבעל הדירה, פוסט לפייסבוק, ברכה ליום הולדת. אומרים לו למי ובאיזה טון"),
                ("להבין מסמך", "מעלים חוזה שכירות של 12 עמודים ושואלים \"מה אני מתחייב פה?\""),
                ("לסדר מספרים", "מדביקים את ההוצאות של החודש ומקבלים קובץ אקסל עם גרף"),
                ("לחפש באינטרנט", "\"מה שעות הפתיחה של הדואר ברחובות?\" הוא מחפש, ומראה מאיפה לקח"),
                ("לזכור אתכם", "הוא זוכר דברים משיחות קודמות, ככה שלא צריך להציג את עצמכם כל פעם"),
                ("לבנות", "את זה עושים עם קלוד קוד, הכלי של אותה חברה שבונה אתרים. <a href=\"article-what-is-claude-code.html\">מה זה קלוד קוד</a>"),
            ])}
            <p>כל אלה, חוץ מהשורה האחרונה, נמצאים במסלול החינמי (<a href="https://claude.com/pricing" target="_blank" rel="noopener">מקור</a>). <a href="guide-2.html">מתי משתמשים בקלוד ומתי בקלוד קוד</a>. ומשימות משרדיות שקלוד עושה לבד: <a href="article-claude-code-vs-cowork.html">מה זה Cowork ובמה הוא שונה מקלוד קוד</a>. ומה זה סוכן? <a href="article-what-is-ai-agent.html">מה זה סוכן AI</a>. ומה ההבדל בין קלוד לצ'אט אחר: <a href="article-claude-vs-chatgpt.html">קלוד או ChatGPT</a>. ורוצים לבנות אתר? <a href="article-build-website-with-ai.html">בניית אתר עם AI</a>. ואפליקציה? <a href="article-build-app-with-ai.html">בניית אפליקציה עם AI</a>. ובעברית? <a href="article-claude-in-hebrew.html">קלוד בעברית</a>. ומה כלול בחינם? <a href="article-claude-free.html">קלוד בחינם</a>. ויש גם עוזר אישי: <a href="article-claude-duet.html">קלוד דואט</a>. ורוצים עוזר לעסק? <a href="article-ai-agent-for-business.html">סוכן AI לעסק</a>. ושהוא יעבוד לבד לפי שעון? <a href="article-ai-automation.html">אוטומציה עם AI</a>. ומהטלפון? <a href="article-whatsapp-ai-agent.html">סוכן AI בוואטסאפ</a>. ורוצים תמונות? <a href="article-can-claude-create-images.html">האם קלוד יכול ליצור תמונות</a>. ולהקליד בקול בכל מקום במחשב: <a href="article-claude-quick-write.html">Quick write</a>. ואיך מורידים את האפליקציה? <a href="article-download-claude-desktop.html">הורדת קלוד למחשב</a>. ורוצים קלוד בתוך הדפדפן? <a href="article-claude-chrome-extension.html">תוסף קלוד לכרום</a>.</p>

            <h2>איפה משתמשים בו</h2>
            {table(["איפה", "איך נכנסים", "למה זה טוב"], [
                ["בדפדפן", '<a href="https://claude.ai" target="_blank" rel="noopener">claude.ai</a>', "לא מתקינים כלום. מתאים לנסות בפעם הראשונה"],
                ["במחשב", 'אפליקציה ל-Mac ול-Windows, מ-<a href="https://claude.com/download" target="_blank" rel="noopener">claude.com/download</a>', "פתוחה תמיד בצד. בקורס עובדים דרכה עם קלוד קוד"],
                ["בטלפון", "אפליקציה ל-iPhone ול-Android", "שואלים בדרך, גם בהקלטה קולית"],
            ])}
            <p>זה אותו חשבון בכל מקום. שיחה שהתחלתם בטלפון מחכה לכם במחשב (<a href="https://support.claude.com/en/articles/8114491-get-started-with-claude" target="_blank" rel="noopener">מקור</a>).</p>

            <h2>כמה זה עולה</h2>
            {plans([
                ("Free", "0$", "מגבלת שימוש שמתאפסת כל 5 שעות", False),
                ("Pro", "20$", "לחודש, או 17$ בתשלום שנתי", True),
                ("Max", "100$", "לחודש, פי 5 שימוש מ-Pro", True),
                ("Ultra", "200$", "לחודש, למי שעובד איתו כל היום", True),
            ])}
            <p>לשיחות, מסמכים וחיפושים, החינמי מספיק כדי להתחיל. מנוי בתשלום צריך רק כשנגמרת המכסה מהר, או כשרוצים לבנות עם קלוד קוד. <a href="article-claude-code-price.html">כל המחירים בפירוט</a>, ו<a href="guide-11.html">איך רואים כמה נשאר מהמכסה</a>.</p>

            <h2>איך מתחילים</h2>
            {steps([
                ("נכנסים לאתר", ['בדפדפן פותחים את <a href="https://claude.ai" target="_blank" rel="noopener">claude.ai</a>. צריך להיות בן 18 ומעלה.']),
                ("נרשמים", ['עם חשבון Google בלחיצה אחת, או עם מייל וקוד שמגיע אליו. <a href="guide-3.html">פתיחת החשבון, צעד אחרי צעד עם תמונות</a>.']),
                ("כותבים בקשה ראשונה", ["משהו אמיתי מהשבוע שלכם. למשל: \"יש לי 5 מוצרים בפריג'. מה אפשר לבשל מהם בחצי שעה?\" ואז כותבים מה יש.", '<a href="article-what-is-prompt.html">איך כותבים פרומפט טוב</a>, עם דוגמאות לפני ואחרי.']),
                ("ממשיכים לדבר", ["התשובה לא בדיוק מה שרציתם? כותבים \"יותר קצר\" או \"בלי בצל\". לא פותחים שיחה חדשה, פשוט ממשיכים."]),
            ])}

            <h2>קלוד בעברית</h2>
            <p>כותבים לו בעברית והוא עונה בעברית. התפריטים והכפתורים באתר עצמו באנגלית, כי עברית עוד לא נמצאת ברשימת השפות של הממשק (<a href="https://support.claude.com/en/articles/10769299-how-to-use-claude-in-your-preferred-language" target="_blank" rel="noopener">מקור</a>). לשיחה זה לא משנה כלום.</p>
            <p>במדריך שלנו כל כפתור באנגלית מופיע עם ההסבר שלו בעברית, ככה שלא צריך לנחש.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> להתחיל בחינם בדפדפן, ולעבור ל-Pro רק ביום שרוצים לבנות את האתר הראשון עם קלוד קוד.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם קלוד בחינם?", 'כן, יש מסלול חינמי עם שיחות, חיפוש באינטרנט ויצירת קבצים, עם מגבלת שימוש שמתאפסת כל 5 שעות ובכל שבוע (<a href="https://claude.com/pricing" target="_blank" rel="noopener">מקור</a>, נבדק ב-26 בנובמבר 2026). קלוד קוד לא כלול בו.'),
                ("קלוד זה של גוגל?", "לא. קלוד שייך ל-Anthropic, חברה אמריקאית שמתמחה בבינה מלאכותית. Gemini הוא של גוגל, ו-ChatGPT של OpenAI."),
                ("יש קלוד בעברית?", "כן, לשיחה. כותבים בעברית ומקבלים עברית. רק התפריטים באנגלית."),
                ("איך מורידים קלוד למחשב?", 'מ-<a href="https://claude.com/download" target="_blank" rel="noopener">claude.com/download</a>, בוחרים Mac או Windows. <a href="guide-4.html">ההתקנה, צעד אחרי צעד</a>.'),
                ("למה קלוד לא עובד לי?", 'בדרך כלל נגמרה המכסה, והיא חוזרת אחרי כמה שעות. סיבה אחרת: קלוד עובד רק במדינות שנתמכות, ובחשבון של מי שמעל גיל 18 (<a href="https://support.claude.com/en/articles/8114491-get-started-with-claude" target="_blank" rel="noopener">מקור</a>).'),
                ("קלוד או ChatGPT?", "שניהם עושים דברים דומים בשיחה, ושניהם אפשר לנסות בחינם. אנחנו עובדים עם קלוד, כי עם קלוד קוד אפשר גם לבנות בעזרתו אתר שלם."),
            ])}
            <p class="more-link">רוצים לעבור משיחה לבנייה? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב מההתחלה</a>.</p>
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/8114491-get-started-with-claude" target="_blank" rel="noopener">Get started with Claude</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">מחירי Claude</a>, <a href="https://platform.claude.com/docs/en/about-claude/models/overview" target="_blank" rel="noopener">הדגמים של Claude</a>, <a href="https://support.claude.com/en/articles/10769299-how-to-use-claude-in-your-preferred-language" target="_blank" rel="noopener">שפות בממשק</a>. נבדק ב-26 בנובמבר 2026.</p>"""
,
    seo_title="מה זה קלוד (Claude AI)? מדריך למתחילים בעברית",
    lead="קלוד (Claude) הוא עוזר בינה מלאכותית של חברת Anthropic. כותבים לו בעברית, כמו בוואטסאפ, ומקבלים תשובה, מסמך או טבלה. מתחילים בחינם, באתר ⟦go:claude.ai⟧.",
    visual=ILL_CLAUDE,
    date="26 בנובמבר 2026",
)

build_article(
    "article-what-is-prompt.html",
    "פרומפט: מה זה, ואיך כותבים פרומפט טוב לקלוד",
    "פרומפט הוא ההודעה שכותבים לבינה מלאכותית. מאילו 5 חלקים בנוי פרומפט טוב, דוגמאות לפני ואחרי, הטיפים של Anthropic ופרומפטים מוכנים לקלוד.",
    6,
    f"""
            <h2>פרומפט במשפט אחד</h2>
            <p>פרומפט (Prompt) הוא ההודעה שכותבים לבינה מלאכותית: שאלה, בקשה או הוראה. פרומפט טוב אומר לה מה צריך, בשביל מי ואיך זה צריך להיראות, ואז כבר התשובה הראשונה קרובה למה שרציתם.</p>
            <p>תחשבו על הוראות לבייביסיטר. "תשמרי על הילדים" זה פרומפט חלש. "נועה הולכת לישון ב-8, היא אלרגית לבוטנים, ואם היא בוכה שימי לה את השיר של הפיל" זה פרומפט טוב. אותה בייביסיטר, ערב אחר לגמרי.</p>
            <p>גם Anthropic, החברה שבנתה את קלוד, ממליצה לחשוב עליו ככה: עובד חדש ומבריק, שעוד לא מכיר את ההרגלים שלכם (<a href="https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices" target="_blank" rel="noopener">מקור</a>). הוא יודע המון. על החיים שלכם הוא לא יודע כלום, עד שתספרו לו.</p>

            <h2>ממה בנוי פרומפט טוב</h2>
            {table(["החלק", "מה כותבים", "דוגמה"], [
                ["מי אתם", "המצב שלכם, העסק, מה כבר יש", "יש לי מאפייה קטנה ברחובות"],
                ["מה צריך", "פועל ברור: תכתוב, תסכם, תסדר", "תכתוב פוסט לפייסבוק על חלות לשישי"],
                ["בשביל מי", "מי יקרא את זה", "לקוחות קבועים מהשכונה, רובם משפחות"],
                ["למה", "מה רוצים שיקרה בסוף", "שיזמינו מראש עד חמישי בצהריים"],
                ["איך זה נראה", "אורך, טון וצורה", "3 שורות, חם, בלי סימני קריאה"],
            ])}
            <p>לא צריך את כל החמישה כל פעם. לשאלה "כמה זמן מבשלים אורז" מספיקה שורה אחת. ככל שהתוצאה חשובה לכם יותר, מוסיפים עוד חלקים.</p>

            <h2>לפני ואחרי</h2>
            {duo([
                ("לפני", "\"תכתוב מייל לבעל הדירה\"", "קלוד לא יודע על מה, באיזה טון ומה אתם רוצים שיקרה. יוצא מייל כללי שצריך לכתוב מחדש."),
                ("אחרי", "אותו מייל, עם פרטים", "\"תכתוב מייל קצר ומנומס לבעל הדירה, יוסי. המזגן בסלון לא מקרר מאתמול. אני רוצה שישלח טכנאי השבוע.\" יוצא מייל שאפשר לשלוח כמו שהוא."),
            ])}
            {table(["מה רציתם", "פרומפט חלש", "פרומפט טוב"], [
                ["להבין חוזה", "מה כתוב פה?", "זה חוזה שכירות. תכתוב ב-5 נקודות למה אני מתחייב, ומה עולה לי כסף אם אעזוב מוקדם"],
                ["לתכנן טיול", "טיול בצפון", "טיול של יום בגליל לזוג עם שני ילדים בני 6 ו-9. בלי מסלולים של יותר משעה הליכה"],
                ["לבשל", "מה להכין לארוחת ערב?", "יש לי עוף, תפוחי אדמה, גזר ובצל. מה אפשר להכין בחצי שעה, בלי תנור?"],
            ])}

            <h2>הטיפים של Anthropic</h2>
            {rows_html([
                ("להגיד במפורש", "לא לסמוך עליו שינחש. רוצים טבלה? כותבים \"בטבלה\""),
                ("להסביר למה", "\"בלי מילים באנגלית, כי אמא שלי תקרא את זה\". מהסיבה הוא מבין לבד עוד דברים שלא אמרתם"),
                ("להראות דוגמה", "מדביקים פוסט קודם שאהבתם וכותבים \"באותו סגנון\". מתחילים מדוגמה אחת, ומוסיפים רק אם לא יצא טוב"),
                ("להגיד מה כן", "במקום \"בלי מילים מסובכות\", כותבים \"תסביר כמו לילד בן 10\""),
                ("לתת תפקיד", "\"אתה עורך לשון\" או \"אתה מורה לחשבון\". אפילו משפט אחד משנה את התשובה"),
                ("לתת רשות לא לדעת", "\"אם אתה לא בטוח, תגיד\". ככה הוא לא ממציא תשובה כדי לרצות"),
                ("מבחן החבר", "מראים את הפרומפט לחבר שלא יודע כלום על העניין. אם הוא מבולבל, גם קלוד יתבלבל"),
            ])}
            <p>כל הטיפים מתוך המדריכים של Anthropic (<a href="https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices" target="_blank" rel="noopener">מדריך הפרומפטים</a>, <a href="https://claude.com/resources/articles/best-practices-for-prompt-engineering" target="_blank" rel="noopener">המאמר שלהם על כתיבת פרומפטים</a>). הדוגמאות שלנו.</p>

            <h2>טעויות נפוצות</h2>
            {rows_html([
                ("מתחילים שיחה חדשה", "התשובה לא טובה? כותבים באותה שיחה \"יותר קצר\" או \"בלי השורה השלישית\". הוא זוכר מה כבר נאמר"),
                ("שואלים במקום לבקש", "\"אפשר לשפר את המייל?\" מביא רשימת הצעות. \"תשפר את המייל\" מביא מייל מתוקן"),
                ("מעתיקים פרומפט ענק מהאינטרנט", "הוא נכתב בשביל מישהו אחר. שלוש שורות על המצב שלכם עובדות טוב יותר"),
                ("כותבים באנגלית כי \"ככה צריך\"", "קלוד מבין עברית ועונה בעברית. כותבים בשפה שבה אתם חושבים"),
                ("מצפים שהפעם הראשונה תהיה מושלמת", "גם Anthropic כותבת שהפרומפט הראשון כמעט אף פעם לא יוצא מושלם. בודקים ומתקנים"),
            ])}

            <h2>פרומפטים מוכנים להעתקה</h2>
            <p>מעתיקים, מחליפים את מה שבסוגריים, ושולחים.</p>
            {rows_html([
                ("מייל", "\"תכתוב מייל ל[מי] על [מה קרה]. אני רוצה ש[מה שיקרה בסוף]. קצר ומנומס.\""),
                ("סיכום מסמך", "\"זה [סוג המסמך]. תסכם ב-5 נקודות מה הכי חשוב לי לדעת, בשפה פשוטה.\""),
                ("פוסט", "\"יש לי [העסק]. תכתוב פוסט ל[פייסבוק או אינסטגרם] על [הנושא], בשביל [מי יקרא]. [אורך] שורות, טון [חם או רציני].\""),
                ("החלטה", "\"אני מתלבט בין [א] ל[ב]. מה שחשוב לי: [1, 2, 3]. תעשה טבלה שמשווה ביניהם ותגיד מה היית בוחר.\""),
                ("ללמוד משהו", "\"תסביר לי מה זה [הנושא] כמו לילד בן 10, עם דוגמה מהחיים. אחר כך תשאל אותי שאלה אחת לבדוק שהבנתי.\""),
            ])}
            <p>פרומפט שאתם חוזרים עליו כל שבוע אפשר לשמור כסקיל, וקלוד ישתמש בו לבד. <a href="article-claude-skills.html">סקילים מומלצים לקלוד</a>.</p>

            <h2>פרומפט לבנייה בקלוד קוד</h2>
            <p>אותו רעיון, רק שבמקום מייל מקבלים אתר. כותבים לקלוד קוד מה בונים, בשביל מי, מה צריך להופיע ואיך זה נראה, והוא בונה. לשיטה הזאת קוראים <a href="article-vibe-coding.html">וייב קודינג</a>.</p>
            <p>במדריך יש פרק שלם על זה, עם דוגמה של בקשה חלשה מול בקשה טובה לאתר של נגר: <a href="guide-18.html">איך כותבים פרומפט לקלוד קוד</a>.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> לכתוב כמו שמסבירים לבייביסיטר (מי, מה, בשביל מי ואיך), ולתקן בהודעה הבאה במקום להתחיל מחדש.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("איך אומרים פרומפט בעברית?", "רוב האנשים פשוט אומרים פרומפט. בעברית מלאה אפשר להגיד הנחיה או בקשה. המילה באה מאנגלית, prompt, שזה בערך \"לדרבן\" או \"להנחות\"."),
                ("פרומפט או פרומט?", "פרומפט, עם פ' באמצע. באנגלית זה prompt, והאות p נשמעת."),
                ("צריך לכתוב פרומפט באנגלית?", 'לא. כותבים לקלוד בעברית והוא עונה בעברית. <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a>.'),
                ("מה זה הנדסת פרומפטים (Prompt Engineering)?", "השם המקצועי לכתיבה ובדיקה של פרומפטים, בעיקר אצל חברות שבונות מוצרים על בינה מלאכותית. לשימוש יומיומי מספיק מה שבעמוד הזה."),
                ("כמה ארוך צריך להיות פרומפט?", "כמה שצריך כדי שחבר שלא מכיר את העניין יבין. לפעמים זו שורה, לפעמים פסקה עם מסמך מצורף."),
                ("צריך לקנות פרומפטים מוכנים?", "לא. פרומפט מוכן לא מכיר אתכם. התבניות שבעמוד הזה בחינם, ועובדות טוב יותר כשממלאים בהן את הפרטים שלכם."),
            ])}
            <p class="more-link">רוצים לכתוב פרומפטים שבונים אתרים? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב מההתחלה</a>.</p>
            <p class="art-src">מקורות: <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices" target="_blank" rel="noopener">Prompting best practices</a>, <a href="https://claude.com/resources/articles/best-practices-for-prompt-engineering" target="_blank" rel="noopener">Prompt engineering best practices</a>. נבדק ב-27 בנובמבר 2026.</p>"""
,
    seo_title="מה זה פרומפט? ואיך כותבים פרומפט טוב לקלוד, בעברית",
    lead="פרומפט הוא ההודעה שכותבים לבינה מלאכותית. פרומפט טוב אומר מי אתם, מה צריך, בשביל מי ואיך זה צריך להיראות, ואז כבר התשובה הראשונה קרובה למה שרציתם.",
    visual=ILL_PROMPT,
    date="27 בנובמבר 2026",
)

build_article(
    "article-claude-code-vs-codex-cursor.html",
    "קלוד קוד, קודקס או קרסר: מה ההבדל, ומה מתאים למי שלא מתכנת",
    "קלוד קוד, קודקס (Codex) וקרסר (Cursor) הם שלושה כלים שבונים תוכנה עם בינה מלאכותית. מה ההבדל ביניהם, בטבלה, ואיזה מהם מתאים למי שלא יודע לתכנת.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>שלושתם כותבים קוד בשבילכם. קלוד קוד (Claude Code) הוא של Anthropic, קודקס (Codex) הוא של OpenAI, החברה של ChatGPT, וקרסר (Cursor) הוא עורך קוד, כלומר תוכנה שבה כותבים ועורכים קוד, עם בינה מלאכותית בפנים.</p>
            <p>למי שלא יודע לתכנת אנחנו ממליצים על קלוד קוד, באפליקציה של קלוד במחשב. כותבים בעברית מה רוצים, והוא בונה. את הקוד עצמו לא חייבים לראות בכלל.</p>

            <h2>שלושה כלים בדימוי אחד</h2>
            {duo([
                ("קרסר", "שולחן עבודה של נגר", "כל הכלים מסודרים מולכם, ויש עוזר שמגיש ומציע. עדיין אתם ליד השולחן ורואים כל קרש."),
                ("קלוד קוד", "קבלן שמזמינים הביתה", "אומרים לו מה רוצים, הוא בונה, ואז מראה לכם את התוצאה ושואל מה לשנות."),
            ])}
            <p>קודקס דומה יותר לקבלן מאשר לשולחן עבודה: גם אותו מבקשים, וגם הוא כותב את הקוד. ההבדל הגדול הוא החברה שמאחוריו והבינה המלאכותית שהוא משתמש בה.</p>

            <h2>מה ההבדל בין קלוד קוד, קודקס וקרסר</h2>
            {table(["", "קלוד קוד", "קודקס", "קרסר"], [
                ["החברה", "Anthropic", "OpenAI", "Cursor"],
                ["מה זה", "עוזר שבונה לפי בקשה", "עוזר שבונה לפי בקשה", "עורך קוד עם עוזר מובנה"],
                ["מה במרכז המסך", "השיחה איתו", "השיחה איתו", "הקוד"],
                ["איפה מקבלים", "כלול במנוי Claude בתשלום", "דרך OpenAI", "מנוי נפרד של Cursor"],
                ["מתאים למי שלא מתכנת?", "כן, זה מה שאנחנו מלמדים", "אפשר, אבל אין לו קורס בעברית אצלנו", "פחות. רואים הרבה קוד מהרגע הראשון"],
            ])}
            <p class="art-src">על קלוד קוד: לפי <a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">התיעוד הרשמי</a> ו<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים</a>, נבדק ב-28 בנובמבר 2026. מחירים ותנאים של קודקס וקרסר משתנים לעיתים קרובות, ולכן בודקים אותם באתר שלהם.</p>

            <h2>איפה עובדים עם קלוד קוד</h2>
            {rows_html([
                ("אפליקציה במחשב", "Mac או Windows. הכול בלחיצות, ודורש מנוי בתשלום"),
                ("בדפדפן", "⟦go:claude.ai/code⟧, בלי להתקין כלום"),
                ("בטלפון", "האפליקציה של קלוד ל-iPhone ול-Android"),
                ("בתוך עורך קוד", "תוסף ל-VS Code ול-JetBrains, ואפשר להתקין אותו גם בתוך קרסר"),
                ("בטרמינל", "חלון פקודות שחור. למתכנתים"),
            ])}
            <p>מי שכבר עובד בקרסר לא חייב לבחור. בתיעוד של Anthropic יש כפתור התקנה ייעודי לקרסר (<a href="https://code.claude.com/docs/en/vs-code" target="_blank" rel="noopener">מקור</a>), כך שאפשר להפעיל את קלוד קוד בתוך קרסר.</p>

            <h2>כמה עולה כל אחד</h2>
            {plans([
                ("Free", "0$", "קלוד בלי קלוד קוד", False),
                ("Pro", "20$", "לחודש (17$ בתשלום שנתי)", True),
                ("Max", "100$", "לחודש, הרבה יותר שימוש", True),
                ("Ultra", "200$", "לחודש, הכי הרבה שימוש", True),
            ])}
            <p>אלה המחירים של קלוד קוד, נכון ל-28 בנובמבר 2026 (<a href="https://claude.com/pricing" target="_blank" rel="noopener">מקור</a>). קודקס מגיע דרך OpenAI וקרסר דרך מנוי משלו, ואת המחירים שלהם לא הכנסנו כי הם לא במקורות שבדקנו. כל הפרטים על קלוד קוד: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>מה מתאים למי</h2>
            {rows_html([
                ("לא יודעים לתכנת ורוצים אתר לעסק", "קלוד קוד באפליקציה במחשב. מבקשים בעברית ובודקים את התוצאה"),
                ("כבר עובדים עם ChatGPT ומשלמים עליו", "שווה לנסות את קודקס, שמגיע מאותה חברה"),
                ("מתכנתים שרוצים לראות כל שורה", "קרסר, או קלוד קוד בתוך קרסר"),
                ("רוצים ללמוד בעברית, צעד אחרי צעד", 'קלוד קוד, כי עליו בנוי <a href="course.html">הקורס החינמי שלנו</a>'),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> קלוד קוד, כי בשבילו לא צריך לקרוא קוד, והוא כלול באותו מנוי של קלוד שמשמש גם לצ'אט.</div>

            <h2>איך מתחילים עם קלוד קוד</h2>
            {rows_html([
                ("1. פותחים חשבון", '<a href="guide-3.html">איך פותחים חשבון קלוד</a>'),
                ("2. בוחרים מנוי", "Pro מספיק כדי להתחיל"),
                ("3. מתקינים", '<a href="guide-4.html">התקנת קלוד קוד במחשב</a>'),
                ("4. כותבים בקשה ראשונה", '<a href="guide-18.html">איך כותבים פרומפט לקלוד קוד</a>'),
            ])}
            <p>לשיטה שבה מתארים במילים מה רוצים והבינה המלאכותית בונה, קוראים <a href="article-vibe-coding.html">וייב קודינג</a>. היא עובדת עם שלושת הכלים, אבל הכי טבעית בקלוד קוד.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה ההבדל בין קודקס לקלוד קוד?", "שניהם עוזרים שבונים לפי בקשה. קודקס של OpenAI ועובד עם הבינה המלאכותית שלה, וקלוד קוד של Anthropic ועובד עם קלוד."),
                ("קלוד קוד או קרסר, מה עדיף למתחילים?", "למי שלא מתכנת, קלוד קוד. בקרסר הקוד הוא מרכז המסך, ובקלוד קוד מרכז המסך הוא השיחה."),
                ("אפשר להשתמש בקלוד קוד בתוך קרסר?", 'כן. התוסף של קלוד קוד מותקן גם בקרסר, לפי <a href="https://code.claude.com/docs/en/vs-code" target="_blank" rel="noopener">התיעוד של Anthropic</a>.'),
                ("מה זה קרסר?", "עורך קוד: תוכנה שבה רואים ועורכים את הקבצים של אתר או אפליקציה. יש בו עוזר בינה מלאכותית שכותב ומתקן קוד."),
                ("מה זה קודקס?", "כלי התכנות של OpenAI, החברה שעשתה את ChatGPT. מבקשים ממנו משימה והוא כותב את הקוד."),
                ("קלוד קוד בחינם?", 'לא. הוא כלול רק במנויים בתשלום, מ-20$ לחודש. <a href="article-claude-code-price.html">כל המחירים</a>.'),
            ])}
            <p class="more-link">מתלבטים גם לגבי כלי שבונה באתר שלו? <a href="article-claude-code-vs-base44.html">קלוד קוד או Base44</a>.</p>
            <p class="more-link">אפשר גם בדפדפן, בלי התקנה: <a href="article-claude-code-online.html">קלוד קוד אונליין</a>. ובאפליקציה: <a href="article-claude-code-vs-claude-chat.html">איפה לשונית Code</a>.</p>
            <p class="more-link">רוצים להבין קודם את הכלי עצמו? <a href="article-what-is-claude-code.html">מה זה קלוד קוד, בהסבר פשוט</a>. ואם כבר בחרתם: <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב מההתחלה</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">Claude Code overview</a>, <a href="https://code.claude.com/docs/en/vs-code" target="_blank" rel="noopener">Claude Code in VS Code</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>. נבדק ב-28 בנובמבר 2026.</p>"""
,
    seo_title="קלוד קוד, קודקס או קרסר? מה ההבדל, בעברית פשוטה",
    lead="שלושתם כותבים קוד בשבילכם. קלוד קוד וקודקס הם עוזרים שבונים לפי בקשה, וקרסר הוא עורך קוד עם עוזר בפנים. למי שלא מתכנת, קלוד קוד הכי פשוט.",
    visual=ILL_VS,
    date="28 בנובמבר 2026",
)

build_article(
    "article-claude-code-not-working.html",
    "קלוד קוד לא עובד? הבעיות הנפוצות ואיך פותרים אותן",
    "קלוד קוד לא עובד, נתקע או מציג שגיאה? מה אומרות ההודעות הנפוצות (מגבלה, Overloaded, התחברות, Windows) ומה עושים בכל מקרה, בעברית פשוטה.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>ברוב המקרים קלוד קוד לא שבור. או שנגמרה המכסה של המנוי והיא תחזור בשעה שכתובה בהודעה, או שהשרתים של Anthropic עמוסים לכמה דקות.</p>
            <p>מה שעושים: קוראים את ההודעה האדומה, מוצאים אותה בטבלה שבהמשך, ועושים מה שכתוב לידה. לרוב זה לחכות, להתחבר מחדש או לפתוח שיחה חדשה.</p>

            <h2>קודם בודקים: זה אצלכם או אצל Anthropic</h2>
            {duo([
                ("אצל Anthropic", "נופל אצל כולם", "נכנסים ל-⟦go:status.claude.com⟧. אם יש שם תקלה, אין מה לתקן אצלכם. מחכים שזה יחזור."),
                ("אצלכם", "נופל רק לכם", "באתר הכול ירוק? אז הבעיה במחשב, בחשבון או במנוי, ואת זה פותרים לבד עם הטבלה שבהמשך."),
            ])}
            <p>זה כמו הפסקת חשמל: לפני שקוראים לחשמלאי, מציצים אם גם אצל השכנים חושך.</p>

            <h2>ההודעה במסך ומה עושים</h2>
            {table(["מה כתוב", "מה זה אומר", "מה עושים"], [
                ['<span dir="ltr">You&#39;ve hit your session limit · resets 3:45pm</span>', "נגמרה כמות העבודה של 5 השעות", "מחכים לשעה שכתובה. אפשר לסמן Auto-continue when limits reset, והוא ימשיך לבד"],
                ['<span dir="ltr">weekly limit</span>', "נגמרה הכמות של כל השבוע", "מחכים לאיפוס השבועי, או עוברים למנוי גדול יותר"],
                ['<span dir="ltr">529 Overloaded</span>', "השרתים עמוסים עכשיו. זה לא המכסה שלכם, ולא יורד ממנה", "מחכים כמה דקות ושולחים שוב, או מחליפים מודל"],
                ['<span dir="ltr">500 Internal server error</span>', "תקלה אצל Anthropic", "בודקים ב-⟦go:status.claude.com⟧, מחכים ושולחים שוב"],
                ['<span dir="ltr">OAuth / session expired / Please run /login</span>', "פג תוקף ההתחברות, כמו כרטיס כניסה שנגמר", "מתנתקים, סוגרים את קלוד, פותחים ומתחברים שוב"],
                ['<span dir="ltr">requires either Git for Windows or PowerShell</span>', "ב-Windows חסרה תוכנה שקלוד קוד צריך כדי להריץ פקודות", 'מתקינים Git for Windows מ-<a href="https://git-scm.com" target="_blank" rel="noopener">git-scm.com</a> ופותחים את קלוד מחדש'],
            ])}
            <p class="art-src">ההודעות והפתרונות לפי <a href="https://code.claude.com/docs/en/errors" target="_blank" rel="noopener">רשימת השגיאות</a> ו<a href="https://code.claude.com/docs/en/troubleshooting" target="_blank" rel="noopener">דף התקלות</a> של Anthropic, נבדק ב-29 בנובמבר 2026. אצלכם השעה והניסוח יכולים להיות קצת אחרים.</p>
            <p>מה זה בדיוק מגבלת 5 שעות, ואיפה רואים כמה נשאר: <a href="guide-11.html">כמה נשאר מהמנוי</a>.</p>

            <h2>אין לשונית Code, או שקלוד קוד לא נפתח</h2>
            {rows_html([
                ("יש לכם מנוי Free", 'קלוד קוד לא כלול בחינמי. צריך מנוי בתשלום, מ-20$ לחודש. <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>'),
                ("נכנסתם עם מייל אחר", "המנוי שייך למייל אחד. מתנתקים ומתחברים עם המייל שעליו שילמתם"),
                ("פתחתם את קלוד בדפדפן", 'הלשונית Code נמצאת באפליקציה למחשב. <a href="guide-4.html">איך מתקינים את האפליקציה</a>'),
                ("אחרי עדכון משהו השתנה", "סוגרים את האפליקציה לגמרי ופותחים מחדש. אם לא עזר, מורידים את הגרסה האחרונה מ-⟦go:claude.com/download⟧ ומתקינים מעליה"),
            ])}

            <h2>נתקע, איטי או שוכח מה ביקשתם</h2>
            <p>שיחה ארוכה מאוד היא כמו תיק גב שמכניסים אליו עוד ועוד דברים: בסוף קשה למצוא בו משהו. קלוד קוד מתחיל להיות איטי ולשכוח הוראות מההתחלה.</p>
            {rows_html([
                ("כותבים <bdi dir=\"ltr\">/compact</bdi>", "קלוד מסכם את השיחה עד עכשיו וממשיך מהסיכום. כמו לרוקן את התיק ולהשאיר רק מה שצריך"),
                ("פותחים שיחה חדשה", "לכל משימה חדשה. הקבצים נשארים בפרויקט, רק השיחה מתחילה נקייה"),
                ("עוצרים ומנסחים מחדש", "נתקע באותה טעות? לוחצים עצור וכותבים מה בדיוק לא עובד, במקום \"זה עדיין לא עובד\""),
            ])}

            <h2>בנה משהו אחר ממה שביקשתם</h2>
            <p>זו לא תקלה. קלוד קוד בנה את מה שהוא הבין מההודעה שלכם. "תבנה לי אתר" מביא אתר כללי. "דף לנגרייה, עם תמונות עבודות וטופס יצירת קשר" מביא משהו קרוב למה שרציתם.</p>
            <p>מתקנים באותה שיחה: "הכותרת גדולה מדי", "תוריד את החלק של המחירים". איך כותבים בקשה טובה מההתחלה: <a href="article-what-is-prompt.html">מה זה פרומפט ואיך כותבים פרומפט טוב</a>, ולבנייה של אתר: <a href="guide-18.html">איך כותבים פרומפט לקלוד קוד</a>.</p>

            <h2>כשכלום לא עזר</h2>
            {rows_html([
                ("1. כותבים <bdi dir=\"ltr\">/doctor</bdi>", "קלוד קוד בודק את עצמו: ההתקנה, ההגדרות וההרחבות. הוא מציע תיקונים ומתקן אחרי שתאשרו"),
                ("2. מתנתקים ומתחברים", "כותבים <bdi dir=\"ltr\">/logout</bdi>, סוגרים, פותחים ומתחברים שוב. אם זה חוזר כל יום, בודקים שהשעה במחשב נכונה"),
                ("3. מדווחים ל-Anthropic", "כותבים <bdi dir=\"ltr\">/feedback</bdi> ומתארים מה קרה. ההודעה מגיעה ישר אליהם"),
                ("4. בעיה בתשלום או בחשבון", 'פונים לתמיכה של Anthropic דרך <a href="https://support.claude.com" target="_blank" rel="noopener">support.claude.com</a>'),
            ])}
            <div class="note-box"><b>מה אנחנו עושים:</b> קודם ⟦go:status.claude.com⟧, אחר כך קוראים את ההודעה עד הסוף. ברוב הפעמים התשובה כתובה בה, כולל השעה שבה אפשר להמשיך.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("למה קלוד לא עובד לי?", "בדרך כלל אחד משלושה: נגמרה המכסה (כתובה בהודעה שעת החזרה), השרתים עמוסים (מחכים כמה דקות), או שההתחברות פגה (מתנתקים ומתחברים שוב)."),
                ("איך יודעים אם קלוד קוד נפל היום?", "נכנסים ל-⟦go:status.claude.com⟧. שם Anthropic מפרסמת תקלות בזמן אמת. אם הכול ירוק שם, הבעיה אצלכם."),
                ("למה קלוד קוד לא עובד במנוי החינמי?", 'כי הוא לא כלול בו. קלוד קוד מגיע רק במנויים בתשלום, מ-20$ לחודש. <a href="article-claude-code-price.html">כל המחירים</a>.'),
                ("הודעת Overloaded מורידה לי מהמכסה?", "לא. לפי Anthropic זה עומס זמני אצלם, והוא לא נספר במגבלת השימוש שלכם."),
                ("מתי המגבלה מתאפסת?", 'השעה כתובה בהודעה עצמה. מגבלת 5 שעות מתחילה מההודעה הראשונה, ויש גם מגבלה שבועית. <a href="guide-11.html">איך רואים כמה נשאר</a>.'),
                ("קלוד קוד הפסיק לעבוד אחרי עדכון. מה עושים?", "סוגרים את האפליקציה לגמרי ופותחים מחדש. לא עזר? מורידים את הגרסה האחרונה ומתקינים מעליה. הפרויקטים לא נמחקים."),
            ])}
            <p class="more-link">עוד לא התחלתם? <a href="article-what-is-claude-code.html">מה זה קלוד קוד, בהסבר פשוט</a>, <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב מההתחלה</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/troubleshooting" target="_blank" rel="noopener">Troubleshooting</a>, <a href="https://code.claude.com/docs/en/errors" target="_blank" rel="noopener">Error reference</a>, <a href="https://code.claude.com/docs/en/troubleshoot-install" target="_blank" rel="noopener">Troubleshoot installation and login</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>. נבדק ב-29 בנובמבר 2026.</p>"""
,
    seo_title="קלוד קוד לא עובד? הבעיות הנפוצות ואיך פותרים אותן",
    lead="ברוב המקרים קלוד קוד לא שבור: נגמרה המכסה, השרתים עמוסים או שההתחברות פגה. מה כל הודעה אומרת, ומה עושים בכל מקרה.",
    visual=ILL_FIX,
    date="29 בנובמבר 2026",
)

build_article(
    "article-what-is-mcp.html",
    "מה זה MCP? הסבר פשוט, בלי לדעת לתכנת",
    "מה זה MCP (Model Context Protocol) בעברית פשוטה: איך הוא מחבר את קלוד ל-Gmail, Notion ו-GitHub, מה ההבדל בינו לבין סקיל, והאם זה עולה כסף.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>MCP (Model Context Protocol) הוא שפה אחידה שדרכה קלוד מתחבר לשירותים אחרים, כמו Gmail, יומן, Notion או GitHub. אחרי החיבור קלוד לא רק מדבר איתכם: הוא קורא שם, כותב שם ועושה שם פעולות בשבילכם.</p>
            <p>Anthropic, החברה שבנתה את קלוד, פרסמה את MCP בנובמבר 2024 כתקן פתוח, כלומר כל אחד יכול להשתמש בו. היום גם חברות AI אחרות עובדות איתו.</p>

            <h2>איך זה עובד: שקע אחד לכל השירותים</h2>
            <p>פעם לכל טלפון היה מטען משלו. היום יש USB-C, וכבל אחד מתאים כמעט לכל מכשיר. Anthropic עצמה משתמשת בדימוי הזה: MCP הוא ה-USB-C של הבינה המלאכותית.</p>
            {rows_html([
                ("הצד של קלוד", "קלוד יודע &quot;לדבר MCP&quot;. זה הצד של השקע"),
                ("הצד של השירות", "Notion, Canva, Figma, GitHub ועוד בונים &quot;תקע&quot; שמתאים לשקע. לתקע הזה קוראים שרת MCP (MCP server)"),
                ("החיבור", "מתחברים פעם אחת עם החשבון שלכם בשירות ומאשרים. מעכשיו קלוד יכול לעבוד שם"),
            ])}
            <p>בלי MCP, כל חברה הייתה צריכה לבנות חיבור מיוחד לכל כלי AI בנפרד. עם MCP, שירות בונה תקע אחד, והוא עובד עם כל מי שיש לו את השקע.</p>

            <h2>מה זה MCP בבינה מלאכותית</h2>
            <p>בעולם ה-AI, MCP הוא כלל אחד שכל הצדדים מסכימים עליו: איך מבקשים מכלי לעשות פעולה ואיך הוא עונה. כמו שכולם מסכימים איך נראה שקע חשמל, ככה כלי AI ושירות מסכימים איך מדברים. המילה &quot;פרוטוקול&quot; אומרת בדיוק את זה: סדר דיבור קבוע.</p>

            <h2>MCP וקונקטורים: אותו דבר בשני שמות</h2>
            <p>באתר של קלוד ובאפליקציה לא תמצאו כפתור שנקרא MCP. שם קוראים לזה Connectors (קונקטורים, חיבורים). קונקטור הוא שרת MCP שמישהו כבר הכין, ומחברים אותו בכמה לחיצות.</p>
            {duo([
                ("למתחילים", "קונקטור", "בוחרים שירות מהרשימה, לוחצים Connect ומאשרים. בלי שום קוד. זה מה שרוב האנשים צריכים."),
                ("למי שרוצה יותר", "שרת MCP בהתאמה אישית", "שירות שלא מופיע ברשימה מוסיפים לפי כתובת שהשירות נותן. בתוכנית החינמית אפשר להוסיף רק אחד כזה."),
            ])}
            <p>איפה זה במסך ואיך מחברים, צעד אחרי צעד: <a href="guide-13.html">חיבור לשירותים (Connectors)</a> ו<a href="guide-17.html">מחברים קונקטור ומשתמשים בו</a>.</p>

            <h2>מה אפשר לעשות עם MCP</h2>
            {table(["מחברים את", "ואז אפשר לבקש מקלוד"], [
                ["Gmail", "&quot;תסכם לי את המיילים מהיום ותכתוב טיוטת תשובה ללקוח&quot;"],
                ["Google Calendar", "&quot;מתי יש לי שעה פנויה ביום חמישי?&quot;"],
                ["Google Drive", "&quot;תמצא את הצעת המחיר ששלחתי לנגרייה ותעדכן בה את המחיר&quot;"],
                ["Notion", "&quot;תוסיף לרשימת המשימות שלי את מה שסיכמנו בשיחה&quot;"],
                ["GitHub", "&quot;תשמור את האתר שבנינו&quot;. כך קלוד קוד שומר לכם את הפרויקטים"],
                ["Canva או Figma", "&quot;תכין לי עיצוב לפוסט על המבצע&quot;"],
            ])}
            <p>החיבור עובד עם החשבון שלכם. קלוד רואה רק את מה שאתם רואים בשירות, ולא יותר.</p>

            <h2>MCP, סקיל או פלאגין</h2>
            <p>שלושת השמות האלה מופיעים זה ליד זה בהגדרות, ובקלות מתבלבלים ביניהם.</p>
            {table(["מה זה", "דימוי", "מה זה נותן לקלוד"], [
                ["MCP / קונקטור", "מפתח לחשבון שלכם בשירות אחר", "גישה: לקרוא ולפעול ב-Gmail, ביומן או ב-GitHub"],
                ['<a href="guide-14.html">סקיל (Skill)</a>', "מדריך עבודה של מומחה", "ידע: איך לעשות משימה מסוימת טוב. בלי גישה לשום חשבון"],
                ['<a href="guide-15.html">פלאגין (Plugin)</a>', "ארגז כלים", "כמה סקילים וחיבורים יחד, בהתקנה אחת"],
            ])}
            <p>אילו סקילים שווה להוסיף: <a href="article-claude-skills.html">10 סקילים שכדאי להתקין בקלוד</a>. סקירה של שלושת הסוגים במקום אחד: <a href="guide-12.html">תוספות: איפה מוסיפים יכולות</a>.</p>

            <h2>איך מחברים MCP לקלוד</h2>
            {rows_html([
                ("1. פותחים את ההגדרות", "באתר או באפליקציה: Customize ← Connectors"),
                ("2. בוחרים שירות", "בלשונית Discover מחפשים את השירות, למשל Gmail, ולוחצים Connect"),
                ("3. מאשרים", "נפתח חלון של השירות עצמו. מתחברים עם החשבון שלכם ומאשרים"),
                ("4. מבקשים", "חוזרים לשיחה וכותבים בקשה רגילה. קלוד ישתמש בחיבור לבד כשצריך"),
            ])}
            <p>עובדים בקלוד קוד? שם אפשר לבקש בעברית "תחבר את Notion דרך MCP", וקלוד קוד יריץ את פקודת החיבור בעצמו. כדי לראות מה מחובר ואם זה עובד, כותבים <bdi dir="ltr">/mcp</bdi>.</p>

            <h2>מה זה MCP בקלוד קוד</h2>
            <p>גם בקלוד קוד (Claude Code) MCP הוא אותו שקע. ההבדל הוא שאפשר לחבר שרת בפקודה אחת, והיא נראית כך:</p>
            <p><bdi dir="ltr">claude mcp add --transport http notion https://mcp.notion.com/mcp</bdi></p>
            <p>לא חייבים להקליד אותה: מספיק לכתוב לקלוד קוד &quot;תחבר את Notion דרך MCP&quot;. לבדיקה מה מחובר כותבים <bdi dir="ltr">/mcp</bdi>. עוד על הכלי: <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.</p>

            <h2>על מה לשים לב</h2>
            {rows_html([
                ("מחברים רק ממקור מוכר", "Anthropic כותבת במפורש: להתחבר רק לשרתים שסומכים עליהם. שרת שאתם לא מכירים מקבל גישה לחשבון שלכם"),
                ("קונקטורים רשמיים קודם", "מה שמופיע ב-Discover עבר בדיקה של Anthropic. שרת בהתאמה אישית לא נבדק על ידם"),
                ("תוכן מבחוץ יכול להטעות", "שרת שמביא דפים מהאינטרנט יכול להביא גם הוראות זדוניות שמסתתרות בטקסט. קוראים מה קלוד עומד לעשות לפני שמאשרים"),
                ("מנתקים מה שלא צריך", "באותו מסך אפשר לנתק כל חיבור בלחיצה"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים מקונקטור רשמי אחד שאתם משתמשים בו כל יום, בדרך כלל Gmail או היומן, ורק אחרי שזה עובד מוסיפים עוד.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה MCP server?", "זה הצד של השירות: התוכנה ש-Notion, GitHub או כל שירות אחר בונה כדי שקלוד יוכל להתחבר אליו. בקלוד קוראים לשרתים המוכנים קונקטורים."),
                ("מה זה mcp בקיצור?", "זה קיצור של Model Context Protocol, שקע אחיד שדרכו קלוד מתחבר לשירותים כמו Gmail, יומן או GitHub."),
                ("מה זה MCP בקלוד קוד?", "אותו שקע, בטרמינל. מחברים שרת עם הפקודה <bdi dir=\"ltr\">claude mcp add</bdi> או מבקשים מקלוד קוד לחבר אותו, ובודקים עם <bdi dir=\"ltr\">/mcp</bdi>."),
                ("MCP עולה כסף?", 'הפרוטוקול עצמו חינמי ופתוח. קונקטורים עובדים בכל התוכניות של קלוד, גם בחינמית. בתוכנית החינמית אפשר להוסיף רק שרת אחד בהתאמה אישית. חלק מהשירותים עצמם בתשלום. <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.'),
                ("מה ההבדל בין MCP לקונקטור?", "אין הבדל אמיתי. MCP הוא השם של השיטה, וקונקטור הוא חיבור מוכן שבנוי בשיטה הזאת ומופיע ברשימה בקלוד."),
                ("מה ההבדל בין MCP לסקיל?", 'סקיל הוא ידע: הוא מלמד את קלוד איך לעבוד. MCP הוא חיבור: הוא נותן לקלוד גישה לחשבון שלכם בשירות אחר. <a href="guide-14.html">מה זה סקיל</a>.'),
                ("צריך לדעת לתכנת כדי להשתמש ב-MCP?", "לא. מחברים קונקטור בלחיצה ומאשרים. רק מי שבונה שרת MCP חדש בעצמו צריך לתכנת."),
                ("MCP עובד ב-Windows וב-Mac?", "כן. קונקטורים עובדים באתר של קלוד, באפליקציה ל-Windows ול-Mac ובקלוד קוד."),
            ])}
            <p class="more-link">חיבור לפייסבוק: <a href="article-claude-meta-ads.html">קמפיין ממומן עם קלוד</a>.</p>
            <p class="more-link">דוגמה לחיבור כזה: <a href="article-search-console-mcp.html">Search Console MCP, נתוני החיפוש של האתר בשיחה עם AI</a>.</p>
            <p class="more-link">עוד לא התחלתם? <a href="article-what-is-claude-code.html">מה זה קלוד קוד, בהסבר פשוט</a>, <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב מההתחלה</a>.</p>
            <p class="art-src">מקורות: <a href="https://www.anthropic.com/news/model-context-protocol" target="_blank" rel="noopener">Introducing the Model Context Protocol</a>, <a href="https://claude.com/resources/articles/what-is-model-context-protocol" target="_blank" rel="noopener">What is Model Context Protocol</a>, <a href="https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp" target="_blank" rel="noopener">Custom connectors using remote MCP</a>, <a href="https://code.claude.com/docs/en/mcp" target="_blank" rel="noopener">Claude Code MCP</a>. נבדק ב-29 בנובמבר 2026.</p>"""
,
    seo_title="מה זה MCP? הסבר פשוט בעברית, ואיך מחברים אותו לקלוד",
    lead="MCP הוא שקע אחיד שדרכו קלוד מתחבר ל-Gmail, ליומן, ל-Notion ול-GitHub ועובד שם בשבילכם. מה זה, במה זה שונה מסקיל, ואיך מחברים בלי קוד.",
    visual=ILL_MCP,
    date="24 בדצמבר 2026",
)

build_article(
    "article-website-online.html",
    "איך מעלים אתר לאוויר עם קלוד קוד",
    "איך מעלים אתר לאוויר, גם בחינם: דף אחד מפרסמים ישר מקלוד בלחיצה, ואתר שלם קלוד קוד מעלה דרך GitHub לשרת. מה כל דרך עולה ומה אתם צריכים לעשות.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>להעלות אתר לאוויר זה לשים את הקבצים שלו על שרת, מחשב שדולק כל הזמן ומחובר לאינטרנט, ולקבל כתובת שכל אחד יכול לפתוח. עם קלוד קוד (Claude Code) לא עושים את זה ביד: כותבים לו "תעלה את האתר לאוויר", והוא עושה את השלבים.</p>
            <p>דף אחד אפשר לפרסם ישר מקלוד, בלחיצה ובלי לשלם על אחסון. אתר שלם של עסק מעלים דרך GitHub לשירות אחסון.</p>

            <h2>מה זה אומר &quot;להעלות לאוויר&quot;</h2>
            <p>אתר שקלוד בנה לכם הוא כמו מכתב שמונח במגירה: הוא קיים, אבל רק אתם רואים אותו. להעלות אותו לאוויר זה לתלות אותו על לוח מודעות בכיכר העיר.</p>
            {rows_html([
                ("שרת", "לוח המודעות. מחשב שדולק 24 שעות ביממה ומראה את האתר לכל מי שנכנס"),
                ("כתובת (דומיין)", 'השלט שאומר איפה הלוח עומד, למשל <bdi dir="ltr">nagariya-dani.co.il</bdi>'),
                ("GitHub", "הארון שבו שמורים הקבצים של האתר. השרת לוקח אותם משם"),
                ("שירות אחסון", "החברה שמחזיקה את השרת בשבילכם. אתם לא קונים מחשב, רק מקום עליו"),
            ])}
            <p>עוד אין לכם GitHub? <a href="guide-5.html">פותחים חשבון GitHub</a> לוקח חמש דקות.</p>

            <h2>שלוש דרכים להעלות אתר</h2>
            {table(["הדרך", "מתאים ל", "כמה עולה"], [
                ["פרסום דף ישר מקלוד", "דף אחד: הזמנה לאירוע, מחשבון, דף מידע", "בלי תשלום נוסף, גם בתוכנית החינמית של קלוד"],
                ["GitHub ושירות אחסון", "אתר של כמה עמודים", "לרבים מהשירותים יש מסלול חינמי לאתר קטן. בודקים במחירון שלהם"],
                ['<a href="guide-20.html">4CODE</a>, מה שעושים בקורס', "אתר לעסק, עם ממשק בעברית", "בתשלום. חודש ראשון בחינם עם הקופון בפרק 20"],
            ])}

            <h2>הדרך הכי מהירה: דף אחד מקלוד</h2>
            <p>כשקלוד בונה לכם דף בצ'אט, הוא מופיע בחלון בצד. לחלון הזה קוראים Artifact. אפשר לשתף אותו בקישור ציבורי:</p>
            {rows_html([
                ("מבקשים דף", "למשל: &quot;תבנה לי דף הזמנה ליום הולדת 40 של אבא, עם תאריך, כתובת וכפתור לווייז&quot;"),
                ("פותחים את הדף", "הוא מופיע בצד השיחה"),
                ("לוחצים Share", "תחת Who has access בוחרים Anyone with the link. בדפים ישנים הכפתור נקרא Publish"),
                ("מעתיקים ושולחים", "מי שמקבל את הקישור פותח את הדף, ברוב המקרים בלי חשבון בקלוד"),
            ])}
            {duo([
                ("טוב בשביל", "דף אחד לשתף", "הזמנה, מחשבון, רשימת מחירים או משחק קטן. מוכן תוך דקה."),
                ("לא מתאים ל", "אתר של עסק", "זה דף אחד בלי מערכת מאחור, ככה שטופס לא שומר פניות. אין כתובת משלכם, ואת השיתוף משנים רק באתר או באפליקציה למחשב, לא בטלפון."),
            ])}

            <h2>אתר שלם: GitHub ושירות אחסון</h2>
            <p>כאן קלוד קוד עושה את רוב העבודה. אתם רק אומרים לאן להעלות ומאשרים.</p>
            {rows_html([
                ("האתר שמור ב-GitHub", 'קלוד קוד שומר שם את הקבצים בזמן שהוא בונה. איך מחברים: <a href="guide-19.html">חיבור GitHub לקלוד ובנייה ראשונה</a>'),
                ("פותחים חשבון בשירות אחסון", "Vercel, Netlify, GitHub Pages או 4CODE. את ההרשמה עושים אתם, כי זה החשבון שלכם"),
                ("מבקשים מקלוד קוד", "&quot;תעלה את האתר ל-Vercel ותן לי את הכתובת&quot;. מה שלא ברור לו, הוא ישאל"),
                ("מאשרים", "קופץ חלון התחברות או קוד במייל. מאשרים, וקלוד קוד ממשיך"),
                ("פותחים את הכתובת", "בודקים בטלפון ובמחשב שהאתר נראה טוב"),
            ])}
            <p>ל-Vercel יש תוסף רשמי לקלוד קוד: אחרי שמתקינים אותו, כותבים <bdi dir="ltr">/deploy</bdi> והאתר עולה. מה זה תוסף: <a href="guide-15.html">פלאגינים לקלוד קוד</a>.</p>

            <h2>מה קלוד קוד עושה ומה נשאר לכם</h2>
            {table(["קלוד קוד עושה", "אתם עושים"], [
                ["מכין את הקבצים ושומר אותם ב-GitHub", "פותחים חשבון בשירות האחסון"],
                ["מריץ את פקודות ההעלאה", "מאשרים התחברות, סיסמה או קוד במייל"],
                ["קורא שגיאות ומתקן אותן", "משלמים, אם בחרתם מסלול בתשלום"],
                ["בודק שהאתר נפתח ומחזיר כתובת", "קונים כתובת משלכם, אם רוצים"],
            ])}
            <p>נתקע באמצע? <a href="article-claude-code-not-working.html">קלוד קוד לא עובד: הבעיות הנפוצות</a>.</p>

            <h2>כתובת משלכם</h2>
            <p>בהתחלה האתר מקבל כתובת חינמית של שירות האחסון, שמסתיימת בשם של השירות. זה מספיק כדי לבדוק ולשלוח לחברים.</p>
            <p>לעסק כדאי כתובת משלכם, כמו <bdi dir="ltr">nagariya-dani.co.il</bdi>. קונים אותה פעם בשנה, ואז מבקשים מקלוד קוד להסביר בדיוק מה להעתיק ולאן כדי שהכתובת תפנה לאתר. עוד על הצעד הזה: <a href="guide-24.html">השלב הבא אחרי שהאתר באוויר</a>.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> לדף אחד שרוצים לשלוח, Share מקלוד. לאתר של עסק, GitHub ו-4CODE כמו בקורס, כי מחברים פעם אחת וכל שינוי עולה לבד.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("איך מעלים אתר לאינטרנט בחינם?", "דף אחד: בונים אותו בקלוד ולוחצים Share או Publish, גם בתוכנית החינמית. אתר שלם: שומרים ב-GitHub ומעלים לשירות אחסון שיש לו מסלול חינמי. את ההעלאה עצמה קלוד קוד עושה."),
                ("כמה עולה להעלות אתר לאינטרנט?", 'האחסון לאתר קטן יכול להיות חינמי. כתובת משלכם קונים בנפרד, פעם בשנה. קלוד קוד עצמו דורש מנוי בתשלום: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.'),
                ("מה זה GitHub Pages?", "שירות של GitHub שמעלה אתר לאוויר ישר מהריפו, כלומר מהתיקייה שבה שמור האתר. מתאים לאתר בלי מערכת מאחור, כמו אתר תדמית."),
                ("צריך לדעת לתכנת כדי להעלות אתר?", 'לא. כותבים לקלוד קוד בעברית מה רוצים, ומאשרים כשהוא מבקש. לשיטה הזאת קוראים <a href="article-vibe-coding.html">וייב קודינג</a>.'),
                ("אפשר להעלות אתר מהטלפון?", "את העבודה עם קלוד קוד אפשר לעשות גם מהאפליקציה לטלפון. את ההגדרות של שיתוף דף מקלוד משנים רק באתר או באפליקציה למחשב."),
                ("עשיתי שינוי והאתר לא התעדכן. למה?", "לפעמים לוקח דקה-שתיים עד שהשינוי עולה. אם עדיין לא, כותבים לקלוד קוד: &quot;השינוי לא מופיע באתר, תבדוק למה&quot;."),
            ])}
            <p class="more-link">רוצים לעשות את זה צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-20.html">פרק 20 במדריך: מעלים לאוויר</a>.</p>
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/9547008-share-artifacts" target="_blank" rel="noopener">Share artifacts</a>, <a href="https://code.claude.com/docs/en/artifacts" target="_blank" rel="noopener">Claude Code artifacts</a>, <a href="https://claude.com/marketplace/plugins/vercel" target="_blank" rel="noopener">Vercel plugin for Claude Code</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>. נבדק ב-30 בנובמבר 2026.</p>"""
,
    seo_title="איך מעלים אתר לאוויר? 3 דרכים עם קלוד קוד, גם בחינם",
    lead="דף אחד מפרסמים ישר מקלוד בלחיצה. אתר שלם קלוד קוד מעלה בשבילכם דרך GitHub לשרת. מה כל דרך עולה, ומה נשאר לכם לעשות.",
    visual=ILL_LIVE,
    date="30 בנובמבר 2026",
)

build_article(
    "article-claude-code-vs-cowork.html",
    "מה ההבדל בין קלוד קוד לקלוד Cowork",
    "מה זה Claude Cowork ומה ההבדל בינו לקלוד קוד: Cowork מקבל משימה ומחזיר טבלה, מצגת או דוח גמורים, קלוד קוד בונה אתרים ותוכנות. מה עולה, איפה עובדים ומה לבחור.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>קלוד קוד (Claude Code) בונה דברים: אתר, אפליקציה, מערכת. קלוד Cowork עושה בשבילכם עבודה משרדית: מסדר קבצים, ממלא טבלה, מכין מצגת או דוח.</p>
            <p>שניהם של Anthropic, שניהם עובדים לבד עד שהמשימה גמורה, והמנוי אחד: Pro ומעלה.</p>

            <h2>מה זה Claude Cowork</h2>
            <p>תחשבו על עוזר אישי שיושב ליד השולחן שלכם. לא שואלים אותו שאלה ומחכים לתשובה, אלא נותנים לו משימה: &quot;תעבור על 40 הקבלות בתיקייה ותכין לי טבלת הוצאות לפי חודש&quot;. הוא פותח את הקבצים, עובד, ומחזיר טבלה מוכנה.</p>
            <p>זה Cowork. לפי Anthropic, הוא בנוי על אותו מנוע כמו קלוד קוד, רק בלי טרמינל (חלון הפקודות השחור של המתכנתים) ובשביל עבודה שהיא לא תכנות.</p>
            {rows_html([
                ("קבצים במחשב", "באפליקציה למחשב הוא קורא וכותב קבצים, רק בתיקיות שחיברתם לו"),
                ("אפליקציות", 'מתחבר ליומן, למייל ולכלים אחרים דרך קונקטורים. <a href="guide-13.html">מה זה קונקטורים</a>'),
                ("משימות קבועות", "כותבים /schedule, והוא עושה את המשימה כל בוקר או כל שבוע, גם כשהמחשב כבוי"),
                ("Word, Excel, PowerPoint", "מחזיר קבצים אמיתיים, לא רק טקסט בצ'אט"),
                ("כמה דברים במקביל", "משימה גדולה מתפצלת לחלקים שרצים יחד: בזמן שהוא כותב טיוטה, הוא כבר מחפש חומר ומסדר קבצים"),
                ("דפדפן משלו", "כשצריך לפתוח אתר או למלא טופס, הוא פותח דפדפן נפרד בצד, לא את שלכם. בלי התחברויות ובלי לשונית שלכם. באפליקציה למחשב, במנויי Pro, Max, Ultra ו-Team"),
                ("בטלפון ובדפדפן", "אותה עבודה ממשיכה בין המחשב, האתר והטלפון, כי המשימות נשמרות בחשבון"),
            ])}
            <p>רואים כל צעד: איזה קובץ נפתח, באיזה כלי הוא משתמש, מה הוא החליט. אם הוא טועה בכיוון, עוצרים ומכוונים אותו.</p>
            <p>בספטמבר 2026 Anthropic איחדה את Cowork עם הצ'אט הרגיל. במנויים שכבר קיבלו את השינוי אין יותר כפתור נפרד. כותבים לקלוד בתיבה הרגילה, והוא מבין לבד אם זו שאלה או משימה.</p>

            <h2>ההבדל בטבלה</h2>
            {table(["", "קלוד קוד", "Cowork"], [
                ["בשביל מה", "לבנות אתר, אפליקציה או מערכת", "מסמכים, טבלאות, מצגות, מחקר, סידור קבצים"],
                ["מה מקבלים בסוף", "אתר שעובד באוויר", "קובץ: טבלה, מצגת, דוח"],
                ["איפה עובד", "בתיקייה של הפרויקט ובשרת", "בתיקיות שחיברתם ובאפליקציות שחיברתם"],
                ["איפה פותחים", "אפליקציה למחשב, דפדפן, טלפון, טרמינל", "אפליקציה למחשב, דפדפן, טלפון"],
                ["מנוי", "Pro ומעלה", "Pro ומעלה"],
            ])}
            <p>אותו מוח מאחורי שניהם. ההבדל הוא בארגז הכלים.</p>

            <h2>מתי משתמשים בכל אחד</h2>
            {duo([
                ("קלוד קוד", "כשרוצים שמשהו יעבוד", "אתר לעסק, דף נחיתה, מערכת תורים, מחשבון באתר. כל מה שאנשים אחרים ייכנסו אליו ויפעילו."),
                ("Cowork", "כשרוצים שמשהו ייעשה", "לסכם 15 קבצי PDF, להפוך קבלות לטבלה, להכין מצגת מהמסמך של ההנהלה, לסדר תיקיית הורדות עמוסה."),
            ])}
            <p>דוגמה: דני, נגר מחיפה, ביקש מקלוד קוד אתר עם גלריה וטופס. אחר כך ביקש מ-Cowork לקחת את כל הפניות מהחודש ולהכין טבלה של מי צריך הצעת מחיר. שתי משימות שונות, ואותו מנוי מכסה את שתיהן.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> קלוד קוד, כי בקורס בונים אתר ומעלים אותו לאוויר. את Cowork כדאי לנסות כשיש עבודה משרדית שחוזרת על עצמה.</div>

            <h2>כמה זה עולה</h2>
            {plans([
                ("Free", "0$", "צ'אט בלבד. בלי קלוד קוד ובלי Cowork", False),
                ("Pro", "20$ לחודש", "17$ בתשלום שנתי. שניהם כלולים", True),
                ("Max", "100$ לחודש", "פי 5 שימוש מ-Pro", True),
                ("Ultra", "200$ לחודש", "פי 10 שימוש שבועי מ-Pro", True),
            ])}
            <p>Anthropic כותבת במפורש ש-Cowork גומר את המכסה מהר יותר משיחה רגילה, כי משימה של כמה שלבים דורשת יותר עבודה. אותו דבר נכון לקלוד קוד. איפה רואים כמה נשאר: <a href="guide-11.html">כמה נשאר מהמנוי</a>. כל המנויים בפירוט: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>איפה זה במסך</h2>
            <p>שניהם נמצאים באותה אפליקציה של קלוד, שמורידים מ-<a href="https://claude.com/download" target="_blank" rel="noopener">claude.com/download</a>.</p>
            {rows_html([
                ("קלוד קוד", 'הלשונית Code. איך מתקינים ופותחים: <a href="guide-4.html">התקנת קלוד קוד</a>'),
                ("Cowork", "התיבה הרגילה של הצ'אט, אחרי האיחוד. אצל מי שעוד לא קיבל אותו, הלשונית Cowork"),
                ("תיקיות", "באפליקציה למחשב מחברים תיקייה, וקלוד עובד רק בתוכה"),
            ])}
            <p>תוסף (Plugin) שהתקנתם נשמר בחשבון ועובד גם בצ'אט, גם בקלוד קוד וגם ב-Cowork. <a href="guide-15.html">מה זה תוספים</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם Cowork בחינם?", "לא. Cowork זמין רק במנויים בתשלום: Pro, Max, Ultra, Team ו-Enterprise. במסלול החינמי יש צ'אט בלבד."),
                ("מה זה claude cowork בשורה אחת?", "עוזר של קלוד שנותנים לו משימה במקום שאלה. הוא עובד על הקבצים והאפליקציות שבחרתם, גם כשאתם לא מול המסך, ומחזיר קובץ גמור: טבלה, מצגת, דוח."),
                ("אפשר להשתמש ב-Cowork מהטלפון?", "כן, במנויי Pro, Max, Ultra ו-Team. המשימות רצות בענן ונשמרות בחשבון, אז מתחילים במחשב וממשיכים בטלפון."),
                ("מה ההבדל בין קלוד קוד לקלוד קוורק?", "Cowork, ואנשים מחפשים אותו גם כ'קוורק' או 'קו וורק'. קלוד קוד בונה אתרים ותוכנות, Cowork עושה משימות עם מסמכים, טבלאות ומצגות."),
                ("אפשר לבנות אתר עם Cowork?", 'אפשר לבקש ממנו דף פשוט, אבל אתר שעולה לאוויר ומתעדכן בונים עם קלוד קוד. <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.'),
                ("צריך לדעת לתכנת?", "לא בשביל אף אחד מהם. כותבים בעברית מה רוצים, ומאשרים כשהוא שואל."),
                ("Cowork יכול למחוק לי קבצים?", "הוא נוגע רק בתיקיות שחיברתם לו, ולפני מחיקה סופית של קובץ הוא חייב לבקש אישור."),
                ("Cowork עובד כשהמחשב כבוי?", "העבודה רצה על השרתים של Anthropic, ולכן משימות מתוזמנות ממשיכות גם כשהמחשב ישן. בשביל קבצים מהמחשב עצמו, האפליקציה צריכה להיות פתוחה."),
            ])}
            <p class="more-link">ההבדל בין קלוד הרגיל לקלוד קוד: <a href="guide-2.html">מתי משתמשים בקלוד ומתי בקלוד קוד</a>. עוד לא הכרתם את קלוד? <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a>.</p>
            <p class="more-link">רוצים לבנות אתר ראשון? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב מההתחלה</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/product/cowork" target="_blank" rel="noopener">Claude Cowork</a>, <a href="https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork" target="_blank" rel="noopener">Get started with Claude Cowork</a>, <a href="https://claude.com/resources/articles/cowork-is-now-claude" target="_blank" rel="noopener">Cowork and chat are now one Claude</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>. נבדק ב-1 בדצמבר 2026 ועודכן ב-25 בדצמבר 2026.</p>"""
,
    seo_title="Claude Cowork: מה זה, כמה עולה ומה ההבדל מקלוד קוד",
    lead="מה זה Claude Cowork: עוזר שנותנים לו משימה והוא מחזיר טבלה, מצגת או דוח גמורים. מה הוא עושה, כמה זה עולה ומה ההבדל מקלוד קוד.",
    visual=ILL_COWORK,
    date="25 בדצמבר 2026",
)

build_article(
    "article-claude-code-examples.html",
    "קלוד קוד דוגמאות: 10 דברים שאפשר לבנות בלי לדעת לתכנת",
    "קלוד קוד דוגמאות למי שלא מתכנת: אתר לעסק, יומן תורים, מחשבון הצעת מחיר ועוד. מה כותבים לו, מה מקבלים ומאיפה מתחילים.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>עם קלוד קוד (Claude Code) אפשר לבנות אתר לעסק, יומן תורים, מחשבון הצעת מחיר, טבלת תקציב, משחק לילדים ועוד, רק מתיאור בעברית. כותבים לו מה רוצים, והוא בונה את הקבצים בעצמו.</p>
            <p>הנה 10 דוגמאות, עם המשפט שכותבים לו בכל אחת.</p>

            <h2>10 דוגמאות לבנייה עם קלוד קוד</h2>
            {table(["מה בונים", "מה כותבים לקלוד קוד", "רמה"], [
                ["דף נחיתה לעסק", "&quot;דף לנגרייה: תמונות עבודות, שירותים, טלפון וטופס&quot;", "קל"],
                ["אתר תדמית", "&quot;אתר עם 4 עמודים: בית, אודות, עבודות, צור קשר&quot;", "קל"],
                ["מחשבון הצעת מחיר", "&quot;מחשבון לפרגולות: מכניסים מטרים ומקבלים מחיר&quot;", "קל"],
                ["טופס לוואטסאפ", "&quot;כפתור שפותח וואטסאפ עם הודעה מוכנה&quot;", "קל"],
                ["משחק לילדים", "&quot;משחק לתרגול לוח הכפל, עם נקודות וצליל&quot;", "קל"],
                ["תקציב משפחתי", "&quot;טבלה של הוצאות לפי חודש, עם גרף&quot;", "קל"],
                ["סידור קבצים", "&quot;תעבור על החשבוניות בתיקייה ותמיין לפי חודש&quot;", "קל"],
                ["יומן תורים", "&quot;לקוחות בוחרים יום ושעה, ואני רואה את כל התורים&quot;", "בינוני"],
                ["רשימת לקוחות", "&quot;מקום לשמור לקוחות, טלפונים ומה הזמינו&quot;", "בינוני"],
                ["גיבוי אוטומטי", '<a href="article-github-backup.html">גיבוי הפרויקטים ל-Google Drive כל לילה</a>', "בינוני"],
            ])}
            <p>&quot;בינוני&quot; אומר שצריך מקום לשמור מידע, כמו מחברת שהאתר כותב בה תורים או לקוחות. קלוד קוד מסדר גם את זה, רק שיש עוד כמה שאלות בדרך.</p>

            <h2>שלוש דוגמאות מקרוב</h2>
            {rows_html([
                (None, "דף נחיתה לנגרייה"),
                ("מה כותבים", "&quot;תבנה דף לנגרייה של דני בחיפה. למעלה תמונה של פרגולה וכותרת, אחר כך השירותים, ובסוף טופס. צבעים חמים של עץ.&quot;"),
                ("מה מקבלים", "דף אחד שנפתח בדפדפן, עם כל החלקים שביקשתם"),
                ("התיקון הראשון", "&quot;תגדיל את הכותרת ותוסיף כפתור וואטסאפ&quot;"),
                (None, "מחשבון הצעת מחיר"),
                ("מה כותבים", "&quot;מחשבון לפרגולות: בוחרים עץ או אלומיניום, מכניסים אורך ורוחב, ורואים מחיר. מטר עץ עולה 850 ש״ח.&quot;"),
                ("מה מקבלים", "שני שדות, כפתור בחירה ומחיר שמתעדכן תוך כדי הקלדה"),
                ("התיקון הראשון", "&quot;תוסיף כפתור שולח את ההצעה בוואטסאפ&quot;"),
                (None, "סידור חשבוניות"),
                ("מה כותבים", "&quot;בתיקייה הזאת יש 60 חשבוניות. תשנה לכל אחת את השם לתאריך ולשם הספק, ותמיין לתיקיות לפי חודש.&quot;"),
                ("מה מקבלים", "תיקייה מסודרת. לפני שהוא מוחק או מזיז משהו, הוא שואל"),
            ])}
            <p>שימו לב שבכל דוגמה יש פרטים: למי, מה מופיע, איך זה נראה. ככה כותבים בקשה טובה. <a href="article-what-is-prompt.html">מה זה פרומפט ואיך כותבים אחד טוב</a>.</p>

            <h2>מה בונים ב-Anthropic עצמה</h2>
            <p>Anthropic, החברה שמאחורי קלוד, <a href="https://claude.com/blog/how-anthropic-teams-use-claude-code" target="_blank" rel="noopener">סיפרה</a> איך עובדים שלה שלא מתכנתים משתמשים בקלוד קוד:</p>
            {rows_html([
                ("עורכי הדין", "בנו מערכת שמפנה כל עובד לעורך הדין הנכון בחברה"),
                ("השיווק", "כלי שעובר על קובץ עם מאות מודעות, מוצא את החלשות וכותב להן גרסאות חדשות"),
                ("אנשי הנתונים", "אפליקציות שלמות להצגת גרפים, בלי לדעת את שפת התכנות שבה הן כתובות"),
            ])}

            <h2>מה לא כדאי לבנות כפרויקט ראשון</h2>
            {rows_html([
                ("תשלום באשראי באתר", "אפשר, אבל טעות עולה כסף. קודם מתרגלים על דף בלי תשלום"),
                ("מידע רגיש", "תיקים רפואיים או מספרי תעודת זהות. צריך אבטחה שמתכנת בודק"),
                ("אפליקציה ענקית", "&quot;אמזון לנגרים&quot; זה לא פרויקט ראשון. מתחילים בדף אחד ומוסיפים"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> דף נחיתה לעסק, כי רואים תוצאה ביום הראשון ואפשר להעלות אותו לאוויר בחינם.</div>

            <h2>איך מתחילים</h2>
            {rows_html([
                ("מנוי", 'קלוד קוד לא כלול במסלול החינמי. הכי זול הוא Pro, ב-20$ לחודש. <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>'),
                ("התקנה", '<a href="guide-4.html">איך מתקינים ופותחים את קלוד קוד</a>'),
                ("בקשה ראשונה", '<a href="guide-18.html">כותבים לקלוד קוד מה לבנות</a>'),
                ("לאוויר", '<a href="article-website-online.html">איך מעלים את האתר לאוויר</a>'),
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("צריך לדעת לתכנת כדי לבנות את הדוגמאות האלה?", 'לא. כותבים בעברית מה רוצים ומאשרים כשהוא שואל. לשיטה הזאת קוראים <a href="article-vibe-coding.html">וייב קודינג</a>.'),
                ("אפשר לבנות אפליקציה לטלפון עם קלוד קוד?", "כן, אבל למתחילים הכי פשוט לבנות אתר שנראה טוב בטלפון. אותו קישור נפתח בכל מכשיר, ולא צריך לעבור אישור של חנות אפליקציות."),
                ("כמה זמן לוקח לבנות דף נחיתה?", "הגרסה הראשונה מוכנה בדרך כלל אחרי כמה דקות. רוב הזמן הולך על תיקונים: טקסטים, תמונות וצבעים."),
                ("אפשר לנסות קלוד קוד בחינם?", "במסלול החינמי של קלוד אין קלוד קוד. אפשר לבנות דף פשוט בצ'אט החינמי של קלוד, ולעבור לקלוד קוד כשרוצים אתר אמיתי. <a href='article-claude-code-price.html'>כל המנויים והמחירים</a>."),
                ("איך לעבוד עם קלוד קוד בפעם הראשונה?", 'מתחילים בדבר קטן אחד, מתארים אותו בפירוט ומבקשים שינויים אחד אחד. <a href="guide-1.html">המדריך הכתוב מההתחלה</a>. <a href="article-claude-code-tips.html">8 טיפים לעבודה נוחה</a>.'),
            ])}
            <p class="more-link">עוד לא ברור מה זה בכלל? <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.</p>
            <p class="more-link">רוצים לבנות את הדף הראשון יחד איתנו? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/blog/how-anthropic-teams-use-claude-code" target="_blank" rel="noopener">How Anthropic teams use Claude Code</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>. נבדק ב-1 בדצמבר 2026.</p>"""
,
    seo_title="קלוד קוד דוגמאות: 10 דברים לבנות בלי לדעת לתכנת",
    lead="אתר לעסק, יומן תורים, מחשבון הצעת מחיר ועוד שבעה רעיונות. לכל אחד: מה כותבים לקלוד קוד ומה מקבלים.",
    visual=ILL_EXAMPLES,
    date="1 בדצמבר 2026",
)

build_article(
    "article-claude-code-tips.html",
    "קלוד קוד טיפים למתחילים: 8 דברים שחוסכים זמן וכסף",
    "קלוד קוד טיפים למי שלא מתכנת: איך כותבים בקשה טובה, מתי עוצרים, איך מחזירים אחורה ואיך לא מבזבזים את המנוי.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>הטיפ הכי חשוב בקלוד קוד (Claude Code): לכתוב בקשה מפורטת, לבקש שינוי אחד בכל פעם, ולעצור אותו ברגע שהוא סוטה. את זה מלווים בשלוש פקודות קצרות: <code>/clear</code>, <code>/rewind</code> ו-<code>Esc</code>.</p>
            <p>הנה 8 טיפים, מסודרים לפי מה שמתחילים נתקלים בו קודם.</p>

            <h2>8 הטיפים</h2>
            {rows_html([
                ("1. כותבים בקשה מפורטת", 'לפי המדריך הרשמי, אם אומרים איפה הבעיה, מה רואים ואיך נראה "תוקן", חוסכים סבב תיקונים. במקום "תתקן את האתר": "בעמוד הבית הכפתור לא פותח וואטסאפ. תתקן שיפתח הודעה מוכנה". <a href="article-what-is-prompt.html">איך כותבים פרומפט טוב</a>'),
                ("2. עוצרים עם Esc", "רואים שהוא הולך לכיוון לא נכון? לוחצים Esc. הוא עוצר באמצע ושומר את מה שכבר עשה, ואפשר להגיד לו מה לשנות"),
                ("3. מחזירים אחורה עם /rewind", "לא אהבתם מה שקרה? כותבים <code>/rewind</code>, או לוחצים Esc פעמיים בתיבה ריקה. בוחרים נקודה קודמת, והוא מחזיר את הקבצים, את השיחה או את שניהם"),
                ("4. מתחילים נקי עם /clear", "בין שתי משימות שלא קשורות כותבים <code>/clear</code>. הוא שוכח את השיחה הקודמת, וזה לא עולה כלום. אחרי שני תיקונים שלא הצליחו, עדיף /clear ובקשה חדשה וטובה מתיקון שלישי. <a href='article-claude-code-clear-compact.html'>מתי clear ומתי compact</a>"),
                ("5. קודם תוכנית, אחר כך בנייה", "בפרויקט גדול לוחצים Shift+Tab עד שכתוב plan mode. הוא קורא ומציע תוכנית, ולא נוגע בשום קובץ עד שמאשרים"),
                ("6. נותנים לו דרך לבדוק את עצמו", "אם יש לו בדיקה שעוברת או נכשלת, הוא ממשיך לתקן לבד ואתם לא צריכים לשבת מעליו. אפשר פשוט לבקש: &quot;אחרי כל שינוי תפתח את הדף ותוודא שהכפתור עובד&quot;"),
                ("7. מלמדים אותו על הפרויקט פעם אחת", "הפקודה <code>/init</code> יוצרת קובץ CLAUDE.md, פתק שקלוד קוד קורא בתחילת כל שיחה (<a href='article-claude-md.html'>מה זה CLAUDE.md</a>). כותבים בו דברים כמו &quot;הצבעים שלי חום וירוק&quot;. שומרים אותו קצר"),
                ("8. ממשיכים מאיפה שעצרתם", "סגרתם את החלון? כותבים <code>claude --continue</code> והוא חוזר לשיחה האחרונה בתיקייה. <code>/resume</code> מראה רשימה לבחירה"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים משלושה, בקשה מפורטת, Esc ו-/rewind. השאר מוסיפים כשמרגישים שחסר.</div>

            <h2>טעויות נפוצות של מתחילים</h2>
            {table(["הטעות", "מה קורה", "מה עושים במקום"], [
                ["בקשה אחת ענקית", "הוא מנחש חצי מהדברים", "בקשה אחת קטנה, בדיקה, ואז הבאה"],
                ["ממשיכים בשיחה אחת כל היום", "השיחה מתארכת, והוא מתחיל לשכוח ולטעות", "/clear בין משימות"],
                ["מתקנים שוב ושוב את אותה טעות", "הוא מתבלבל מהתיקונים הישנים", "/rewind או /clear ובקשה חדשה"],
                ["מאשרים הכל בלי לקרוא", "הוא עלול למחוק או לשנות קובץ שלא התכוונתם", "קוראים מה הוא מבקש לפני שלוחצים אישור"],
            ])}
            <p>משהו לא עובד בכלל? <a href="article-claude-code-not-working.html">קלוד קוד לא עובד: הבעיות הנפוצות</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("איך משתמשים בקלוד קוד בפעם הראשונה?", 'מתקינים, פותחים תיקייה ריקה וכותבים בעברית מה רוצים לבנות. <a href="guide-4.html">איך מתקינים</a>, ואחר כך <a href="guide-18.html">איך כותבים את הבקשה הראשונה</a>.'),
                ("איך מחזירים אחורה אם הוא קלקל משהו?", "כותבים /rewind, או לוחצים Esc פעמיים כשתיבת הכתיבה ריקה. בוחרים נקודה קודמת ומה להחזיר: קבצים, שיחה או שניהם."),
                ("מתי כדאי לכתוב /clear?", "כשעוברים למשימה שלא קשורה למה שעשיתם. הפקודה לא עולה כלום, והשיחה הבאה לא סוחבת את ההיסטוריה של הקודמת."),
                ("מה זה CLAUDE.md?", 'קובץ טקסט שקלוד קוד קורא בתחילת כל שיחה. כותבים בו מה חשוב לדעת על הפרויקט. הפקודה /init יוצרת גרסה ראשונה. <a href="article-claude-md.html">הסבר מלא</a>.'),
                ("איך לא מגיעים למגבלה של המנוי מהר?", 'בקשות ברורות, /clear בין משימות ושינויים קשורים בהודעה אחת. <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.'),
            ])}
            <p class="more-link">צריכים רעיון למה לבנות? <a href="article-claude-code-examples.html">קלוד קוד דוגמאות: 10 דברים שאפשר לבנות</a>.</p>
            <p class="more-link">רוצים ללמוד את כל זה צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/best-practices" target="_blank" rel="noopener">Best practices for Claude Code</a>, <a href="https://code.claude.com/docs/en/common-workflows" target="_blank" rel="noopener">Common workflows</a>. נבדק ב-2 בדצמבר 2026.</p>""",
    seo_title="קלוד קוד טיפים למתחילים: 8 דברים שחוסכים זמן וכסף",
    lead="איך כותבים בקשה טובה, מתי עוצרים אותו ואיך מחזירים אחורה. 8 טיפים קצרים למי שלא מתכנת.",
    visual=ILL_TIPS,
    date="2 בדצמבר 2026",
)

build_article(
    "article-claude-code-vs-base44.html",
    "מה ההבדל בין קלוד קוד לבין Base44 ומה מתאים למי שלא מתכנת",
    "קלוד קוד או Base44: שניהם בונים אתר או אפליקציה מבקשה בעברית. מה ההבדל, מה עולה ומה מתאים למי שלא מתכנת.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>Base44 ו-Claude Code (קלוד קוד) בונים אתר או אפליקציה ממה שכותבים להם. ההבדל הוא איפה הבניין עומד: ב-Base44 הכל נבנה ומתארח אצלם, בקלוד קוד הקבצים נשארים אצלכם.</p>
            <p>מי שרוצה אפליקציה הכי מהר, בלי להתעסק בשום דבר, יתחיל ב-Base44. מי שרוצה לבנות כמה דברים, לשמור אותם ולא להיתקע בחברה אחת, יתחיל בקלוד קוד.</p>

            <h2>מה זה Base44</h2>
            <p>Base44 הוא אתר שבונה אפליקציות ואתרים בצ'אט. כותבים מה רוצים, והוא בונה את המסכים, מחבר מסד נתונים ושם הכל באוויר. כל זה קורה בדפדפן, בתוך החשבון שלהם.</p>
            <p>לפי התיעוד שלהם, הוא כולל גם הרשמת משתמשים, הרשאות, תשלומים ודומיין. עובדים עם קרדיטים: כל בקשה לצ'אט מורידה קרדיטים מהחבילה.</p>
            {rows_html([
                ("איפה בונים", "בדפדפן, באתר של Base44"),
                ("איפה זה גר", "אצלם, כולל האירוח"),
                ("מה משלמים", "לפי חבילה וקרדיטים. המחירים באתר שלהם, ואנחנו לא מצטטים אותם"),
            ])}

            <h2>ההבדל בטבלה</h2>
            {table(["", "Base44", "קלוד קוד"], [
                ["איך עובדים", "צ'אט בדפדפן עם תצוגה חיה", "אפליקציה למחשב, דפדפן, טלפון או טרמינל"],
                ["איפה הקבצים", "אצלם", "אצלכם, בתיקייה במחשב"],
                ["אירוח", "כלול", "מעלים לאוויר בנפרד, וקלוד קוד עושה את זה בשבילכם"],
                ["מתי נוח", "אפליקציה מהירה, בלי להבין כלום", "כמה פרויקטים, שליטה מלאה, אתר שלכם"],
                ["אם רוצים לעזוב", "צריך להוציא את הפרויקט מהם", "הכל כבר אצלכם"],
            ])}
            <p>שניהם מבינים עברית. אפשר לכתוב להם בדיוק כמו שמדברים.</p>

            <h2>מתי משתמשים בכל אחד</h2>
            {duo([
                ("Base44", "כשרוצים אפליקציה מהר", "כלי פנימי לצוות, טופס עם מסד נתונים, אפליקציה לבדיקה של רעיון. כשלא אכפת לכם איפה הקבצים נמצאים."),
                ("קלוד קוד", "כשרוצים להיות הבעלים", "אתר לעסק, מערכת תורים, כמה אתרים ללקוחות. כשרוצים לשמור גיבוי, לשנות אחר כך ולא לשלם על פלטפורמה."),
            ])}
            <p>דוגמה: דנה פותחת קליניקה. מערכת לתיאום תורים שתעבוד אחרי שעה? Base44. אתר לקליניקה עם דף לכל טיפול, שיעלה בחינם ויישאר שלה גם בעוד שלוש שנים? קלוד קוד.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> קלוד קוד, כי מה שבונים נשאר אצלכם. בקורס אנחנו בונים אתר אמיתי ומעלים אותו לאוויר.</div>

            <h2>כמה זה עולה</h2>
            <p>קלוד קוד כלול במנוי בתשלום של Claude, לא במסלול החינמי (<a href="https://claude.com/pricing" target="_blank" rel="noopener">מקור</a>, נבדק ב-3 בדצמבר 2026).</p>
            {plans([
                ("Free", "0$", "צ'אט בלבד. בלי קלוד קוד", False),
                ("Pro", "20$ לחודש", "17$ בתשלום שנתי", True),
                ("Max", "100$ לחודש", "פי 5 שימוש מ-Pro", True),
                ("Ultra", "200$ לחודש", "בלי מגבלת 5 שעות", True),
            ])}
            <p>את החבילות של Base44 בודקים באתר שלהם, כי הן משתנות. כל המנויים של קלוד בפירוט: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם Base44 עובד בעברית?", "אפשר לכתוב לו בעברית, והוא בונה לפי מה שכתבתם. בדקו בעצמכם איך נראה הטקסט באפליקציה שיצאה."),
                ("מה עדיף למתחיל?", 'אם רוצים תוצאה בשעה הראשונה, Base44. אם רוצים ללמוד דרך שתשרת אתכם בכל פרויקט, קלוד קוד. <a href="guide-1.html">המדריך מההתחלה</a>.'),
                ("אפשר לעבור מ-Base44 לקלוד קוד?", "אם מוציאים את הפרויקט כקבצים, קלוד קוד יכול להמשיך אותו. מה אפשר להוציא תלוי בחבילה שלכם ב-Base44, ולכן כדאי לבדוק לפני שמתחילים."),
                ("צריך לדעת לתכנת?", "לא בשניהם. כותבים בעברית מה רוצים, ומאשרים כשמבקשים."),
                ("האם קלוד קוד בחינם?", 'הקורס שלנו בחינם, אבל קלוד קוד עצמו דורש מנוי בתשלום, מ-Pro. <a href="article-claude-code-price.html">כל הפרטים</a>.'),
                ("ומה ההבדל מקורסר וקודקס?", '<a href="article-claude-code-vs-codex-cursor.html">קלוד קוד, קודקס או קרסר</a> משווה כלים שמיועדים למתכנתים יותר.'),
            ])}
            <p class="more-link">מה זה קלוד קוד בדיוק? <a href="article-what-is-claude-code.html">הסבר פשוט</a>. איך מעלים אתר לאוויר: <a href="guide-20.html">פרק 20 במדריך</a>.</p>
            <p class="more-link">רוצים לבנות אתר ראשון? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-4.html">התקנת קלוד קוד</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>, <a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">Claude Code overview</a>, <a href="https://docs.base44.com/" target="_blank" rel="noopener">Base44 docs</a>. נבדק ב-3 בדצמבר 2026.</p>"""
,
    seo_title="מה ההבדל בין קלוד קוד לבין Base44 ומה מתאים למי שלא מתכנת",
    lead="Base44 בונה ומארח אצלו. קלוד קוד בונה אצלכם, והקבצים נשארים שלכם. מה ההבדל, כמה זה עולה ומה לבחור.",
    visual=ILL_BASE44,
    date="3 בדצמבר 2026",
)

build_article(
    "article-claude-code-online.html",
    "קלוד קוד אונליין: איך עובדים איתו מהדפדפן בלי להתקין",
    "אפשר להפעיל את קלוד קוד מהדפדפן או מהטלפון, בלי להתקין כלום. מה צריך, איך מתחילים, כמה זה עולה ומה ההבדל מהאפליקציה במחשב.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>כן, אפשר להשתמש בקלוד קוד (Claude Code) אונליין, בדפדפן, בלי להתקין כלום. נכנסים ל-⟦go:claude.ai/code⟧, מחברים חשבון GitHub, ושולחים בקשה.</p>
            <p>צריך מנוי בתשלום של Claude, מ-Pro ומעלה. במסלול החינמי אין קלוד קוד.</p>

            <h2>איך זה עובד</h2>
            <p>כשעובדים בדפדפן, קלוד לא רץ על המחשב שלכם. הוא רץ על מחשב וירטואלי של Anthropic, בענן. אפשר לחשוב על זה כמו על עובד שיושב במשרד אחר: אתם משאירים לו פתק, והוא עושה את העבודה שם.</p>
            {rows_html([
                ("הוא מעתיק את הפרויקט", "קלוד לוקח עותק של הפרויקט מ-GitHub אל המחשב הווירטואלי"),
                ("הוא עובד", "משנה קבצים, מריץ בדיקות ובודק את עצמו"),
                ("הוא שומר ענף", "התוצאה נשמרת ב-GitHub כענף נפרד, ולא נוגעת בגרסה הראשית"),
                ("אתם בודקים", "רואים מה השתנה, מאשרים, או כותבים לו מה לתקן"),
            ])}
            <p>ההפעלה ממשיכה גם אם סוגרים את הלשונית או את המחשב. אפשר להתחיל משימה במחשב ולבדוק אותה אחר כך מהטלפון.</p>

            <h2>איך מתחילים</h2>
            {rows_html([
                ("נכנסים", "פותחים ⟦go:claude.ai/code⟧ ונכנסים עם חשבון Claude בתשלום"),
                ("מחברים GitHub", "GitHub הוא המקום ששומרים בו קבצים של פרויקט. פותחים חשבון חינם ומאשרים לקלוד גישה"),
                ("בוחרים פרויקט", "מהרשימה שנפתחת בוחרים את הפרויקט שרוצים לעבוד עליו"),
                ("כותבים בקשה", "בעברית, כמו שמדברים. למשל: להוסיף לדף הבית כפתור וואטסאפ"),
                ("בודקים את התוצאה", "מסתכלים על השינויים ומאשרים, או מבקשים תיקון באותה שיחה"),
            ])}
            <p>הבקשה הראשונה צריכה להיות ברורה. <a href="guide-18.html">איך כותבים אותה</a> מוסבר בפרק 18 במדריך.</p>

            <h2>אונליין או אפליקציה במחשב</h2>
            {table(["", "בדפדפן (בענן)", "אפליקציה במחשב"], [
                ["צריך להתקין", "לא", "כן"],
                ["איפה הוא עובד", "על מחשב של Anthropic", "על המחשב שלכם"],
                ["הפרויקט", "מגיע מ-GitHub", "תיקייה שנמצאת אצלכם"],
                ["אם סוגרים את המחשב", "הוא ממשיך לעבוד", "העבודה נעצרת"],
                ["מתי נוח", "כמה משימות במקביל, או מהטלפון", "עבודה ישירה על קבצים במחשב"],
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים באפליקציה במחשב, כי הכול נמצא ליד העיניים והקבצים אצלכם. אונליין מצטרף אחר כך, כשרוצים להפעיל משימה מהטלפון. <a href="guide-4.html">איך מתקינים</a>.</div>

            <h2>כמה זה עולה</h2>
            <p>השימוש בענן נספר מאותה מכסה של המנוי. אין תשלום נפרד על המחשב הווירטואלי (<a href="https://code.claude.com/docs/en/web-quickstart" target="_blank" rel="noopener">מקור</a>, נבדק ב-3 בדצמבר 2026).</p>
            {plans([
                ("Free", "0$", "צ'אט בלבד. בלי קלוד קוד", False),
                ("Pro", "20$ לחודש", "17$ בתשלום שנתי", True),
                ("Max", "100$ לחודש", "פי 5 שימוש מ-Pro", True),
                ("Ultra", "200$ לחודש", "בלי מגבלת 5 שעות", True),
            ])}
            <p>לפי התיעוד, הענן זמין גם ב-Team, וב-Enterprise בחלק מהמושבים. כל החבילות: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("אפשר להשתמש בקלוד קוד בלי להתקין?", "כן. נכנסים ל-claude.ai/code מכל דפדפן. צריך מנוי בתשלום וחשבון GitHub."),
                ("האם קלוד קוד אונליין בחינם?", 'לא. מסלול Free לא כולל קלוד קוד, לא בענן ולא במחשב. <a href="article-claude-code-price.html">מה כן אפשר בחינם</a>.'),
                ("צריך חשבון GitHub?", "כדי להתחיל מהדפדפן, כן. קלוד מעתיק משם את הפרויקט ושומר שם את התוצאה. החשבון חינם."),
                ("אפשר מהטלפון?", "כן. באפליקציה של קלוד, בלשונית Code, אותן הפעלות שנראות בדפדפן."),
                ("מה קורה אם סוגרים את הלשונית?", "ההפעלה ממשיכה לרוץ בענן. חוזרים אליה מאוחר יותר, מכל מכשיר."),
                ("זה מתאים למי שלא מתכנת?", 'כן, כותבים בעברית מה רוצים. אבל לעבודה הראשונה קל יותר באפליקציה במחשב, ובקורס אנחנו עובדים כך.'),
            ])}
            <p class="more-link">מה זה קלוד קוד בדיוק? <a href="article-what-is-claude-code.html">הסבר פשוט</a>. מתלבטים בין כלים? <a href="article-claude-code-vs-base44.html">קלוד קוד או Base44</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-4.html">התקנת קלוד קוד</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/web-quickstart" target="_blank" rel="noopener">Get started with Claude Code in the cloud</a>, <a href="https://code.claude.com/docs/en/claude-code-on-the-web" target="_blank" rel="noopener">Use Claude Code in the cloud</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>. נבדק ב-3 בדצמבר 2026.</p>"""
,
    seo_title="קלוד קוד אונליין: עובדים מהדפדפן בלי להתקין",
    lead="נכנסים מהדפדפן או מהטלפון, בלי להתקין כלום. מה צריך, איך מתחילים, כמה זה עולה ומה ההבדל מהאפליקציה במחשב.",
    visual=ILL_ONLINE,
    date="3 בדצמבר 2026",
)

build_article(
    "article-claude-md.html",
    "מה זה CLAUDE.md, הפתק שקלוד קוד קורא בתחילת כל שיחה",
    "CLAUDE.md הוא קובץ טקסט שקלוד קוד קורא בתחילת כל שיחה. מה כותבים בו, איפה שמים אותו, איך יוצרים אותו עם /init ובמה הוא שונה מזיכרון אוטומטי.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>CLAUDE.md (קוראים: קלוד אם-די) הוא קובץ טקסט רגיל שקלוד קוד קורא בתחילת כל שיחה. כותבים בו מה חשוב לדעת על הפרויקט, ואת זה לא צריך להסביר מחדש בכל פעם.</p>
            <p>זה כמו פתק על המקרר בבית של בייביסיטר: בכל ערב היא קוראת אותו מההתחלה, כי היא לא זוכרת מה היה אתמול.</p>

            <h2>למה צריך אותו</h2>
            <p>קלוד קוד לא זוכר שיחות קודמות. כל שיחה חדשה מתחילה מדף ריק. בלי CLAUDE.md תגידו שוב "הצבעים חום וירוק" ו"הכול בעברית" בכל פעם, ובפעם החמישית זה מעצבן.</p>
            {rows_html([
                ("בלי הקובץ", "כל שיחה מתחילה מאפס, ואתם חוזרים על אותן הוראות"),
                ("עם הקובץ", "הוא קורא אותו לפני שהוא נוגע במשהו, וכבר יודע איך אתם רוצים"),
            ])}

            <h2>מה כותבים בו</h2>
            <p>דברים שתצטרכו להגיד לכל עובד חדש ביום הראשון.</p>
            {rows_html([
                ("על הפרויקט", "&quot;זה אתר לנגרייה. הדפים בתיקייה pages&quot;"),
                ("איך רוצים שזה ייראה", "&quot;צבעים: חום וירוק. פונט גדול וברור&quot;"),
                ("כללים קבועים", "&quot;כל הטקסטים בעברית. לשאול אותי לפני שמוחקים קובץ&quot;"),
                ("איך בודקים", "&quot;אחרי כל שינוי לפתוח את האתר ולוודא שהוא נטען&quot;"),
            ])}
            <p>הכלל של Anthropic: הוראה צריכה להיות מספיק קונקרטית כדי שאפשר יהיה לבדוק אותה. &quot;לסדר יפה&quot; לא עוזר. &quot;כפתורים בצבע חום&quot; כן.</p>
            <p>ואל תכתבו הרבה. ההמלצה הרשמית היא עד 200 שורות, ובקובץ ארוך קלוד מקפיד פחות.</p>

            <h2>איך יוצרים אותו</h2>
            {rows_html([
                ("פותחים את קלוד קוד בתיקיית הפרויקט", "באפליקציה או בטרמינל, באותה תיקייה שבה האתר שלכם"),
                ("כותבים /init", "זו פקודה. קלוד קורא את הפרויקט וכותב טיוטה ראשונה של הקובץ"),
                ("קוראים ומתקנים", "פותחים את הקובץ ומוחקים מה שלא נכון. מוסיפים מה שרק אתם יודעים"),
                ("בודקים שהוא נטען", "כותבים /context ורואים אותו ברשימת קבצי הזיכרון (Memory files)"),
            ])}
            <p>אפשר גם בלי פקודה: כותבים לקלוד &quot;תוסיף ל-CLAUDE.md שהכפתורים חומים&quot;, והוא מעדכן את הקובץ.</p>

            <h2>איפה הוא נשמר</h2>
            {table(["איפה", "מה זה", "מי רואה"], [
                ["CLAUDE.md בתיקיית הפרויקט", "הוראות לפרויקט הזה", "כל מי שעובד על הפרויקט"],
                ["~/.claude/CLAUDE.md", "ההעדפות שלכם לכל הפרויקטים", "רק אתם"],
                ["CLAUDE.local.md בתיקיית הפרויקט", "העדפות אישיות לפרויקט הזה", "רק אתם"],
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> קובץ אחד בתיקיית הפרויקט. זה מספיק כמעט לכולם, והוא נשמר יחד עם הפרויקט.</div>

            <h2>CLAUDE.md או זיכרון אוטומטי</h2>
            <p>יש לקלוד קוד גם זיכרון אוטומטי (auto memory). הוא מופעל כברירת מחדל, ובו קלוד רושם לעצמו הערות לפי התיקונים שלכם.</p>
            <p>ומה קורה לשיחה עצמה? <a href="article-claude-code-clear-compact.html">מתי מנקים שיחה: clear או compact</a>.</p>
            <p>ואיך השיחה מתמלאת מלכתחילה: <a href="article-claude-context-window.html">חלון ההקשר בקלוד</a>.</p>
            {duo([
                ("אתם כותבים", "CLAUDE.md", "הוראות וכללים. אתם מחליטים מה כתוב, ואתם יכולים לפתוח ולערוך."),
                ("קלוד כותב", "זיכרון אוטומטי", "דברים שהוא למד מהתיקונים שלכם. רואים ועורכים בפקודה /memory."),
            ])}
            <p>שניהם נקראים בתחילת השיחה, אבל שניהם הנחיה ולא חוק. אם צריך שמשהו בוודאות לא יקרה, CLAUDE.md לא יספיק, וצריך מנגנון אחר שנקרא hook (<a href="article-claude-code-hooks.html">מה זה hooks</a>).</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה CLAUDE.md?", "קובץ טקסט שקלוד קוד קורא בתחילת כל שיחה. כותבים בו הוראות קבועות על הפרויקט."),
                ("איפה שמים את CLAUDE.md?", "בתיקיית הפרויקט. להעדפות אישיות לכל הפרויקטים, בתיקייה .claude בתיקיית הבית."),
                ("איך יוצרים CLAUDE.md?", "כותבים /init בקלוד קוד והוא מכין טיוטה. או מבקשים ממנו בעברית להוסיף שורה לקובץ."),
                ("קלוד תמיד מציית למה שכתוב שם?", "לא תמיד. זו הנחיה, לא חוק. הוראות קצרות וברורות מקוימות הרבה יותר."),
                ("אפשר לכתוב בעברית?", "כן. הקובץ הוא טקסט רגיל, וקלוד קורא עברית."),
                ("אני לא מתכנת. זה בכל זאת רלוונטי?", 'כן, זה בדיוק בשבילכם. כותבים בו בעברית מה אתם רוצים, והוא זוכר. בקורס <a href="course.html">אנחנו עושים את זה</a> בפרק על עריכת סרטונים.'),
            ])}
            <p class="more-link">עוד דברים שחוסכים זמן: <a href="article-claude-code-tips.html">קלוד קוד טיפים למתחילים</a>. ומה זה קלוד קוד? <a href="article-what-is-claude-code.html">הסבר פשוט</a>.</p>
            <p class="more-link">יש כבר פרויקט ואין לכם עדיין את הקובץ? <a href="article-claude-code-init.html">/init יוצר אותו בשבילכם</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-18.html">איך כותבים בקשה טובה</a>.</p>
            <p class="art-src">מקור: <a href="https://code.claude.com/docs/en/memory" target="_blank" rel="noopener">How Claude remembers your project</a>. נבדק ב-4 בדצמבר 2026.</p>"""
,
    seo_title="מה זה CLAUDE.md ואיך כותבים אותו (עם /init)",
    lead="קלוד קוד לא זוכר את השיחה של אתמול. קובץ אחד קטן מלמד אותו את הפרויקט פעם אחת. מה כותבים בו, איפה שמים אותו ואיך יוצרים אותו.",
    visual=ILL_CLAUDEMD,
    date="4 בדצמבר 2026",
)

build_article(
    "article-claude-code-hooks.html",
    "Hooks בקלוד קוד: כלל שמתקיים תמיד, בלי לתכנת",
    "מה זה hooks בקלוד קוד, במה הם שונים מ-CLAUDE.md וסקילים, ארבע דוגמאות שימושיות ואיך מגדירים אחד בעברית.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>Hook (קוראים: הוק) הוא פקודה שקלוד קוד מריץ אוטומטית ברגע מסוים: אחרי שהוא ערך קובץ, כשהוא מחכה לכם, לפני שהוא מריץ פקודה. מגדירים פעם אחת, וזה קורה בכל פעם.</p>
            <p>זה כמו חיישן דלת בחנות. אף אחד לא צריך לזכור לצלצל בפעמון. הדלת נפתחת והפעמון מצלצל.</p>

            <h2>למה לא מספיק לכתוב את זה בקלוד</h2>
            <p>כשכותבים לקלוד &quot;תמיד תבדוק את האתר אחרי שינוי&quot;, הוא בדרך כלל עושה את זה. בדרך כלל. ב-hook אין &quot;בדרך כלל&quot;, כי הפעולה לא תלויה בהחלטה של המודל.</p>
            {duo([
                ("הנחיה", "CLAUDE.md וסקילים", "קלוד קורא וממליץ לעצמו. רוב הזמן הוא מציית."),
                ("כלל", "hook", "הפקודה רצה בכל פעם שהאירוע קורה, גם אם קלוד שכח."),
            ])}

            <h2>מה אפשר לאוטמט</h2>
            <p>ארבע דוגמאות מהמדריך הרשמי של Anthropic.</p>
            {rows_html([
                ("התראה כשקלוד מחכה לכם", "אירוע Notification. תעבדו על משהו אחר, והמחשב יקפיץ הודעה כשקלוד צריך אישור"),
                ("סידור קבצים אחרי עריכה", "אירוע PostToolUse. כל קובץ שקלוד שינה עובר פורמטר אוטומטית"),
                ("חסימת קבצים רגישים", "אירוע PreToolUse. ניסיון לערוך קובץ כמו .env נעצר לפני שהוא קורה"),
                ("תזכורת אחרי שהשיחה נדחסת", "אירוע SessionStart. כשקלוד מקצר שיחה ארוכה, הכללים החשובים מוזרקים לו מחדש"),
            ])}

            <h2>איך מגדירים</h2>
            <p>ה-hook כתוב בקובץ הגדרות (settings.json), בבלוק בשם hooks. אתם לא חייבים לכתוב אותו לבד.</p>
            {rows_html([
                ("מבקשים מקלוד", "כותבים בעברית: &quot;תגדיר hook שיקפיץ לי התראה כשאתה מחכה לי&quot;. הוא כותב את ההגדרה"),
                ("בודקים שנשמר", "כותבים /hooks. נפתחת רשימה של כל ה-hooks שמוגדרים"),
                ("מנסים", "מבקשים ממנו משהו שדורש אישור, ועוברים לחלון אחר. אמורה לקפוץ התראה"),
            ])}
            <p>אפשר לשמור את ההגדרה בשני מקומות:</p>
            {table(["איפה", "למי זה חל"], [
                ["~/.claude/settings.json", "כל הפרויקטים שלכם"],
                [".claude/settings.json בתיקיית הפרויקט", "הפרויקט הזה"],
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים עם התראה אחת בקובץ האישי. היא לא משנה כלום בקבצים, ורואים מיד שזה עובד.</div>

            <h2>hooks, CLAUDE.md או סקילים</h2>
            {table(["", "מה זה", "מתי"], [
                ["CLAUDE.md", "פתק שקלוד קורא בתחילת שיחה", "העדפות והסברים על הפרויקט"],
                ["סקיל", "הוראות שקלוד טוען כשצריך", "משימה שחוזרת, עם כמה שלבים"],
                ["hook", "פקודה שרצה באירוע מסוים", "משהו שחייב לקרות תמיד"],
            ])}
            <p>על שני הראשונים יש מאמרים אצלנו: <a href="article-claude-md.html">מה זה CLAUDE.md</a> ו<a href="article-claude-skills.html">סקילים בקלוד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה hooks בקלוד קוד?", "פקודות שקלוד קוד מריץ אוטומטית בנקודות קבועות, למשל אחרי עריכת קובץ או כשהוא מחכה לכם."),
                ("hooks או skills?", "סקיל הוא הוראות שקלוד בוחר להשתמש בהן. hook רץ תמיד, בלי החלטה שלו. אם משהו חייב לקרות, זה hook."),
                ("איפה מגדירים hooks?", "בקובץ settings.json: ~/.claude/settings.json לכל הפרויקטים, או .claude/settings.json בתיקיית הפרויקט."),
                ("אפשר לחסום פעולה עם hook?", "כן. hook שרץ לפני שימוש בכלי (PreToolUse) יכול לעצור אותו, למשל עריכה של קובץ .env."),
                ("אני לא מתכנת. זה בשבילי?", "כן, בגלל שאתם לא צריכים לכתוב אותו. מבקשים מקלוד בעברית, והוא כותב את ההגדרה. את ההתראה הראשונה כדאי לנסות."),
                ("איך רואים אילו hooks מוגדרים?", "כותבים /hooks בקלוד קוד."),
            ])}
            <p class="more-link">עוד על מה שממלא את השיחה: <a href="article-claude-context-window.html">חלון ההקשר בקלוד</a>.</p>
            <p class="more-link">עוד על הכללים של קלוד: <a href="article-claude-md.html">מה זה CLAUDE.md</a>. ועוזרים שעובדים בחלון משלהם: <a href="article-claude-code-subagents.html">subagents</a>. ועוד דברים שחוסכים זמן: <a href="article-claude-code-tips.html">קלוד קוד טיפים למתחילים</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-18.html">איך כותבים בקשה טובה</a>.</p>
            <p class="art-src">מקור: <a href="https://code.claude.com/docs/en/hooks-guide" target="_blank" rel="noopener">Automate actions with hooks</a>. נבדק ב-5 בדצמבר 2026.</p>"""
,
    seo_title="Hooks בקלוד קוד: מה זה ואיך מגדירים (בלי לתכנת)",
    lead="CLAUDE.md הוא בקשה, ו-hook הוא כלל. מה הם hooks, ארבע דוגמאות שימושיות ואיך מבקשים מקלוד להגדיר אחד.",
    visual=ILL_HOOKS,
    date="5 בדצמבר 2026",
)

build_article(
    "article-claude-code-vs-claude-chat.html",
    "קלוד קוד או קלוד בצ'אט: מה ההבדל ואיפה מתחילים",
    "מה ההבדל בין קלוד בצ'אט לקלוד קוד, איפה נמצאת לשונית Code באפליקציה למחשב, מה עולה ומה כדאי למי שלא מתכנת.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>בצ'אט שואלים את קלוד שאלות, והוא עונה. בקלוד קוד נותנים לו משימה, והוא עובד בתיקייה במחשב שלכם: קורא קבצים, משנה אותם ומריץ פקודות.</p>
            <p>זה אותו קלוד בשני תפקידים. בצ'אט הוא יועץ, ובקלוד קוד הוא עובד.</p>

            <h2>ההבדל במבט אחד</h2>
            {duo([
                ("צ'אט", "קלוד בצ'אט", "שיחה. שאלות, כתיבה, הסברים ורעיונות. התשובה מגיעה אליכם והעבודה עליכם."),
                ("Code", "קלוד קוד", "משימה. אתם מתארים מה רוצים, והוא בונה ומתקן בתוך תיקייה במחשב."),
            ])}
            {table(["", "צ'אט", "קלוד קוד"], [
                ["מה עושים", "שואלים ומקבלים תשובה", "נותנים משימה ומקבלים תוצאה"],
                ["איפה", "דפדפן, אפליקציה למחשב, טלפון", "לשונית Code באפליקציה, טרמינל, תוסף לעורך קוד, דפדפן"],
                ["קבצים", "שיחה, בלי עבודה בתיקייה במחשב", "קורא ועורך קבצים בתיקייה שבחרתם"],
                ["מסלול", "יש גם בחינם", "רק במסלול בתשלום"],
            ])}

            <h2>איפה קלוד קוד נמצא באפליקציה</h2>
            <p>אם הורדתם את האפליקציה של קלוד למחשב, קלוד קוד כבר בפנים. בתפריט בצד יש לשונית בשם Code.</p>
            {rows_html([
                ("פותחים את Code", "לוחצים על הלשונית בראש התפריט הצדדי"),
                ("בוחרים תיקייה", "התיקייה במחשב שהוא יעבוד בה, למשל תיקייה חדשה לאתר שלכם"),
                ("כותבים מה רוצים", "בעברית, כמו שמסבירים לאדם. הוא עובד, ואתם מאשרים או מתקנים"),
            ])}
            <p>לא צריך להתקין טרמינל או Node.js. זה כתוב במדריך הרשמי של Anthropic.</p>
            <div class="note-box"><b>אם מופיעה הודעה להשדרג:</b> קלוד קוד דורש מסלול בתשלום (Pro, Max, Ultra, Team או Enterprise). במסלול החינמי הצ'אט עובד, והלשונית Code לא. את המחירים ראו ב<a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</div>

            <h2>מה כדאי למי שלא מתכנת</h2>
            {rows_html([
                ("רוצים לשאול, לכתוב או להבין משהו", "צ'אט. זה מה שהוא נבנה בשבילו"),
                ("רוצים שיבנה לכם אתר, כלי או סקריפט", "קלוד קוד. הוא יוצר את הקבצים בעצמו"),
                ("לא בטוחים", "מתחילים בצ'אט, ועוברים ל-Code כשהתשובה היא &quot;תבנה לי את זה&quot;"),
            ])}
            <p>ואם מה שאתם רוצים הוא משימות משרדיות בלי קוד, יש עוד אפשרות: <a href="article-claude-code-vs-cowork.html">קלוד קוד או Cowork</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה ההבדל בין קלוד קוד לקלוד רגיל?", "קלוד רגיל בצ'אט עונה לשאלות. קלוד קוד הוא סוכן: מקבל משימה וקורא קבצים, מריץ פקודות ועורך כמה קבצים עד שהיא גמורה."),
                ("איפה קלוד קוד באפליקציה של קלוד?", "בלשונית Code בתפריט הצדדי של האפליקציה למחשב."),
                ("צריך להתקין משהו כדי להשתמש ב-Code?", "לא. האפליקציה כוללת את קלוד קוד, בלי Node.js ובלי טרמינל."),
                ("אפשר להשתמש בקלוד קוד בחינם?", "לא. הוא דורש מסלול בתשלום. הצ'אט עצמו קיים גם במסלול החינמי."),
                ("מה עדיף למתחילים?", 'לשאול ולהבין: צ\'אט. לבנות משהו אמיתי: קלוד קוד. הקורס שלנו <a href="course.html">מלמד אותו צעד אחרי צעד</a>.'),
            ])}
            <p class="more-link">עוד על הכלי: <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>. ואם אין לכם מה להתקין: <a href="article-claude-code-online.html">קלוד קוד אונליין</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-2.html">מתי משתמשים בקלוד ומתי בקלוד קוד</a>.</p>
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/14554922-claude-code-user-faq" target="_blank" rel="noopener">Claude Code user FAQ</a>, <a href="https://code.claude.com/docs/en/desktop-quickstart" target="_blank" rel="noopener">Desktop quickstart</a>. נבדק ב-6 בדצמבר 2026.</p>"""
,
    seo_title="קלוד קוד או קלוד בצ'אט: ההבדל ולשונית Code",
    lead="בצ'אט קלוד עונה על שאלות. בקלוד קוד הוא עובד בתיקייה במחשב ובונה בשבילכם. מה ההבדל, איפה הלשונית Code ומה כדאי להתחיל.",
    visual=ILL_VSCHAT,
    date="6 בדצמבר 2026",
)

build_article(
    "article-claude-code-clear-compact.html",
    "הפקודות clear ו-compact בקלוד קוד: מתי מנקים שיחה ומה נשאר",
    "ההבדל בין /clear ל-/compact בקלוד קוד, מתי משתמשים בכל אחד, מה נשאר אחרי ניקוי ואיך רואים כמה מלאה השיחה.",
    4,
    f"""
            <h2>התשובה הקצרה</h2>
            <p><code dir=ltr>/clear</code> פותח שיחה חדשה וריקה. <code dir=ltr>/compact</code> מכווץ את השיחה הנוכחית לתקציר וממשיך ממנו.</p>
            <p>דמיינו שולחן עבודה. <code dir=ltr>/clear</code> מנקה אותו לגמרי לפני משימה חדשה. <code dir=ltr>/compact</code> אוסף את הניירות לתיק אחד קטן ומשאיר את השולחן פנוי להמשך.</p>

            <h2>ההבדל במבט אחד</h2>
            {duo([
                ("/clear", "דף חלק", "פותח שיחה חדשה. קלוד קוד לא זוכר מה אמרתם עד עכשיו. את השיחה הישנה אפשר להחזיר עם <code dir=ltr>/resume</code>."),
                ("/compact", "תקציר", "מסכם את השיחה ומחליף אותה בסיכום. ממשיכים באותה משימה, עם פחות עומס."),
            ])}
            {table(["", "<bdi dir=ltr>/clear</bdi>", "<bdi dir=ltr>/compact</bdi>"], [
                ["מה קורה לשיחה", "מתחילה חדשה, ריקה", "נשארת, בגרסה מקוצרת"],
                ["מתי", "עוברים למשימה אחרת", "באמצע משימה ארוכה"],
                ["מה עולה", "כלום", "בקשה גדולה, כי הוא קורא את כל השיחה כדי לסכם"],
                ["אפשר לכוון", "לא צריך", "כן: <code dir=ltr>/compact תשמור את שמות הקבצים</code>"],
            ])}

            <h2>מתי כל אחד</h2>
            {rows_html([
                ("סיימתם דף הבית ועוברים לטופס יצירת קשר", "<code dir=ltr>/clear</code>. שתי משימות שלא קשורות, ואין סיבה שהשנייה תסחב את הראשונה"),
                ("תיקנתם אותו פעמיים והוא עדיין טועה", "<code dir=ltr>/clear</code> ובקשה חדשה שכוללת מה למדתם. השיחה כבר מלאה בניסיונות שנכשלו"),
                ("באמצע בנייה ארוכה, ויש עוד הרבה לעשות", "<code dir=ltr>/compact</code>. הוא ממשיך עם התקציר, בלי להתחיל מאפס"),
                ("לא בטוחים", "<code dir=ltr>/clear</code>. זה לא עולה כלום, ותמיד אפשר לחזור עם <code dir=ltr>/resume</code>"),
            ])}
            <p>אם שכחתם, קלוד קוד גם דוחס לבד לפני שהשיחה מתמלאת. לכן ברוב המקרים אין סכנה שהוא ייתקע. הסיבה לנקות היא שיחה ממוקדת: תשובות טובות יותר, ופחות בזבוז מהמנוי (<a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>).</p>

            <h2>מה נשאר אחרי ניקוי</h2>
            <p>הפתק <a href="article-claude-md.html">CLAUDE.md</a> נשאר. קלוד קוד קורא אותו מחדש מהקובץ בתחילת כל שיחה, וגם אחרי דחיסה. מה שנכתב רק בשיחה, למשל &quot;תשתמש בכחול&quot;, נעלם אחרי clear ומסוכם אחרי compact.</p>
            <div class="note-box"><b>הכלל:</b> משהו שחשוב שיישאר לתמיד, כותבים ב-CLAUDE.md. משהו שחשוב רק להיום, אומרים בשיחה.</div>

            <h2>איך רואים כמה מלאה השיחה</h2>
            {rows_html([
                ("כותבים <code dir=ltr>/context</code>", "מופיעה רשת צבעונית שמראה מה ממלא את השיחה, והצעות לחסוך"),
                ("כותבים <code dir=ltr>/memory</code>", "פותח את הקבצים שקלוד קוד טוען בתחילת כל שיחה, כדי לערוך אותם"),
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה ההבדל בין clear ל-compact?", "הפקודה clear פותחת שיחה חדשה וריקה. הפקודה compact מקצרת את השיחה הנוכחית לתקציר ומשאיר אותה פתוחה."),
                ("אם כתבתי clear, אפשר להחזיר את השיחה?", "כן. הפקודה <code dir=ltr>/resume</code> מציגה את השיחות הקודמות. כדאי לתת שם: <code dir=ltr>/clear שם-המשימה</code>."),
                ("האם clear מוחק את CLAUDE.md?", "לא. הקובץ נשאר בתיקייה, והשיחה החדשה קוראת אותו שוב."),
                ("איך מנקים את הזיכרון של קלוד קוד?", "את השיחה מנקים עם clear. את מה שנשמר בין שיחות עורכים ב-<code dir=ltr>/memory</code>."),
                ("מתי שיחה נחשבת ארוכה מדי?", 'כשעוברים למשימה אחרת, או כשהוא חוזר על טעויות ישנות. <code dir=ltr>/context</code> מראה כמה מלא. עוד: <a href="article-claude-code-tips.html">קלוד קוד טיפים למתחילים</a>.'),
            ])}
            <p class="more-link">רוצים להוציא משימה צדדית מהשיחה? <a href="article-claude-code-subagents.html">subagents, סוכני משנה</a>. עוד על מה שקלוד קוד זוכר: <a href="article-claude-md.html">מה זה CLAUDE.md</a>. ואיך כותבים בקשה טובה: <a href="guide-18.html">פרק במדריך</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/commands" target="_blank" rel="noopener">Commands</a>, <a href="https://code.claude.com/docs/en/best-practices" target="_blank" rel="noopener">Best practices</a>, <a href="https://code.claude.com/docs/en/context-window" target="_blank" rel="noopener">Context window</a>. נבדק ב-9 בדצמבר 2026.</p>"""
,
    seo_title="clear או compact בקלוד קוד: מתי מנקים שיחה",
    lead="clear פותח שיחה חדשה, compact מכווץ את הנוכחית לתקציר. מתי משתמשים בכל אחד, מה נשאר אחרי ניקוי ואיך רואים כמה מלא.",
    visual=ILL_CLEAR,
    date="9 בדצמבר 2026",
)

build_article(
    "article-claude-code-subagents.html",
    "Subagents בקלוד קוד: מה זה סוכני משנה ואיך יוצרים אחד",
    "מה זה subagents (סוכני משנה) בקלוד קוד, אילו קיימים מראש, איך יוצרים סוכן משלכם ומתי זה שווה את זה.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>Subagent (סוכן משנה) הוא עוזר שקלוד קוד שולח לעשות משימה צדדית, בחלון שיחה משלו. כשהוא מסיים, רק סיכום קצר חוזר אליכם.</p>
            <p>דמיינו מנהל במשרד. במקום לחפש בעצמו בכל הארכיון, הוא שולח עובד, והעובד חוזר עם פתק אחד. הארכיון כולו נשאר אצל העובד, ושולחן המנהל נשאר נקי.</p>

            <h2>איך זה עובד</h2>
            {rows_html([
                ("חלון משלו", "לכל סוכן משנה יש שיחה נפרדת, עם הנחיות, כלים והרשאות משלו. מה שהוא קורא ומחפש לא ממלא את השיחה שלכם"),
                ("קלוד מחליט מתי", "הוא קורא את התיאור (description) של כל סוכן, ושולח אליו משימה שמתאימה. אפשר גם לבקש בשם: &quot;תשתמש בסוכן code-reviewer&quot;"),
                ("חוזר רק סיכום", "זה כל העניין. שיחה ארוכה מתמלאת מהר (<a href='article-claude-code-clear-compact.html'>מתי מנקים שיחה</a>), וסוכן משנה לוקח את הרעש החוצה"),
                ("המכסה משותפת", "הבקשות של סוכן משנה נספרות באותה מכסה של המנוי. הוא לא חינם, הוא רק מסודר יותר (<a href='article-claude-code-price.html'>כמה עולה קלוד קוד</a>)"),
            ])}

            <h2>מי כבר קיים</h2>
            <p>קלוד קוד מגיע עם כמה סוכני משנה מובנים, ומשתמש בהם לבד כשצריך.</p>
            {table(["שם", "מה הוא עושה", "עורך קבצים?"], [
                ["<bdi dir=ltr>Explore</bdi>", "מחפש וקורא בקוד, מהר", "לא"],
                ["<bdi dir=ltr>Plan</bdi>", "מתכנן לפני שבונים (<bdi dir=ltr>plan mode</bdi>)", "לא"],
                ["<bdi dir=ltr>general-purpose</bdi>", "משימות מורכבות שדורשות גם חיפוש וגם פעולה", "כן"],
            ])}
            <p>לכן ברוב המקרים לא צריך ליצור כלום. מבקשים &quot;תבדוק איפה מוגדר הכפתור&quot;, והוא כבר שולח את Explore.</p>

            <h2>איך יוצרים סוכן משלכם</h2>
            {rows_html([
                ("הדרך הקלה: מבקשים", "כותבים לקלוד קוד: &quot;תיצור סוכן משנה שבודק את האתר שלי לפני שאני מעלה אותו&quot;. הוא כותב את הקובץ בשבילכם"),
                ("מה זה קובץ כזה", "קובץ טקסט (<bdi dir=ltr>Markdown</bdi>) עם כמה שורות בראש: <code dir=ltr>name</code> (שם), <code dir=ltr>description</code> (מתי להשתמש בו), ואופציונלי <code dir=ltr>tools</code> (אילו כלים מותר לו) ו-<code dir=ltr>model</code>. מתחתיהן כותבים לו מי הוא ומה לעשות"),
                ("איפה הוא יושב", "בתיקייה <code dir=ltr>.claude/agents/</code> בפרויקט, כך שהוא שייך רק לפרויקט הזה. או ב-<code dir=ltr>~/.claude/agents/</code>, ואז הוא זמין בכל הפרויקטים שלכם"),
            ])}
            <div class="note-box"><b>טיפ:</b> מתאר טוב אומר מתי להפעיל. &quot;בודק קוד אחרי כל שינוי&quot; עובד יותר טוב מ&quot;סוכן בדיקות&quot;. ואם הסוכן רק קורא, אל תתנו לו כלי עריכה.</div>

            <h2>מתי זה שווה</h2>
            {duo([
                ("כן", "משימה צדדית", "חיפוש בהרבה קבצים, בדיקת האתר, קריאת לוגים. אתם צריכים רק את המסקנה."),
                ("לא", "עבודה הלוך-חזור", "אם אתם מתקנים ומשנים תוך כדי, עדיף להישאר בשיחה הראשית ולא לשלוח החוצה."),
            ])}
            <p>ויש גם <bdi dir=ltr>agent teams</bdi>: כמה שיחות שלמות שעובדות יחד ומדברות זו עם זו. זה ניסיוני, כבוי כברירת מחדל, ועולה יותר. לרוב מי שלא מתכנת לא צריך אותו.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה subagents בקלוד קוד?", "עוזרים שקלוד קוד שולח למשימות צדדיות. לכל אחד חלון שיחה, כלים והרשאות משלו, ורק סיכום חוזר לשיחה שלכם."),
                ("איך יוצרים subagent?", "מבקשים מקלוד קוד שייצור אחד, או כותבים קובץ בתיקייה <code dir=ltr>.claude/agents/</code>. חובה שם ותיאור, והשאר אופציונלי."),
                ("מה ההבדל בין subagent לסקיל?", "סקיל הוא הוראות שקלוד קוד טוען לשיחה שלכם. סוכן משנה עובד בחלון נפרד ומחזיר סיכום. על סקילים: <a href='article-claude-skills.html'>סקילים בקלוד</a>."),
                ("האם subagents עולים כסף?", "הם נספרים באותה מכסה של המנוי, ולכן יש ממה לחסוך אם מגדירים להם דגם קל יותר. אין חיוב נפרד עליהם."),
                ("צריך לדעת לתכנת כדי ליצור סוכן?", "לא. הקובץ הוא טקסט רגיל בעברית או באנגלית, וקלוד קוד יכול לכתוב אותו בשבילכם."),
            ])}
            <p class="more-link">עוד על דרכים להתאים את קלוד קוד: <a href='article-claude-md.html'>מה זה CLAUDE.md</a> ו<a href='article-claude-code-hooks.html'>hooks</a>.</p>
            <p class="more-link">לא בטוחים מה זה סוכן בכלל? <a href='article-what-is-ai-agent.html'>מה זה סוכן AI</a>.</p>
            <p class="more-link">עם סוכן משנה אפשר לסרוק פרויקט גדול. כך <a href='article-claude-code-init.html'>/init</a> עובד במצב המפורט.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href='course.html'>קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/sub-agents" target="_blank" rel="noopener">Subagents</a>, <a href="https://code.claude.com/docs/en/agent-teams" target="_blank" rel="noopener">Agent teams</a>. נבדק ב-10 בדצמבר 2026.</p>"""
,
    seo_title="Subagents בקלוד קוד: מה זה ואיך יוצרים",
    lead="סוכן משנה הוא עוזר שקלוד קוד שולח למשימה צדדית, בחלון משלו. רק סיכום חוזר. מי קיים, איך יוצרים אחד ומתי זה שווה.",
    visual=ILL_SUB,
    date="10 בדצמבר 2026",
)

build_article(
    "article-claude-code-init.html",
    "הפקודה init בקלוד קוד: איך יוצרים CLAUDE.md לפרויקט קיים",
    "מה עושה הפקודה init בקלוד קוד, מה קורה כשכבר יש CLAUDE.md, מה המצב האינטראקטיבי ומה לתקן בקובץ שהיא כותבת.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p><code dir=ltr>/init</code> היא פקודה בקלוד קוד שקוראת את הפרויקט שלכם וכותבת לו קובץ <a href='article-claude-md.html'>CLAUDE.md</a>: איך בונים, איך בודקים ואילו כללים נהוגים. מריצים פעם אחת בתחילת העבודה על פרויקט.</p>
            <p>דמיינו עובד חדש שמגיע למשרד. במקום להסביר לו הכל בעל פה, הוא עובר על התיקיות ורושם לעצמו דף הוראות. אתם רק קוראים את הדף ומתקנים מה שטעה.</p>

            <h2>מה הוא עושה</h2>
            {rows_html([
                ("קורא את הפרויקט", "לפי התיעוד של Anthropic, קלוד קוד מנתח את הקוד ויוצר קובץ עם פקודות בנייה, הוראות בדיקה וכללי עבודה של הפרויקט"),
                ("קורא כללים של כלים אחרים", "אם יש בפרויקט כללים שנכתבו ל-Cursor או ל-Copilot, הוא לוקח מהם את מה שרלוונטי"),
                ("איפה הקובץ יושב", "בתיקיית הפרויקט, ב-<code dir=ltr>./CLAUDE.md</code> או ב-<code dir=ltr>./.claude/CLAUDE.md</code>. ואפשר לפתוח ולערוך אותו עם <code dir=ltr>/memory</code>"),
            ])}

            <h2>אם כבר יש CLAUDE.md</h2>
            <p>לא נורא. לפי התיעוד, כשהקובץ כבר קיים, <code dir=ltr>/init</code> מציע שיפורים ולא מוחק את מה שכתבתם.</p>
            <div class="note-box"><b>ובכל זאת:</b> אם הקובץ שלכם חשוב לכם, שמרו עותק לפני. זה לוקח שנייה.</div>

            <h2>המצב האינטראקטיבי</h2>
            <p>יש גרסה מפורטת יותר. מגדירים משתנה בשם <code dir=ltr>CLAUDE_CODE_NEW_INIT=1</code> לפני שמריצים, ואז <code dir=ltr>/init</code> עובד בשלבים.</p>
            {table(["", "רגיל", "עם <bdi dir=ltr>CLAUDE_CODE_NEW_INIT=1</bdi>"], [
                ["מה קורה", "כותב קובץ", "שואל קודם מה להקים"],
                ["מה אפשר להקים", "CLAUDE.md", "CLAUDE.md, סקילים ו-hooks"],
                ["בדיקה לפני כתיבה", "אין", "מציג הצעה ואתם מאשרים"],
            ])}
            <p>במצב הזה הוא גם שולח <a href='article-claude-code-subagents.html'>סוכן משנה</a> לסרוק את הקוד, ושואל שאלות על מה שלא הבין. אפשר להשאיר את המשתנה מוגדר, הוא משנה רק את הדרך שבה <code dir=ltr>/init</code> רץ.</p>

            <h2>מה עושים אחרי</h2>
            {rows_html([
                ("קוראים את הקובץ", "הוא טיוטה. מוצאים דבר אחד שהוא טעה בו ודבר אחד שחסר, ומתקנים"),
                ("מקצרים", "הקובץ נטען בתחילת כל שיחה, וכל שורה לוקחת מקום. משאירים רק מה שקלוד קוד היה טועה בלי זה"),
                ("מוחקים מובן מאליו", "שורה כמו &quot;כתוב קוד נקי&quot; לא עוזרת לאף אחד. שורה כמו &quot;מריצים בדיקות עם הפקודה הזאת&quot; כן"),
                ("מוסיפים עם הזמן", "כל פעם שקלוד קוד טועה באותו דבר פעמיים, מוסיפים לקובץ שורה. על הכללים עצמם: <a href='article-claude-md.html'>מה זה CLAUDE.md</a>"),
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה עושה /init בקלוד קוד?", "קורא את הפרויקט ויוצר קובץ CLAUDE.md עם פקודות בנייה, הוראות בדיקה וכללי עבודה."),
                ("מה קורה אם כבר יש CLAUDE.md?", "לפי התיעוד של Anthropic, /init מציע שיפורים ולא דורס את הקובץ הקיים."),
                ("צריך להריץ /init בכל שיחה?", "לא. פעם אחת לפרויקט. הקובץ נשאר ונטען לבד בכל שיחה. אחרי ניקוי שיחה הוא נטען שוב (<a href='article-claude-code-clear-compact.html'>clear או compact</a>)."),
                ("מה זה CLAUDE_CODE_NEW_INIT?", "משתנה שמפעיל מצב אינטראקטיבי: קלוד קוד שואל מה להקים, סורק את הקוד ומציג הצעה לפני שהוא כותב."),
                ("צריך לדעת לתכנת כדי להשתמש ב-/init?", "לא. מקלידים את הפקודה וקוראים מה יצא. הקובץ כתוב בטקסט רגיל, ואפשר לבקש מקלוד קוד לתקן אותו בעברית."),
            ])}
            <p class="more-link">עוד על דרכים להתאים את קלוד קוד: <a href='article-claude-code-hooks.html'>hooks</a> ו<a href='article-claude-code-subagents.html'>subagents</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href='course.html'>קורס קלוד קוד בחינם ובעברית</a>, או <a href='guide-18.html'>איך כותבים בקשה טובה</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/memory" target="_blank" rel="noopener">How Claude remembers your project</a>, <a href="https://code.claude.com/docs/en/commands" target="_blank" rel="noopener">Commands</a>. נבדק ב-11 בדצמבר 2026.</p>"""
,
    seo_title="קלוד קוד init: יוצרים CLAUDE.md לפרויקט קיים",
    lead="הפקודה init קוראת את הפרויקט וכותבת לו CLAUDE.md. מה היא עושה, מה קורה כשהקובץ כבר קיים, ומה לתקן אחריה.",
    visual=ILL_INIT,
    date="11 בדצמבר 2026",
)

build_article(
    "article-claude-context-window.html",
    "חלון ההקשר בקלוד: מה זה, כמה הוא גדול ומה ממלא אותו",
    "מה זה חלון ההקשר (context window) של קלוד, מה ממלא אותו בקלוד קוד, מה אומר 1M ומה עושים כשהוא מתמלא.",
    5,
    f"""
            <h2>התשובה הקצרה</h2>
            <p>חלון ההקשר הוא כל מה שקלוד רואה ברגע נתון: ההוראות שלכם, הקבצים שקרא, התשובות שלו, והכלים שמחוברים אליו. כשהוא מתמלא, הוא פשוט לא רואה יותר, ולכן קלוד קוד מכווץ אותו לבד.</p>
            <p>דמיינו שולחן עבודה. מה שעל השולחן, קלוד רואה ועובד איתו. מה שנשאר במגירה, הוא לא זוכר. השולחן בגודל קבוע, ואם מניחים עליו עוד ועוד ניירות, צריך לפנות מקום.</p>

            <h2>מה ממלא את החלון</h2>
            {rows_html([
                ("לפני שהקלדתם משהו", "לפי התיעוד של Anthropic, <a href='article-claude-md.html'>CLAUDE.md</a>, הזיכרון האוטומטי, שמות הכלים של <a href='article-what-is-mcp.html'>MCP</a> ותיאורי הסקילים כבר נטענים"),
                ("בזמן העבודה", "כל קובץ שקלוד קוד קורא מוסיף לחלון, וגם כל תשובה שלו"),
                ("דברים שלא רואים", "גם תוכן שלא מופיע לכם במסך נספר, כמו תוצאות של כלים"),
                ("התשובה עצמה", "גם מה שקלוד כותב בחזרה תופס מקום"),
            ])}

            <h2>200 אלף או מיליון</h2>
            <p>גודל החלון נמדד בטוקנים, יחידות קטנות של טקסט, בערך מילה או חלק ממילה. לפי תיעוד ה-API של Anthropic, לדגמים מסוימים יש חלון של <bdi dir=ltr>200K</bdi> טוקנים, ולדגמים אחרים <bdi dir=ltr>1M</bdi>, מיליון.</p>
            {table(["", "חלון רגיל", "חלון של 1M"], [
                ["גודל", "200 אלף טוקנים", "מיליון טוקנים"],
                ["מתי מתאים", "משימות קצרות ובינוניות", "פרויקט גדול או שיחה ארוכה"],
                ["אילו דגמים", "דגמים ישנים יותר", "בין היתר Opus 5.5, Sonnet 5.5, Haiku 5.5 ו-Fable 5.2"],
            ])}
            <div class="note-box"><b>חשוב:</b> חלון גדול לא אומר תשובות טובות יותר. Anthropic כותבת שככל שהחלון מתמלא, הדיוק והזכירה יורדים. לכן עדיף חלון מסודר מחלון מלא.</div>
            <p>איזה דגם נותן לכם חלון של מיליון תלוי במנוי שלכם. את הרשימה העדכנית בודקים בתיעוד של קלוד קוד, בעמוד <bdi dir=ltr>model-config</bdi>.</p>

            <h2>מה עושים כשהוא מתמלא</h2>
            {rows_html([
                ("בודקים מה תופס מקום", "מקלידים <code dir=ltr>/context</code> ורואים פירוט לפי קטגוריות, כולל אילו קבצי CLAUDE.md נטענו"),
                ("מכווצים עם מיקוד", "<code dir=ltr>/compact</code> עם הוראה, למשל &quot;תתמקד בתיקון של ההתחברות&quot;. כך הסיכום שומר מה שחשוב"),
                ("מנקים בין משימות", "<code dir=ltr>/clear</code> כשעוברים לנושא אחר. על ההבדל: <a href='article-claude-code-clear-compact.html'>clear או compact</a>"),
                ("שולחים עבודה החוצה", "<a href='article-claude-code-subagents.html'>סוכן משנה</a> קורא בחלון משלו, ורק סיכום חוזר אליכם"),
                ("משאירים אוטומטי", "קלוד קוד מכווץ לבד כשהחלון מתקרב לגבול, כך ששיחה ארוכה לא נפסקת באמצע"),
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה חלון הקשר (context window) בקלוד?", "כל הטקסט שקלוד יכול להתייחס אליו כשהוא עונה: ההוראות, הקבצים, השיחה וגם התשובה עצמה. כמו זיכרון עבודה."),
                ("מה זה 1M בקלוד?", "מיליון טוקנים, חלון גדול פי חמישה מהרגיל של 200 אלף. הוא קיים רק בדגמים מסוימים."),
                ("איך רואים כמה מהחלון מלא?", "מקלידים <code dir=ltr>/context</code> בקלוד קוד ומקבלים פירוט לפי קטגוריות."),
                ("מה קורה כשהחלון מתמלא?", "קלוד קוד מחליף את השיחה בסיכום מובנה וממשיך. הקובץ CLAUDE.md שבשורש הפרויקט נטען מחדש אחרי הכיווץ."),
                ("צריך לדעת לתכנת כדי לנהל את החלון?", "לא. שלוש פקודות מספיקות: <code dir=ltr>/context</code>, <code dir=ltr>/compact</code> ו-<code dir=ltr>/clear</code>."),
            ])}
            <p class="more-link">עוד על שיחות ארוכות: <a href='article-claude-code-tips.html'>קלוד קוד טיפים למתחילים</a> ו<a href='article-claude-code-init.html'>/init</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href='course.html'>קורס קלוד קוד בחינם ובעברית</a>, או <a href='guide-18.html'>איך כותבים בקשה טובה</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/context-window" target="_blank" rel="noopener">Context window</a>, <a href="https://platform.claude.com/docs/en/build-with-claude/context-windows" target="_blank" rel="noopener">Context windows (API)</a>. נבדק ב-12 בדצמבר 2026.</p>"""
,
    seo_title="חלון ההקשר בקלוד: מה זה ומה אומר 1M",
    lead="חלון ההקשר הוא השולחן שעליו קלוד עובד. מה ממלא אותו, מה ההבדל בין 200 אלף למיליון, ומה עושים כשהוא מתמלא.",
    visual=ILL_CTX,
    date="12 בדצמבר 2026",
)

build_article(
    "article-what-is-ai-agent.html",
    "מה זה סוכן AI? הסבר פשוט, ואיך בונים אחד עם קלוד",
    "מה זה סוכן AI, במה הוא שונה מצ'אט רגיל, איזה סוכנים כבר קיימים בקלוד ואיך בונים סוכן משלכם בלי לתכנת.",
    5,
    f"""
            <h2>מה זה סוכן AI</h2>
            <p>סוכן AI הוא תוכנה שמקבלת מטרה ומחליטה בעצמה מה הצעדים כדי להגיע אליה. היא משתמשת בכלים: קוראת קבצים, מחפשת, כותבת, בודקת מה יצא, ומתקנת.</p>
            <p>דמיינו את ההבדל בין מדריך מתכון לבין טבח. מדריך נותן לכם הוראות ואתם מבצעים. טבח מקבל &quot;תכין ארוחת ערב&quot; ובונה את הדרך לבד. סוכן הוא הטבח.</p>
            <p>Anthropic מגדירה את זה ככה: סוכנים הם מערכות שבהן המודל מנהל בעצמו את התהליך ואת השימוש בכלים, ושומר שליטה על האופן שבו הוא משלים את המשימה.</p>

            <h2>מה ההבדל בין סוכן לצ'אט</h2>
            {table(["", "צ'אט רגיל", "סוכן"], [
                ["מה אתם נותנים", "שאלה", "מטרה"],
                ["מה קורה", "תשובה אחת, ואתם ממשיכים", "כמה צעדים ברצף, בלי שתתערבו"],
                ["כלים", "בדרך כלל אין", "קבצים, דפדפן, חיבורים לאפליקציות"],
                ["מי בודק", "אתם", "הוא בודק את עצמו, ואתם רואים את התוצאה"],
            ])}
            <p>אם אתם עדיין לא מכירים את הצ'אט עצמו: <a href="article-what-is-claude.html">מה זה קלוד</a>.</p>

            <h2>איזה סוכנים כבר קיימים בקלוד</h2>
            {rows_html([
                ("קלוד קוד", "סוכן שעובד על תיקיית פרויקט: קורא, כותב ומריץ. הוא מקבל משימה ומתכנן בעצמו את הצעדים (<a href='article-what-is-claude-code.html'>מה זה קלוד קוד</a>)"),
                ("סוכני משנה", "סוכן קטן שקלוד קוד שולח למשימה צדדית, בחלון משלו (<a href='article-claude-code-subagents.html'>subagents</a>)"),
                ("קלוד על הקבצים שלכם", "לפי האתר של Anthropic, אפשר לתת לקלוד מטרה, והוא עובד על התיקיות והכלים שבחרתם ומחזיר עבודה לבדיקה (<a href='article-claude-code-vs-cowork.html'>קלוד קוד מול Cowork</a>)"),
            ])}

            <h2>איך בונים סוכן AI בקלוד</h2>
            <p>יש שלוש רמות. מתחילים מהראשונה.</p>
            {rows_html([
                ("1. מבקשים מקלוד קוד", "כותבים מה הסוכן צריך לעשות, והוא יוצר אותו בשבילכם. למשל סוכן שבודק את האתר לפני שאתם מעלים אותו. זה לא דורש קוד"),
                ("2. כותבים לו הוראות קבועות", "קובץ טקסט שמסביר לסוכן מי הוא, מה מותר לו ומה לא (<a href='article-claude-md.html'>CLAUDE.md</a>), ואפשר גם <a href='article-claude-skills.html'>סקילים</a> לפעולות שחוזרות"),
                ("3. חיבור לאפליקציות", "כדי שהסוכן יפתח מייל או גיליון, מחברים אליו כלים דרך <a href='article-what-is-mcp.html'>MCP</a>"),
            ])}
            <p>למי שמתכנת, יש גם Agent SDK של Anthropic: ספרייה בפייתון ובטייפסקריפט שנותנת לכם את אותם כלים ואותו לב שמפעילים את קלוד קוד, בתוך אפליקציה משלכם.</p>
            <div class="note-box"><b>כלל פשוט:</b> מתחילים בסוכן עם משימה אחת קטנה, ורק אחרי שהיא עובדת מוסיפים עוד.</div>

            <h2>האם סוכן AI בחינם</h2>
            <p>סוכן שבניתם בקלוד קוד נספר במכסה של המנוי שלכם. בתוכנית החינמית אין קלוד קוד, ולכן צריך מנוי בתשלום. את המחירים בודקים באתר של Anthropic, והפירוט כאן: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה סוכן AI?", "תוכנה שמקבלת מטרה, מתכננת את הצעדים בעצמה ומשתמשת בכלים כדי להשלים אותה."),
                ("מה ההבדל בין סוכן AI לצ'אט?", "בצ'אט שואלים ומקבלים תשובה. סוכן מקבל מטרה ומבצע כמה צעדים ברצף, כולל פעולות בקבצים ובאפליקציות."),
                ("איך בונים סוכן AI בקלוד?", "הדרך הקלה: מבקשים מקלוד קוד ליצור סוכן. אחר כך מוסיפים הוראות קבועות, סקילים וחיבורים לאפליקציות."),
                ("אפשר לבנות סוכן AI בלי לדעת לתכנת?", "כן. קלוד קוד כותב את הקבצים בשבילכם, ואתם מתארים בעברית מה הסוכן צריך לעשות."),
                ("סוכן AI בעברית אפשרי?", "כן. קלוד מבין ועונה בעברית, וההוראות לסוכן יכולות להיות בעברית."),
                ("אפשר ליצור סוכן AI בוואטסאפ?", "זה דורש חיבור חיצוני לוואטסאפ, וזה כבר שלב מתקדם. הפרטים: <a href='article-whatsapp-ai-agent.html'>סוכן AI בוואטסאפ</a>. מומלץ קודם לבנות סוכן שעובד על קבצים, ורק אחר כך לחבר אפליקציות."),
            ])}
            <p class="more-link">רוצים שיעזור גם בפרסום? <a href="article-claude-meta-ads.html">קמפיין ממומן עם קלוד</a>.</p>
            <p class="more-link">סוכן אישי שמתחיל לעבוד לפני שמבקשים: <a href="article-claude-duet.html">קלוד דואט</a>. והסוכן של מטא: <a href="article-muse-vs-claude.html">מיוז או קלוד</a>.</p>
            <p class="more-link">ורוצים לדבר איתו מהטלפון? <a href="article-whatsapp-ai-agent.html">סוכן AI בוואטסאפ</a>.</p>
            <p class="more-link">סוכן לעסק קטן, עם חשבוניות ולקוחות: <a href="article-ai-agent-for-business.html">סוכן AI לעסק</a>. ומשימות שרצות לבד לפי שעון: <a href="article-ai-automation.html">אוטומציה עם AI</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-18.html">איך כותבים בקשה טובה</a>.</p>
            <p class="art-src">מקורות: <a href="https://www.anthropic.com/engineering/building-effective-agents" target="_blank" rel="noopener">Building effective agents</a>, <a href="https://code.claude.com/docs/en/agent-sdk/overview" target="_blank" rel="noopener">Agent SDK overview</a>, <a href="https://claude.com/product/cowork" target="_blank" rel="noopener">Claude Cowork</a>. נבדק ב-13 בדצמבר 2026.</p>"""
,
    seo_title="מה זה סוכן AI? הסבר פשוט ואיך בונים אחד",
    lead="סוכן AI מקבל מטרה ומחליט לבד על הצעדים. במה הוא שונה מצ'אט, אילו סוכנים כבר קיימים בקלוד ואיך בונים אחד בלי לתכנת.",
    visual=ILL_AGENT,
    date="13 בדצמבר 2026",
)

ILL_ADS = """<div class="ill ill-bk ill-sc" aria-hidden="true">
    <div class="bk-box dr"><b>אתם כותבים</b><span>"פיצרייה בחיפה"</span><span>"50 ש״ח ליום"</span><span>"שיזמינו בטלפון"</span></div>
    <div class="bk-go"><i></i><em>סקיל קמפיינר</em><i></i></div>
    <div class="bk-box dr"><b>קלוד מכין</b><span>קהל ואזור</span><span>3 מודעות בעברית</span><span>מחכה לאישור</span></div>
</div>"""

build_article(
    "article-claude-meta-ads.html",
    "קמפיין ממומן עם קלוד: האם זה איכותי והאם זה בטוח",
    "קלוד יכול להכין קמפיין ממומן בפייסבוק ובגוגל: קהל, מודעות ותקציב. איך מתקינים סקיל קמפיינר ישראלי, מה הוא יודע ואיך שומרים על הכסף.",
    6,
    f"""
            <h2>אפשר באמת להכין קמפיין ממומן עם קלוד?</h2>
            <p>כן. קלוד בוחר קהל, כותב מודעות בעברית, מחלק תקציב ומסביר מה לבדוק אחרי שבוע. אם מחברים אותו לחשבון המודעות, הוא יכול גם להקים את הקמפיין בעצמו.</p>
            <p>האיכות תלויה במה שהוא יודע על העסק ועל ישראל. בלי הכוונה הוא כותב מודעות שנשמעות מתורגמות, ושוכח דברים כמו מע"מ ושבת. בשביל זה יש סקיל: דף הוראות שקלוד קורא לפני שהוא מתחיל לעבוד, כמו תדריך לעובד חדש. <a href="article-claude-skills.html">עוד על סקילים</a>.</p>
            {table(["", "קלוד עושה", "נשאר אצלכם"], [
                ["קהל", "מציע אזור, גילאים ותחומי עניין", "להגיד מי באמת קונה מכם"],
                ["מודעות", "כותב כמה גרסאות בעברית", "לבדוק שכל מילה ומחיר נכונים"],
                ["תמונות", "כותב מה לצלם ומה יופיע בסרטון", "לצלם את העסק עצמו"],
                ["תקציב", "מחשב כמה קליקים ולידים לצפות", "לקבוע תקרה ולאשר"],
                ["אחרי העלייה", "קורא את הנתונים ומסביר", "להחליט מה עוצרים"],
            ])}

            <h2>סקיל קמפיינר ישראלי, בחינם</h2>
            <p>באתר Skills IL יש סקיל בשם <a href="https://agentskills.co.il/he/skills/marketing-growth/israeli-paid-ads" target="_blank" rel="noopener">פרסום ממומן ישראלי</a>. הוא בקוד פתוח, ועובד על פייסבוק, אינסטגרם, גוגל, טיקטוק ולינקדאין. קראנו את ההוראות שלו, ואלה הדברים שקלוד רגיל מפספס:</p>
            {rows_html([
                ("מחירים", "המחיר במודעה כולל מע\"מ, כמו שהחוק דורש"),
                ("שבת וחגים", "מוריד או עוצר את הפרסום בשעות שהקהל שלכם לא שם"),
                ("עברית", "פונה בלשון יחיד ובשפה של יום-יום, ומכסה כמה צורות של אותה מילה בחיפוש"),
                ("אזור", "לא מפרסם בכל הארץ לעסק שעובד בעיר אחת"),
                ("מדידה", "קודם בודקים שהלידים נספרים, ורק אחר כך מוציאים כסף"),
                ("פרטיות", "לא מעלה רשימת לקוחות לפייסבוק בלי שהם הסכימו לזה"),
            ])}
            <p>הסקיל עצמו כותב שמחירי הקליק שבו הם הערכה ולא נתון שנמדד בישראל. אל תבנו עליהם תקציב. את המחיר האמיתי תראו בחשבון שלכם אחרי כמה ימים.</p>

            <h2>איך מתקינים את הסקיל</h2>
            <p><b>שלב 1:</b> נכנסים ל<a href="https://agentskills.co.il/he/skills/marketing-growth/israeli-paid-ads" target="_blank" rel="noopener">עמוד של הסקיל</a> ולוחצים "הורדת ZIP".</p>
            <p><b>שלב 2:</b> בקלוד פותחים Customize ואז Skills.</p>
            <p><b>שלב 3:</b> לוחצים על הפלוס, בוחרים Upload a skill ומעלים את הקובץ.</p>
            <p><b>שלב 4:</b> פותחים שיחה חדשה וכותבים מה רוצים לפרסם. קלוד מפעיל את הסקיל לבד.</p>

            <h2>מה כותבים לקלוד</h2>
            <p>ככל שתיתנו יותר פרטים על העסק, המודעות יהיו פחות כלליות. בקשה לדוגמה, תחליפו את הפרטים בשלכם:</p>
            {rows_html([
                ("העסק", "יש לי פיצרייה בחיפה, משלוחים עד 5 ק\"מ"),
                ("המטרה", "שיתקשרו להזמין בימים ראשון עד רביעי, כשחלש"),
                ("התקציב", "50 ש\"ח ליום, שבועיים"),
                ("מה מיוחד", "בצק של 48 שעות, ומשפחתית ב-59 ש\"ח כולל מע\"מ"),
                ("הבקשה", "תכין קמפיין לפייסבוק ולאינסטגרם: קהל, 3 מודעות שונות ומה לצלם לכל אחת. לפני שאתה מתחיל, תשאל אותי מה שחסר לך"),
            ])}
            <p>את התוצאה אפשר להעתיק ביד למנהל המודעות. בדרך הזאת קלוד בכלל לא נוגע בחשבון, וזו הדרך שמתאימה לקמפיין הראשון.</p>

            <h2>איך מחברים את קלוד לפייסבוק</h2>
            <p>למטא יש חיבור רשמי לקלוד, בגרסת בטא. לא צריך לדעת לתכנת. ב-Customize, Connectors מוסיפים חיבור מותאם עם הכתובת:</p>
            <p dir="ltr" style="text-align:right"><code>https://mcp.facebook.com/ads</code></p>
            <p>נכנסים עם חשבון הפייסבוק שמנהל את המודעות ומאשרים. חיבור מותאם עובד גם בקלוד החינמי, אבל רק אחד. זו בטא, אז יכול להיות שהחשבון שלכם עוד לא נתמך.</p>
            <p>בגוגל זה מסובך יותר. יש שרת רשמי, אבל צריך להתקין אותו לבד, והוא לא מקים קמפיינים ולא משנה תקציב. שם קלוד מכין, ואתם מעתיקים.</p>

            <h2>האם זה בטוח</h2>
            <p>כשקלוד רק כותב ואתם מעתיקים, אין סיכון לחשבון. כשהוא מחובר, הוא יכול להוציא כסף אמיתי. ככה שומרים:</p>
            {rows_html([
                ("תקרה בחשבון", "במנהל המודעות קובעים מגבלת הוצאה לחשבון. היא עוצרת הכל, גם אם קלוד טעה"),
                ("קודם לקרוא", "בשבוע הראשון מבקשים רק דוחות והסברים, בלי שינויים"),
                ("אישור לכל פעולה", "בהגדרות החיבור משאירים את הכלים שמשנים דברים על אישור ידני"),
                ("הכל מושהה", "כותבים לו: \"כל קמפיין חדש נוצר מושהה, ואני מפעיל\". אחר כך בודקים במנהל המודעות שזה באמת מושהה"),
                ("רק החיבור של מטא", "לא נותנים סיסמה או גישה לתוסף שלא מכירים"),
            ])}
            <p>יש מפרסמים שמתלוננים שחשבון נחסם אחרי שעבדו עם כלים אוטומטיים. לא מצאנו תשובה ברורה של מטא על זה. אם העסק חי מהחשבון הזה, תישארו בהעתקה ידנית או בקריאה בלבד.</p>

            <h2>איך יודעים אם הקמפיין טוב</h2>
            <p>לא לפי לייקים. סופרים כמה עלתה כל פנייה, וכמה מהפניות הפכו ללקוחות. אם שילמתם 700 ש"ח וקיבלתם 14 שיחות, כל שיחה עלתה 50 ש"ח. עכשיו תבדקו כמה הרווחתם ממי שהזמין.</p>
            <p>אל תשנו משהו כל יום. פייסבוק צריכה זמן ללמוד למי להראות את המודעה, ושינוי בתקציב או בקהל יכול להתחיל את הלימוד מחדש.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("קלוד יכול להחליף קמפיינר?", "לעסק קטן עם קמפיין אחד או שניים, לרוב כן. כשמוציאים אלפי שקלים בחודש, כדאי שמישהו שמבין יעבור על זה."),
                ("צריך לשלם על קלוד בשביל זה?", "אפשר להתחיל בחינם. מי שעובד עם זה כל יום יגיע מהר למגבלת השימוש, ואז צריך מנוי."),
                ("הסקיל מעלה את הקמפיין לבד?", "לא. הסקיל הוא הידע. כדי שקלוד יגע בחשבון צריך גם את החיבור של מטא."),
                ("קלוד מכין גם את התמונות למודעה?", "הוא כותב מה לצלם ומה יהיה כתוב. <a href='article-can-claude-create-images.html'>תמונות הוא לא מייצר</a>. תמונה אמיתית מהעסק עדיפה בכל מקרה."),
                ("כמה כסף צריך בשביל להתחיל?", "סכום שלא יכאב לכם להפסיד בשבועיים. קובעים אותו מראש כתקרה, ומגדילים רק אם הגיעו לקוחות."),
            ])}
            <p class="more-link">מה זה בכלל חיבור כזה? <a href="article-what-is-mcp.html">מה זה MCP, בהסבר פשוט</a>. ולעסק קטן: <a href="article-ai-agent-for-business.html">סוכן AI לעסק</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://agentskills.co.il/he/skills/marketing-growth/israeli-paid-ads" target="_blank" rel="noopener">Skills IL</a>, <a href="https://business.meta.com/news/meta-ads-ai-connectors/" target="_blank" rel="noopener">Meta</a>, <a href="https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server" target="_blank" rel="noopener">Google Ads</a>, <a href="https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp" target="_blank" rel="noopener">Claude Help Center</a>. נבדק ב-24 בדצמבר 2026.</p>""",
    seo_title="קמפיין ממומן עם קלוד: איכותי? בטוח?",
    lead="קלוד יכול להכין לכם קמפיין לפייסבוק, כולל קהל ומודעות בעברית. עם סקיל ישראלי הוא עושה את זה טוב יותר, ועם תקרת הוצאה גם רגוע יותר.",
    visual=ILL_ADS,
    date="24 בדצמבר 2026",
)

ILL_SCMCP = """<div class="ill ill-bk ill-sc" aria-hidden="true">
    <div class="bk-box gh"><b>Search Console</b><span>קלוד <em>100</em></span><span>ריפו <em>19</em></span><span>claude ai עברית <em>4</em></span></div>
    <div class="bk-go"><i></i><em>קריאה בלבד</em><i></i></div>
    <div class="bk-box dr"><b>העוזר שלכם</b><span>"איזה ביטוי עולה"</span><span>"מה לתקן קודם"</span><span>"כמה מהטלפון"</span></div>
</div>"""

build_article(
    "article-search-console-mcp.html",
    "Search Console MCP: איך מחברים אותו לעוזר AI",
    "Search Console MCP: מחברים את Search Console לעוזר AI ושואלים בעברית כמה קליקים קיבלתם. הצעדים, ומה אפשר לשאול.",
    5,
    f"""
            <h2>מה זה Search Console MCP</h2>
            <p>מתחברים פעם אחת, ואז במקום לסנן טבלאות ב-Search Console כותבים לעוזר שאלה ומקבלים מספרים. הוא רואה קליקים, חשיפות, אחוז הקלקה ומיקום, וקורא בלבד. אי אפשר לשנות דרכו כלום באתר.</p>
            <p>MCP הוא החיבור שנותן לעוזר לגעת במערכת חיצונית. אם המושג חדש: <a href="article-what-is-mcp.html">מה זה MCP, בהסבר פשוט</a>.</p>
            {rows_html([
                ("מה מחברים", "את Search Console של האתר שלכם, בחשבון הגוגל שבו אתם בעלים"),
                ("מה העוזר רואה", "ביטויים, עמודים, מדינות, מכשירים וימים, עד 25,000 שורות בבקשה"),
                ("מה הוא לא עושה", "לא מבקש אינדוקס, לא שולח מפת אתר ולא בודק כתובת"),
            ])}

            <h2>איך מחברים Search Console לעוזר AI</h2>
            <p>ההגדרה עצמה לפי המדריך של גוגל ומסמך העזרה של Claude, והצעדים:</p>
            <p><b>שלב 1:</b> ב-Google Cloud Console יוצרים פרויקט ומפעילים בו את Google Search Console API.</p>
            <p><b>שלב 2:</b> מגדירים אפליקציית OAuth מסוג External ויוצרים OAuth client מסוג Desktop app. מעתיקים את ה-Client ID ואת ה-Client Secret.</p>
            <p><b>שלב 3:</b> בקלוד נכנסים ל-Customize, Connectors ומוסיפים חיבור מותאם. הכתובת שמזינים:</p>
            <p dir="ltr" style="text-align:right"><code>https://searchconsole.googleapis.com/mcp</code></p>
            <p>מזינים את שני הקודים (<a href="https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp" target="_blank" rel="noopener">איך מוסיפים חיבור מותאם</a>).</p>
            <p><b>שלב 4:</b> כשמתבקשים הרשאה, בוחרים רק את <code dir="ltr">webmasters.readonly</code>. זו קריאה בלבד.</p>
            <p><b>שלב 5:</b> נכנסים עם חשבון הגוגל שיש לו גישה לאתר. אם גוגל כותבת שהאפליקציה לא אומתה, ממשיכים (בדרך כלל דרך Advanced). זו האפליקציה שיצרתם, אז זה בסדר.</p>
            <p>ההגדרה היא כמה מסכים ב-Google Cloud והעתקה של שני קודים.</p>

            <h2>מה שואלים אחרי שמתחברים</h2>
            <p>כותבים שאלה כמו שמדברים. כמה לדוגמה:</p>
            {rows_html([
                ("שאלה על ביטויים", "תראה לי 20 ביטויים שקיבלו חשיפות בחודש האחרון ולא קליקים"),
                ("שאלה על עמודים", "איזה עמוד איבד הכי הרבה קליקים בשבועיים האחרונים"),
                ("שאלה על מכשירים", "כמה מהקליקים מגיעים מהטלפון, וכמה מהמחשב"),
                ("שאלה על מדינות", "מאילו מדינות מגיעים הקליקים"),
            ])}

            <h2>למה הנתונים לא תמיד מסתכמים</h2>
            <p>ביטויים נדירים מוסתרים, ולכן סכום השורות קטן מסך הקליקים. הימים האחרונים עוד נספרים, ונראים כירידה שלא קרתה. שואלים עד לפני יומיים.</p>
            <p>למה עמוד לא נכנס לגוגל, זה כבר ב-Search Console עצמו: <a href="article-google-search-console.html">איך מאנדקסים אתר בגוגל</a>.</p>

            <h2>האם Search Console MCP בטוח</h2>
            <p>העוזר רואה נתונים ולא משנה כלום, כל עוד נתתם רק את ההרשאה webmasters.readonly. כדי לנתק לגמרי, מוחקים את אפליקציית ה-OAuth ב-Google Cloud, או מבטלים גישה ב-myaccount.google.com/permissions.</p>
            <p>אל תאשרו את ההרשאה webmasters (בלי readonly). היא נותנת גם כתיבה.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("איך מחברים Search Console לקלוד?", "ב-Customize, Connectors מוסיפים חיבור מותאם עם הכתובת searchconsole.googleapis.com/mcp, מזינים את ה-Client ID וה-Secret מ-Google Cloud, ובוחרים הרשאת קריאה בלבד."),
                ("אפשר לשנות משהו ב-Search Console דרך השרת?", "לא. שני הכלים שלו קוראים בלבד, ובהרשאת webmasters.readonly אי אפשר לכתוב בכלל."),
                ("האם צריך לדעת לתכנת?", "לא כותבים קוד. כן עוברים כמה מסכים ב-Google Cloud, וזה החלק הכי מסורבל בתהליך."),
                ("מה ההבדל בין השרת ל-Search Console API?", "השרת קורא מאותו API. ההבדל הוא שהעוזר שואל בעברית ולא צריך לכתוב קוד."),
            ])}
            <p class="more-link">רוצים ללמוד לעבוד עם עוזר AI צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-13.html">איך מחברים קונקטורים בקלוד</a>.</p>
            <p class="art-src">מקורות: <a href="https://www.searchenginejournal.com/google-server-lets-ai-assistants-query-search-console-data/602670/" target="_blank" rel="noopener">Search Engine Journal</a>, <a href="https://www.seroundtable.com/google-search-console-mcp-42834.html" target="_blank" rel="noopener">Search Engine Roundtable</a>, <a href="https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp" target="_blank" rel="noopener">Claude Help Center</a>.</p>""",
    seo_title="Search Console MCP: חיבור לעוזר AI",
    lead="מחברים את Search Console לעוזר AI ושואלים בעברית אילו ביטויים עולים. הצעדים, ומה אפשר לשאול.",
    visual=ILL_SCMCP,
    date="24 בדצמבר 2026",
)

build_article(
    "article-google-search-console.html",
    "איך מאנדקסים אתר בגוגל? המדריך ל-Google Search Console",
    "איך גורמים לגוגל להכניס את האתר שלכם לחיפוש: פותחים Google Search Console, מאמתים בעלות, שולחים מפת אתר ומבקשים אינדוקס. צעד אחרי צעד, בעברית.",
    6,
    f"""
            <h2>מה זה אינדוקס</h2>
            <p>דמיינו ספרייה ענקית. גוגל שולח רובוט שעובר בין אתרים וקורא אותם, ומה שהרובוט מצא נרשם בקטלוג של הספרייה. הקטלוג הזה נקרא אינדקס (index), והרישום בו נקרא אינדוקס.</p>
            <p>עמוד שלא נמצא בקטלוג לא יופיע בחיפוש, גם אם חיפשתם בדיוק את השם שלו. Google Search Console הוא כלי חינמי של גוגל שמראה מה הרובוט רואה באתר, ונותן לכם לבקש ממנו להיכנס.</p>

            <h2>מה צריך לפני שמתחילים</h2>
            {rows_html([
                ("חשבון גוגל", "אותו חשבון שבו משתמשים ב-Gmail. כדאי להשתמש באותו אחד שמחובר ל-<a href='lovable-guide-16.html'>Google Analytics</a>"),
                ("אתר שכבר באוויר", "בכתובת משלו. אם עוד אין לכם, <a href='article-website-online.html'>כך מעלים אתר לאוויר</a>"),
                ("גישה לאתר או לדומיין", "תצטרכו להוכיח שהאתר שלכם, בעזרת שינוי קטן באתר או בהגדרות של הדומיין"),
            ])}

            <h2>שלב 1: מוסיפים את האתר</h2>
            {steps([
                ("נכנסים לכלי", ["נכנסים ל-<a href='https://search.google.com/search-console' target='_blank' rel='noopener'>search.google.com/search-console</a> עם חשבון הגוגל שלכם."]),
                ("מוסיפים נכס", ["בתפריט שבפינה לוחצים על Add property (הוספת נכס). נכס הוא האתר שלכם בתוך הכלי."]),
                ("בוחרים סוג נכס", ["יש שני סוגים, והטבלה למטה מסבירה מה ההבדל."]),
            ])}
            {table(["סוג", "מה הוא מכסה", "איך מאמתים"], [
                ["דומיין (Domain)", "כל הכתובות של הדומיין: עם www ובלי, ב-http וב-https", "רשומת DNS אחת"],
                ["קידומת כתובת (URL prefix)", "רק הכתובת המדויקת שכתבתם", "קובץ HTML, תגית HTML, Google Analytics, Tag Manager או DNS"],
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> דומיין, אם יש לכם גישה להגדרות ה-DNS (למשל ב-<a href="lovable-guide-20.html">Cloudflare</a>). אם לא, קידומת כתובת עם תגית HTML או Google Analytics.</div>

            <h2>שלב 2: מוכיחים שהאתר שלכם</h2>
            <p>גוגל לא נותן לכל אחד לראות נתונים של אתר. צריך להוכיח שאתם הבעלים, כמו להראות תעודת זהות בבנק.</p>
            {duo([
                ("נכס דומיין", "רשומת DNS", "גוגל נותן שורת טקסט. מוסיפים אותה בהגדרות ה-DNS של הדומיין כרשומה מסוג TXT, ולוחצים Verify (אימות)."),
                ("נכס קידומת כתובת", "תגית HTML", "גוגל נותן שורת קוד. מבקשים מקלוד קוד או מ-Lovable להדביק אותה בראש דף הבית, מפרסמים, ולוחצים Verify."),
            ])}
            <p>ברשומת ה-DNS, בשדה השם כותבים @ ובשדה הערך מדביקים את הטקסט של גוגל. לפעמים האימות עובד אחרי דקות, ולפעמים לוקח יותר. אם הוא נכשל, מחכים ובודקים שוב.</p>
            <p>אם אתם מחוברים ל-Google Analytics עם אותו חשבון גוגל, ובנכס קידומת כתובת, אפשר לאמת גם דרכו בלחיצה אחת.</p>

            <h2>שלב 3: שולחים מפת אתר</h2>
            <p>מפת אתר (sitemap) היא רשימה של כל העמודים באתר, כמו תוכן עניינים בתחילת ספר. בלעדיה גוגל מגלה עמודים רק דרך קישורים, וזה איטי יותר.</p>
            {steps([
                ("בודקים שיש מפה", ["פותחים בדפדפן את <b>הכתובת-שלכם/sitemap.xml</b>. אם רואים רשימת כתובות, יש מפה. אם יש שגיאה, כותבים לקלוד קוד או ל-Lovable: &quot;צור לאתר קובץ sitemap.xml עם כל העמודים, וקובץ robots.txt שמפנה אליו&quot;, ומפרסמים."]),
                ("שולחים לגוגל", ["ב-Search Console לוחצים בתפריט על Sitemaps (מפות אתר), כותבים sitemap.xml ולוחצים Submit (שליחה)."]),
                ("בודקים סטטוס", ["הסטטוס Success (הצליח) אומר שגוגל קרא את המפה. הוא לא אומר שכל העמודים כבר באינדקס, זה לוקח זמן."]),
            ])}

            <h2>שלב 4: מבקשים אינדוקס לעמודים החשובים</h2>
            <p>מפת האתר מספרת לגוגל שהעמודים קיימים. בקשת אינדוקס אומרת לו להסתכל על עמוד מסוים עכשיו.</p>
            {steps([
                ("מדביקים כתובת", ["בשורת החיפוש שבראש Search Console מדביקים כתובת מלאה של עמוד, למשל דף הבית, ולוחצים Enter. זה כלי בדיקת הכתובת (URL Inspection)."]),
                ("קוראים את התשובה", ["אם כתוב URL is on Google, העמוד כבר באינדקס. אם כתוב URL is not on Google, הוא עדיין לא."]),
                ("מבקשים", ["לוחצים Request indexing (בקשת אינדוקס) ומחכים כדקה. כשמופיע Indexing requested, הבקשה נשלחה."]),
            ])}
            <p>עושים את זה לדף הבית ולכמה עמודים חשובים, לא לכל האתר. יש מכסה יומית קטנה, ובקשה חוזרת על אותו עמוד לא מזרזת כלום.</p>

            <h2>כמה זמן לוקח</h2>
            <p>מכמה ימים ועד כמה שבועות. אתר חדש לוקח יותר מאתר ותיק, כי גוגל עוד לא מכיר אותו. אין דרך לשלם כדי להאיץ את זה.</p>

            <h2>איך בודקים שהאתר באינדקס</h2>
            {rows_html([
                ("חיפוש בגוגל", "כותבים site:הכתובת-שלכם, למשל site:bob.co.il. אם יש תוצאות, הן העמודים שבאינדקס. אם אין, האתר עוד לא נכנס"),
                ("בדוח העמודים", "ב-Search Console נכנסים ל-Indexing ואז Pages. רואים כמה עמודים נכנסו (Indexed), וכמה לא (Not indexed) ולמה"),
            ])}

            <h2>למה עמוד לא נכנס לאינדקס</h2>
            <p>בדוח העמודים, כל עמוד שלא נכנס מגיע עם סיבה. אלה הנפוצות:</p>
            {table(["מה כתוב", "מה זה אומר", "מה עושים"], [
                ["Discovered - currently not indexed", "גוגל מכיר את הכתובת ועוד לא קרא אותה", "מחכים. אם עברו שבועות, מוסיפים קישור לעמוד מדף אחר באתר"],
                ["Crawled - currently not indexed", "גוגל קרא את העמוד והחליט לא להכניס", "משפרים את התוכן, אם הוא קצר או דומה לעמוד אחר, ומבקשים אינדוקס שוב"],
                ["Excluded by 'noindex' tag", "באתר יש הוראה שאומרת לגוגל לא להכניס", "מסירים את ההוראה, ומבקשים אינדוקס"],
                ["Blocked by robots.txt", "קובץ robots.txt חוסם את הרובוט", "מבקשים מקלוד קוד לתקן את הקובץ"],
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("איך מאנדקסים אתר בגוגל?", "פותחים Google Search Console, מוסיפים את האתר ומאמתים בעלות, שולחים מפת אתר (sitemap.xml) ומבקשים אינדוקס לדף הבית ולעמודים החשובים."),
                ("כמה זמן לוקח לאנדקס אתר?", "מכמה ימים ועד כמה שבועות. אתר חדש לוקח יותר זמן."),
                ("האם Google Search Console בחינם?", "כן. הכלי חינמי, וכל מה שבמדריך הזה לא עולה כסף."),
                ("צריך לשלם כדי שגוגל יכניס את האתר?", "לא. אינדוקס הוא חינם, ואף אחד לא יכול למכור לכם אינדוקס מהיר."),
                ("איך יודעים אם האתר באינדקס?", "מחפשים בגוגל site:הכתובת-שלכם, או בודקים בדוח Pages ב-Search Console."),
                ("העמוד נכנס לאינדקס, אבל לא מופיע גבוה בחיפוש. למה?", "אינדוקס רק מכניס את העמוד לקטלוג. המיקום בחיפוש תלוי בתוכן, בקישורים ובתחרות."),
                ("צריך לדעת לתכנת כדי להשתמש ב-Search Console?", "לא. את השינויים באתר, כמו תגית או מפת אתר, אפשר לבקש מקלוד קוד או מ-Lovable בעברית."),
            ])}
            <p class="more-link">עוד שלבים אחרי שהאתר באוויר: <a href="lovable-guide-16.html">חיבור Google Analytics</a> ו<a href="lovable-guide-19.html">חיבור דומיין</a>. לבנות אתר מאפס: <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p
            <p class="more-link">רוצים לשאול את הנתונים בעברית? <a href="article-search-console-mcp.html">Search Console MCP: חיבור לעוזר AI</a>.</p>"""
,
    seo_title="איך מאנדקסים אתר בגוגל? מדריך Search Console",
    lead="איך גורמים לגוגל להכניס את האתר לחיפוש: מאמתים בעלות, שולחים מפת אתר ומבקשים אינדוקס. צעד אחרי צעד, בלי ידע טכני.",
    visual=ILL_GSC,
    date="14 בדצמבר 2026",
)

build_article(
    "article-claude-vs-chatgpt.html",
    "קלוד או ChatGPT: מה ההבדל ומה לבחור",
    "קלוד או ChatGPT? מה ההבדל בין שני הצ'אטים, מה מקבלים בחינם בקלוד, כמה עולה מנוי, ואיך בוחרים נכון בלי להסתמך על דירוגים.",
    5,
    f"""
            <h2>קלוד או ChatGPT: מה עדיף</h2>
            <p>אין אחד שעדיף לכולם. שניהם צ'אטים של בינה מלאכותית שאפשר לכתוב להם בעברית, והם מתחדשים כל הזמן, ולכן מי שהוביל אתמול לא בהכרח מוביל היום.</p>
            <p>הדרך הכי אמינה לבחור: לנסות את אותה בקשה בשניהם, בחינם, ולראות איזו תשובה מתאימה לכם. הכתבה הזו מסבירה איך עושים את זה, ומה קלוד נותן.</p>
            <div class="note-box"><b>חשוב לדעת:</b> את הפרטים על קלוד בדקנו באתר של Anthropic. על ChatGPT לא נכתוב מספרים ותכונות, כי הם משתנים. את הפרטים שלו בודקים באתר של OpenAI.</div>

            <h2>מה ההבדל בין קלוד ל-ChatGPT</h2>
            {table(["", "קלוד", "ChatGPT"], [
                ["מי מפתח", "Anthropic", "OpenAI"],
                ["איפה משתמשים", "דפדפן, אפליקציה למחשב (Mac ו-Windows), טלפון (iPhone ו-Android)", "בודקים באתר של OpenAI"],
                ["תוכנה לבנייה", "קלוד קוד, שבונה אתרים ואפליקציות בשיחה", "בודקים באתר של OpenAI"],
                ["תוכנית חינמית", "יש, עם מגבלת שימוש", "בודקים באתר של OpenAI"],
            ])}
            <p>בפועל, ההבדל שמרגישים הוא בסגנון התשובות ובמה שכל כלי נותן סביב הצ'אט. את זה רואים רק בניסיון, ולכן הסעיף הבא.</p>

            <h2>איך בוחרים: ניסוי של עשר דקות</h2>
            {steps([
                ("בוחרים שלוש בקשות אמיתיות", ["מהחיים שלכם. למשל לסכם מסמך, לנסח מייל ללקוח, ולהסביר משהו שלא הבנתם."]),
                ("שולחים את אותן בקשות לשניהם", ["פותחים את קלוד ב-<a href='https://claude.ai' target='_blank' rel='noopener'>claude.ai</a> ואת ChatGPT בלשונית אחרת, ומדביקים את אותו טקסט בדיוק."]),
                ("משווים", ["איזו תשובה הייתם שולחים כמו שהיא? איזו ברורה יותר בעברית? באיזה כלי נוח לכם יותר לעבוד?"]),
            ])}
            <p>איך כותבים בקשה טובה: <a href="article-what-is-prompt.html">מה זה פרומפט</a>.</p>

            <h2>קלוד בחינם: מה מקבלים</h2>
            <p>לפי עמוד המחירים של Anthropic, התוכנית החינמית כוללת:</p>
            {rows_html([
                ("צ'אט", "בדפדפן, בטלפון ובאפליקציה למחשב"),
                ("חיפוש ועוד", "חיפוש באינטרנט, יצירת קבצים והרצת קוד"),
                ("זיכרון וחיבורים", "זיכרון בין שיחות, וחיבור לאפליקציות וכלים"),
                ("Artifacts", "דפים קטנים שקלוד בונה לכם בשיחה"),
                ("מגבלה", "שימוש מוגבל בכל 5 שעות ובכל שבוע. במסלול החינמי המגבלה מתאפסת כל חמש שעות"),
            ])}
            <p>קלוד קוד לא כלול בתוכנית החינמית. פירוט: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>כמה עולה מנוי בקלוד</h2>
            {table(["תוכנית", "מחיר לחודש", "הערה"], [
                ["Free", "0$", "בלי קלוד קוד"],
                ["Pro", "20$ (17$ בתשלום שנתי)", "כולל קלוד קוד"],
                ["Max", "100$", "שימוש גדול יותר"],
                ["Ultra", "200$", "לשימוש כבד"],
            ])}
            <p>המחירים מ-14 בדצמבר 2026, לא כוללים מס, ו-Anthropic יכולה לשנות אותם.</p>

            <h2>קלוד או ג'מיני, קלוד או גרוק</h2>
            <p>אותו כלל. לא נכתוב ציונים, כי הם מתיישנים תוך חודשים. מנסים את אותן שלוש בקשות, ובוחרים את מי שהתאים לכם.</p>

            <h2>איך מתחילים עם קלוד</h2>
            <p>נכנסים ל-claude.ai ופותחים חשבון בחינם. הצעדים המלאים בעברית: <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה עדיף, קלוד או ChatGPT?", "תלוי במה שאתם צריכים. הכי נכון לנסות את אותה בקשה בשניהם בחינם ולהשוות."),
                ("מה ההבדל בין קלוד ל-ChatGPT?", "קלוד של חברת Anthropic ו-ChatGPT של OpenAI. שניהם צ'אטים, וההבדל מורגש בסגנון התשובות ובכלים שמסביב."),
                ("קלוד או GPT לעברית?", "שניהם עונים בעברית. בודקים בעצמכם עם טקסט אמיתי משלכם."),
                ("האם קלוד חינמי?", "יש תוכנית חינמית עם מגבלת שימוש, שמתאפסת כל חמש שעות. קלוד קוד לא כלול בה."),
                ("כמה עולה קלוד Pro?", "20 דולר בחודש, או 17 דולר בתשלום שנתי."),
                ("אפשר להשתמש בשניהם?", "כן. אין בעיה להחזיק חשבון חינמי בשניהם ולבחור לפי המשימה."),
            ])}
            <p class="more-link">ורוצים שקלוד יצייר עיצוב או מצגת? <a href="article-what-is-claude-design.html">מה זה Claude Design</a>.</p>
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-18.html">איך כותבים בקשה טובה</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude pricing</a>, <a href="https://support.claude.com/en/articles/8114491-get-started-with-claude" target="_blank" rel="noopener">Get started with Claude</a>. נבדק ב-14 בדצמבר 2026.</p>"""
,
    seo_title="קלוד או ChatGPT: מה ההבדל ומה לבחור",
    lead="קלוד או ChatGPT? אין אחד שמתאים לכולם. מה ההבדל, מה מקבלים בקלוד בחינם, וניסוי של עשר דקות שמכריע בשבילכם.",
    visual=ILL_VS,
    date="14 בדצמבר 2026",
)

_PS_LTR = r"""$alias = "$env:LOCALAPPDATA\Microsoft\WindowsApps\claude-desktop.exe"
if (-not (Test-Path $alias)) { throw "claude-desktop.exe not found - is the Claude desktop app (Microsoft Store/MSIX) installed?" }
$pkg  = Get-AppxPackage *Claude* | Select-Object -First 1
$icon = if ($pkg) { "$($pkg.InstallLocation)\app\claude.exe,0" } else { $alias }
$ws = New-Object -ComObject WScript.Shell
$targets = @(
  [Environment]::GetFolderPath('Desktop') + "\Claude.lnk",
  [Environment]::GetFolderPath('Programs') + "\Claude (LTR).lnk"
)
foreach ($p in $targets) {
  $s = $ws.CreateShortcut($p)
  $s.TargetPath   = $alias
  $s.Arguments    = '--lang=en-US --force-ui-direction=ltr'
  $s.IconLocation = $icon
  $s.Save()
  "$p -> $($s.TargetPath) $($s.Arguments)"
}"""

_PS_CHECK = r"""Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'claude' -and $_.CommandLine -match 'type=renderer' } |
  Select-Object -First 1 | ForEach-Object { ($_.CommandLine -split ' ') -match '^--lang' }"""

build_article(
    "article-claude-app-sidebar-right.html",
    "הסיידבר של Claude עבר לצד ימין? פרומפט אחד מתקן (Windows)",
    "באפליקציית Claude ל-Windows החלון התהפך והסיידבר עבר לימין. פרומפט אחד לקלוד קוד מתקן את זה, בלי לשנות את שפת Windows.",
    2,
    f"""
            <h2>הפרומפט</h2>
            <p>פותחים שיחה חדשה בקלוד קוד על המחשב שלכם (<bdi dir=ltr>Local</bdi>, לא בענן), מדביקים ושולחים:</p>
            <div class="code-box he"><div class="code-bar"><span>הפרומפט לקלוד קוד</span><div><button type="button" class="btn-2 sm" data-copy-from="ltr-prompt">העתקה</button></div></div><pre id="ltr-prompt" class="mix">באפליקציית Claude במחשב שלי (Windows) הסיידבר עבר לצד ימין, כי עברית ראשונה בשפות של Windows.
תריץ ב-PowerShell את הקוד הזה. הוא יוצר קיצור דרך בשם Claude על שולחן העבודה ובתפריט התחל, שפותח את Claude באנגלית ומשמאל לימין.
אל תשנה שום קובץ של האפליקציה ושום הגדרה של Windows.

{_html.escape(_PS_LTR)}</pre></div>

            <h2>אחרי שהוא סיים</h2>
            {steps([
                ("סוגרים את Claude עד הסוף", ["ליד השעון, למטה, קליק ימני על האייקון של Claude ואז <bdi dir=ltr>Quit</bdi>. האיקס של החלון לא מספיק."]),
                ("פותחים מהקיצור החדש", ["רק ממנו. הסיידבר חוזר שמאלה."]),
            ])}
            <div class="note-box"><b>שימו לב:</b> אייקון שהצמדתם לשורת המשימות לפני התיקון פותח את החלון ההפוך. מצמידים מחדש מהקיצור החדש.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("למה הסיידבר של Claude עבר לצד ימין?", "כי עברית ראשונה ברשימת השפות של Windows, ו-Claude מסדר את החלון מימין לשמאל לפיה, גם כשהטקסט באנגלית."),
                ("צריך לשנות את שפת Windows לאנגלית?", "לא, וזה גם לא עוזר. שפת המחשב והמקלדת העברית נשארות כמו שהן."),
                ("עדכון של Claude ימחק את התיקון?", "לא אמור. קיצור הדרך לא משנה את האפליקציה, רק פותח אותה אחרת."),
            ])}"""
,
    seo_title="הסיידבר של Claude בצד ימין ב-Windows: איך מתקנים",
    lead="עברית ב-Windows הופכת את החלון של Claude. מדביקים פרומפט אחד לקלוד קוד, והסיידבר חוזר שמאלה.",
    visual=ILL_RTL,
    date="11 בדצמבר 2026",
)

build_article(
    "article-whisper.html",
    "Whisper: איך מתמללים שיחה או הקלטה לטקסט, בחינם ובעברית",
    "מה זה Whisper, איך מתקינים אותו צעד אחרי צעד ואיך מתמללים את ההקלטה הראשונה. בחינם, בעברית, וההקלטה לא יוצאת מהמחשב.",
    6,
    f"""
            <h2>מה זה Whisper</h2>
            <p>Whisper (וויספר, "לחישה" באנגלית) הוא כלי שמקשיב להקלטה וכותב את מה שנאמר בה, כמו קלדנית שיושבת עם אוזניות.</p>
            <p>הוא של OpenAI, החברה של ChatGPT, והוא חינמי לגמרי, גם לעסק.</p>
            <p>הוא מבין 98 שפות, ועברית ביניהן.</p>

            <h2>מה אפשר לתמלל איתו</h2>
            {rows_html([
                ("שיחת טלפון שהוקלטה", "שיחה עם לקוח, ספק או רופא, כדי לא לפספס פרט"),
                ("פגישה בזום", "מורידים את ההקלטה ומקבלים פרוטוקול"),
                ("הודעה קולית ארוכה", "הקלטה מוואטסאפ שאין כוח לשמוע שוב"),
                ("הרצאה או שיעור", "מקבלים את כל מה שנאמר בכתב"),
                ("סרטון", "כתוביות לסרטון ליוטיוב או לאינסטגרם, עם זמנים"),
            ])}
            <p>הקובץ יכול להיות כמעט כל דבר: mp3, m4a, wav, mp4 ועוד.</p>

            <h2>איפה משתמשים בו</h2>
            <p>Whisper לבד הוא כמו מנוע בלי מכונית. כדי לנהוג בו צריך תוכנה שעוטפת אותו.</p>
            <p>התוכנה הכי פשוטה לזה נקראת Buzz (באז). היא חינמית, עובדת ב-Windows וב-Mac, והתמלול נעשה בתוך המחשב, בלי לשלוח את ההקלטה לאף אחד.</p>
            <p>היא באנגלית, אבל צריך להכיר בה רק ארבעה כפתורים, והם מוסברים כאן.</p>

            <h2>התקנה ב-Windows</h2>
            {steps([
                ("נכנסים לדף ההורדות", ['נכנסים ל<a href="https://sourceforge.net/projects/buzz-captions/files/" target="_blank" rel="noopener">דף ההורדות של Buzz</a> ולוחצים על הכפתור הירוק, הורדת הגרסה האחרונה (Download Latest Version).']),
                ("פותחים את הקובץ שירד", ["לוחצים פעמיים על הקובץ בתיקיית ההורדות."]),
                ("עוברים את האזהרה", ['Windows יציג חלון כחול שמזהיר מפני התוכנה, כי היא לא חתומה. זה רגיל.', 'לוחצים "מידע נוסף" (More info) ואז "הפעל בכל זאת" (Run anyway).']),
                ("מסיימים את ההתקנה", ['לוחצים "הבא" (Next) עד הסוף, ופותחים את Buzz מתפריט ההתחלה.']),
            ])}

            <h2>התקנה ב-Mac</h2>
            <p>Buzz עובד רק ב-Mac עם מעבד של אפל (M1 ומעלה). בודקים: תפריט התפוח, ואז "אודות ה-Mac הזה". אם כתוב שם Intel, היא לא תעבוד.</p>
            {steps([
                ("מורידים את הקובץ", ['נכנסים ל<a href="https://sourceforge.net/projects/buzz-captions/files/" target="_blank" rel="noopener">דף ההורדות של Buzz</a> ולוחצים על הכפתור הירוק. יורד קובץ שנגמר ב-dmg.']),
                ("גוררים לתיקיית היישומים", ["לוחצים פעמיים על הקובץ, ובחלון שנפתח גוררים את Buzz לתיקיית היישומים (Applications)."]),
                ("פותחים בפעם הראשונה", ['אם ה-Mac אומר שאי אפשר לפתוח את התוכנה: הגדרות המערכת, ואז "פרטיות ואבטחה", ולמטה לוחצים "פתיחה בכל זאת" (Open Anyway).']),
            ])}
            <div class="note-box">ב-App Store יש אפליקציה בשם Buzz Captions שעולה כסף. זו גרסה אחרת, ולא צריך אותה.</div>

            <h2>התמלול הראשון</h2>
            {steps([
                ("מוסיפים הקלטה", ['לוחצים על הפלוס (+) למעלה בצד שמאל, או בתפריט File על "ייבוא קובץ" (Import Media File), ובוחרים את ההקלטה.']),
                ("בוחרים מה לעשות", ['במשימה (Task) משאירים "לתמלל" (Transcribe). האפשרות השנייה מתרגמת לאנגלית.']),
                ("בוחרים עברית", ["בשפה (Language) בוחרים Hebrew. אם משאירים זיהוי אוטומטי, הוא לפעמים מנחש שפה לא נכונה."]),
                ("בוחרים מודל", ["המודל הוא המוח שמקשיב. בוחרים Turbo: מהיר ומדויק בעברית.", "אם התוצאה לא מספיק טובה, מתמללים שוב עם Large. הוא איטי יותר אבל טועה פחות."]),
                ("בוחרים איך לשמור", ["בשמירה (Export As) בוחרים TXT לטקסט רגיל, או SRT לכתוביות לסרטון."]),
                ("לוחצים Run", ["בפעם הראשונה הוא מוריד את המודל, וזה לוקח כמה דקות. מהפעם השנייה הוא מתחיל מיד."]),
                ("פותחים את הטקסט", ['כשכתוב "הושלם" (Completed), לוחצים פעמיים על השורה ורואים את כל מה שנאמר, עם זמנים. משם אפשר לתקן מילים ולשמור.']),
            ])}

            <h2>מי אמר מה</h2>
            <p>בשיחה של שניים או יותר, Buzz יכול לסמן ליד כל משפט מי אמר אותו.</p>
            {steps([
                ("פותחים את התמלול", ["לוחצים פעמיים על התמלול שהסתיים."]),
                ("לוחצים לזהות דוברים", ['לוחצים על "זיהוי דוברים" (Identify speakers). אם יודעים כמה אנשים דיברו, בוחרים את המספר.']),
                ("נותנים שמות", ['כל דובר מקבל שם כמו "דובר 1". אפשר לשמוע קטע קצר ממנו ולשנות לשם אמיתי, כמו "רופא".']),
            ])}

            <h2>איך מקבלים תמלול טוב יותר</h2>
            {rows_html([
                ("בוחרים עברית מראש", "אחרת הוא מנחש את השפה ולפעמים טועה"),
                ("הקלטה נקייה", "טלפון קרוב לפה, בלי מוזיקה ובלי רעש ברקע"),
                ("בודקים שמות ומספרים", "שמות של אנשים, מחירים ותאריכים הם המקום שהוא טועה בו הכי הרבה"),
                ("בודקים קטעי שקט", "בשקט ארוך או במוזיקה הוא לפעמים ממציא משפט שלא נאמר, כמו 'תודה שצפיתם'"),
            ])}

            <h2>רוצים שקלוד קוד יעשה את זה בשבילכם?</h2>
            <p>מי שכבר עובד עם קלוד קוד יכול לדלג על Buzz. מעתיקים לו את הבקשה הזאת, והוא מתקין, מתמלל ושומר לבד.</p>
            <div class="code-box he"><div class="code-bar"><span>הבקשה לקלוד קוד</span><div><button type="button" class="btn-2 sm" data-copy-from="wh-prompt">העתקה</button></div></div><pre id="wh-prompt">בתיקייה הזאת יש הקלטה של שיחה בעברית.
תתקין את Whisper עם המודל העברי של ivrit.ai (ivrit-ai/whisper-large-v3-turbo-ct2).
אחר כך תתמלל את ההקלטה ותשמור את הטקסט בקובץ באותו שם, עם זמנים בתחילת כל משפט.
אם מדברים בה כמה אנשים, תסמן מי אומר מה (דובר 1, דובר 2).
בסוף תכתוב לי סיכום של השיחה בחמש נקודות.</pre></div>
            <p>המודל שמופיע בבקשה הוא Whisper שישראלים לימדו עוד עברית מדוברת, ולכן הוא מדויק יותר בעברית.</p>
            <p>עוד לא עובדים עם קלוד קוד? <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("Whisper באמת חינם?", "כן, וגם Buzz. לא צריך מנוי, כרטיס אשראי או הרשמה."),
                ("ההקלטה שלי נשארת פרטית?", "כן. התמלול נעשה בתוך המחשב שלכם, וההקלטה לא נשלחת לשום מקום."),
                ("צריך אינטרנט?", "רק בפעם הראשונה, כדי להוריד את התוכנה ואת המודל. אחר כך זה עובד גם בלי."),
                ("כמה זמן לוקח לתמלל שעה של שיחה?", "תלוי במחשב. במחשב חדש זה כמה דקות, ובמחשב ישן זה יכול לקחת יותר זמן מההקלטה עצמה."),
                ("אפשר לקבל כתוביות לסרטון?", "כן. בשמירה בוחרים SRT, ומעלים את הקובץ ליוטיוב או לתוכנת העריכה."),
                ("יש לי Mac ישן עם Intel. מה עושים?", "Buzz לא עובד עליו. אפשר להשתמש בדרך של קלוד קוד."),
                ("מותר להקליט שיחת טלפון?", "בישראל מותר להקליט שיחה שאתם משתתפים בה. אסור להקליט שיחה של אחרים בלי הסכמה."),
            ])}
            <p class="more-link">רוצים לבנות דברים כאלה לבד? <a href="article-claude-code-examples.html">קלוד קוד דוגמאות: 10 דברים שאפשר לבנות</a>.</p>
            <p class="art-src">מקורות: <a href="https://github.com/openai/whisper" target="_blank" rel="noopener">Whisper ב-GitHub</a>, <a href="https://chidiwilliams.github.io/buzz/docs" target="_blank" rel="noopener">המדריך של Buzz</a>, <a href="https://huggingface.co/ivrit-ai" target="_blank" rel="noopener">ivrit.ai</a>. נבדק ב-2 בדצמבר 2026.</p>""",
    seo_title="Whisper: תמלול שיחה או הקלטה לטקסט בחינם ובעברית",
    lead="מה זה Whisper, איך מתקינים אותו צעד אחרי צעד ואיך מתמללים את ההקלטה הראשונה. בחינם, בעברית, וההקלטה לא יוצאת מהמחשב.",
    visual=ILL_WHISPER,
    date="2 בדצמבר 2026",
)

_GS = (SITE / "files/github-drive-backup.gs").read_text()

build_article(
    "article-github-backup.html",
    "גיבוי אוטומטי של כל הפרויקטים מ-GitHub ל-Google Drive",
    "איך מגדירים פעם אחת גיבוי יומי של כל הפרויקטים ב-GitHub לתיקייה בגוגל דרייב, בחינם ובלי לדעת לתכנת.",
    6,
    f'''
            <h2>למה צריך גיבוי</h2>
            <p>GitHub הוא כמו מחסן שבו שמור הקוד של כל האתרים והכלים שבניתם.</p>
            <p>אם החשבון ננעל, נמחק או שמשהו נשבר, בלי גיבוי כל העבודה נעלמת.</p>
            <p>גיבוי הוא עותק נוסף במקום אחר, כמו מפתח רזרבי לבית שמחכה אצל השכנים.</p>

            <h2>מה הגיבוי עושה</h2>
            {rows_html([
                ("מה נשמר", "עותק של כל הקבצים בפרויקט, כקובץ zip (קופסה אחת שכל הקבצים בתוכה). פרויקט מעל 50MB נשמר כתיקייה עם כמה קבצי zip"),
                ("מתי", "כל לילה ב-3:00, לבד, גם כשהמחשב כבוי"),
                ("איפה", "בתיקייה GitHub Backups בדרייב, עם תיקייה לכל חשבון GitHub"),
                ("כמה עותקים", "תמיד אחד לכל פרויקט: הגרסה הכי עדכנית"),
                ("פרויקט שלא השתנה", "לא נוגעים בו, והגיבוי של אתמול נשאר"),
                ("הגיבוי הקודם", "עובר לפח של הדרייב ונמחק לגמרי אחרי 30 יום"),
                (None, "מה לא נשמר"),
                ("ההיסטוריה", "רואים רק את המצב האחרון, לא כל שינוי שנעשה בדרך"),
                ("ענפים (Branches)", "גרסאות צדדיות של הפרויקט. נשמרות הגרסה הראשית והצדדית הכי חדשה, אם עבדו עליה אחרי הראשית"),
                ("קבצי סיסמאות", "הם אף פעם לא נמצאים ב-GitHub, אז שומרים אותם בנפרד"),
                ("קובץ ענק", "קובץ בודד מעל 50MB. השם שלו נרשם בקובץ לא-נשמרו.txt"),
            ])}

            <h2>מה צריך</h2>
            {rows_html([
                ("חשבון GitHub", "אחד או יותר, עם הפרויקטים שלכם"),
                ("חשבון Google", "זה שבדרייב שלו יישמרו הגיבויים"),
                ("10 דקות", "פעם אחת, וזהו"),
            ])}

            <h2>איך מגדירים, צעד אחרי צעד</h2>
            {steps([
                ("יוצרים מפתח ב-GitHub", [
                    "המפתח (Token) הוא כמו מפתח לבית שנותנים לשליח: הוא מאפשר לגיבוי להיכנס ולהעתיק את הפרויקטים.",
                    'נכנסים ל-<a href="https://github.com/settings/tokens/new" target="_blank" rel="noopener">github.com/settings/tokens/new</a>, כותבים בשם "גיבוי לדרייב", ובתוקף (Expiration) בוחרים No expiration.',
                    "מסמנים V ליד repo, יורדים למטה ולוחצים Generate token.",
                    'מעתיקים את המפתח שמופיע (מתחיל ב-<code class="inl">ghp_</code>) ושומרים אותו רגע בצד. הוא מוצג רק פעם אחת.',
                    "יש לכם כמה חשבונות GitHub? עושים את זה בכל אחד מהם.",
                ], "backup-1.png"),
                ("פותחים את Google Apps Script", [
                    "Apps Script הוא כמו עוזר קטן שגר בתוך חשבון הגוגל שלכם ויודע לעשות פעולות לבד, בשעה קבועה.",
                    'נכנסים ל-<a href="https://script.google.com" target="_blank" rel="noopener">script.google.com</a> עם אותו חשבון גוגל של הדרייב, ולוחצים "פרויקט חדש" (New project).',
                ], "backup-2.png"),
                ("מדביקים את הקוד", [
                    "מוחקים את כל מה שכתוב בחלון, ומדביקים במקומו את הקוד שבהמשך העמוד (כפתור העתקה).",
                    'במקום <code class="inl">PASTE_TOKEN_ACCOUNT_1</code> מדביקים את המפתח, ומשאירים את המירכאות סביבו.',
                    'יש חשבון נוסף? בשורה שמתחתיה מוחקים את <code class="inl">//</code> בתחילתה, ומדביקים שם את המפתח השני.',
                ], "backup-3.png"),
                ("שומרים ומפעילים פעם אחת", [
                    'לוחצים על סמל השמירה. בתפריט שליד הכפתור "הפעלה" (Run) בוחרים <code class="inl">setup</code>, ולוחצים "הפעלה".',
                    'גוגל תבקש אישור. לוחצים "בדיקת הרשאות", בוחרים את החשבון, לוחצים "מתקדם" (Advanced), ואז "מעבר אל..." ו"אישור" (Allow).',
                    "האזהרה מופיעה כי את הקוד הוספתם אתם ולא גוגל. זה תקין: הוא רץ רק בחשבון שלכם.",
                ], "backup-4.png"),
                ("בודקים שזה עובד", [
                    "פותחים את הדרייב ומחפשים את התיקייה GitHub Backups. בתוכה תיקייה לכל חשבון וקובץ zip לכל פרויקט, או תיקייה לפרויקט גדול.",
                    "הרבה פרויקטים? הגיבוי הראשון ממשיך לבד ברקע עד שהוא מסתיים.",
                ], "backup-5.png"),
            ])}
            <div class="note-box">טעות נפוצה: בתפריט נשאר <code class="inl">myFunction</code> במקום <code class="inl">setup</code>. ההפעלה "מצליחה", אבל לא קורה כלום.</div>

            <h2>הקוד</h2>
            <div class="code-box"><div class="code-bar"><span>הקוד של הגיבוי</span><div><a class="btn-2 sm" href="files/github-drive-backup.gs" download>הורדה</a><button type="button" class="btn-2 sm" data-copy-from="gs-code">העתקה</button></div></div><pre id="gs-code">{_html.escape(_GS)}</pre></div>
            <div class="note-box">הגדרתם את הגיבוי לפני 25 בדצמבר 2026? הקוד הקודם שמר פרויקטים מעל 50MB חתוכים. מעתיקים את המפתח מהקוד הישן, מדביקים את הקוד החדש, מכניסים בו את המפתח ומפעילים שוב את <code class="inl">setup</code>.</div>

            <h2>איך יודעים שהגיבוי עדכני</h2>
            <p>בפרויקט שנשמר כקובץ zip אחד, בשם התיקייה שבתוך הקובץ יש קוד קצר, למשל <code class="inl">7499555</code>: זה מספר הגרסה של הפרויקט.</p>
            <p>בדף הפרויקט ב-GitHub, ליד המילה commits, מופיע אותו קוד. אם הם זהים, הגיבוי מעודכן.</p>

            <h2>שמירה על המפתח</h2>
            {rows_html([
                ("לא משתפים", "מי שיש לו את המפתח יכול לראות את כל הפרויקטים שלכם"),
                ("הקוד פרטי", "הוא נמצא רק בחשבון הגוגל שלכם, ואף אחד אחר לא רואה אותו"),
                ("המפתח דלף?", "מוחקים אותו בדף המפתחות ב-GitHub, יוצרים חדש ומחליפים בקוד"),
            ])}

            <h2>שאלות נפוצות</h2>
            <div class="faq">{"".join(f'<details class="card"><summary>{q}</summary><p>{a}</p></details>' for q, a in [
                ("זה עולה כסף?", "לא. גם GitHub וגם Apps Script חינמיים לשימוש הזה."),
                ("המחשב צריך להיות דלוק?", "לא. הגיבוי רץ אצל גוגל, לא אצלכם."),
                ("איך משנים את שעת הגיבוי?", "בשורה RUN_HOUR משנים את 3 לשעה אחרת, שומרים ומפעילים שוב את setup."),
                ("איך עוצרים את הגיבוי?", "ב-Apps Script לוחצים על סמל השעון בצד (טריגרים) ומוחקים את מה שמופיע שם."),
                ("הוספתי פרויקט חדש ב-GitHub. צריך לעשות משהו?", "לא. הוא ייכנס לבד לגיבוי של הלילה."),
            ])}</div>''',
    lead="מגדירים פעם אחת, ומאז כל לילה כל הפרויקטים שלכם נשמרים לבד בתיקייה בגוגל דרייב.",
    visual=ILL_BACKUP,
    date="26 בנובמבר 2026",
)


ILL_SITE = """<div class="ill ill-sw" aria-hidden="true">
    <div class="sw-ask"><small>אתם כותבים</small><span>"אתר לדוכן הפלאפל שלי, עם תפריט ומספר טלפון"</span></div>
    <div class="sw-page"><b>פלאפל שמעון</b><i></i><i></i><em>התקשרו אלינו</em></div>
    <div class="vb-fix sw-do"><span>אתר ראשון, בלי לכתוב קוד</span><b>באוויר ✓</b></div>
</div>"""

build_article(
    "article-build-website-with-ai.html",
    "בניית אתר עם AI: איך עושים את זה בחינם ובעברית",
    "בניית אתר עם AI בלי לדעת לתכנת: מה אפשר לעשות בחינם עם קלוד, מתי צריך קלוד קוד, איך מפרסמים ומה כל דרך דורשת מכם.",
    5,
    f"""
            <h2>בניית אתר עם AI: מה זה אומר</h2>
            <p>בניית אתר עם AI היא לתאר במילים מה אתם רוצים, ולתת לבינה מלאכותית לכתוב את הקוד. את התוצאה רואים בדפדפן, ומבקשים תיקונים בעברית, כמו שמדברים עם מעצב.</p>
            <p>עם קלוד אפשר להתחיל בחינם בדף אחד. אתר שלם עם כמה עמודים כבר דורש קלוד קוד, שנמצא רק במנוי בתשלום.</p>

            <h2>בניית אתר ai בחינם: מה אפשר בלי לשלם</h2>
            <p>במסלול החינמי של קלוד אפשר לבקש דף אחד, והוא נבנה לידכם בשיחה. את הדף משתפים בקישור (<a href="https://support.claude.com/en/articles/9547008-share-artifacts" target="_blank" rel="noopener">מקור</a>).</p>
            {rows_html([
                ("מה מקבלים", "דף אחד שנבנה בשיחה, ואפשר לשתף אותו בקישור"),
                ("מה אי אפשר", "לבנות אתר עם כמה עמודים. הדף הוא עמוד סטטי אחד"),
                ("כתובת משלכם", "לא. הקישור הוא של קלוד, ולא שם כמו shimon.co.il"),
                ("כמה זה עולה", "0 ₪. יש מגבלת שימוש שמתאפסת כל כמה שעות"),
            ])}
            <p class="more-link">מה קלוד נותן בחינם, ומתי זה נגמר: <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a>.</p>

            <h2>בניית אתר ai בעברית</h2>
            <p>כותבים לקלוד בעברית, והוא עונה בעברית. האתר עצמו יוצא בעברית אם ביקשתם, כולל כיוון הכתיבה מימין לשמאל.</p>
            <p>כדאי לכתוב בבקשה במפורש: "האתר בעברית, מימין לשמאל, ובטלפון הוא צריך להיראות טוב". ככה לא מקבלים אתר הפוך.</p>

            <h2>איך מתחילים: שלוש דרכים</h2>
            {table(["הדרך", "מתאימה ל", "מה צריך"], [
                ["קלוד בצ'אט", "דף אחד: דף נחיתה, עמוד אישי, הזמנה", "חשבון חינמי"],
                ["קלוד קוד", "אתר שלם עם כמה עמודים", "מנוי בתשלום (מ-20$ לחודש)"],
                ["קלוד קוד בדפדפן", "אותו דבר, בלי להתקין כלום", "מנוי Pro ומעלה, וחשבון GitHub"],
            ])}
            <p>מחירי המנויים וההבדל ביניהם: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a> (<a href="https://claude.com/pricing" target="_blank" rel="noopener">מקור</a>).</p>

            <h2>בניית אתר באמצעות ai: ההוראה הראשונה</h2>
            <p>ככל שהבקשה ספציפית יותר, פחות צריך לתקן אחר כך. מי שלא יודע מה לכתוב מתחיל מהתבנית הזו:</p>
            {rows_html([
                ("על מה האתר", "מי אתם, מה אתם מוכרים ולמי"),
                ("מה בתוכו", "תפריט, שעות פתיחה, מספר טלפון, כפתור יצירת קשר"),
                ("איך הוא נראה", "צבעים, והאם נקי או צבעוני"),
                ("שפה", "עברית, מימין לשמאל, ומתאים לטלפון"),
            ])}
            <p>עוד על כתיבת בקשות טובות: <a href="article-what-is-prompt.html">מה זה פרומפט ואיך כותבים אחד טוב</a>.</p>

            <h2>איך מפרסמים את האתר</h2>
            <p>אתר שנבנה עדיין יושב אצלכם. כדי שאחרים יראו אותו, מפרסמים. דף אחד משתפים בלחיצה מקלוד, ואתר שלם מעלים לשירות אחסון.</p>
            <p>כל הדרכים, כולל החינמיות: <a href="article-website-online.html">איך מעלים אתר לאוויר עם קלוד קוד</a>. ובשביל שגוגל יראה אתכם: <a href="article-google-search-console.html">איך מאנדקסים אתר בגוגל</a>.</p>

            <h2>מה כדאי לדעת לפני שמתחילים</h2>
            {duo([
                ("מתאים", "דף אחד או אתר קטן", "עסק קטן, תיק עבודות, דף אירוע. מתחילים בחינם ורואים אם זה מספיק."),
                ("פחות מתאים", "חנות עם תשלומים", "תשלומים, משתמשים וניהול הזמנות הם כבר מערכת, ולא רק אתר. עדיף להתחיל מאתר פשוט ולהרחיב."),
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("אפשר לבנות אתר עם AI בחינם?", "כן, דף אחד. בקלוד החינמי מבקשים דף ומשתפים אותו בקישור. אתר עם כמה עמודים דורש קלוד קוד, שהוא בתשלום."),
                ("צריך לדעת לתכנת?", "לא. מתארים במילים, ומבקשים תיקונים בעברית. את הקוד לא חייבים לקרוא."),
                ("האתר יוצא בעברית ומימין לשמאל?", "כן, אם מבקשים. כותבים בבקשה שהאתר בעברית, מימין לשמאל ומתאים לטלפון."),
                ("אפשר שיהיה לי שם אתר משלי?", "כן, אבל זה שלב נפרד. קונים כתובת ומחברים אותה לאתר אחרי שהוא באוויר."),
                ("כמה זמן לוקח לבנות אתר?", "דף ראשון נבנה בכמה דקות. ההתאמות, כמו טקסטים ותמונות, לוקחות יותר, כי אתם מחליטים מה לשים."),
            ])}
            <p class="more-link">רוצים קודם לראות איך האתר ייראה? <a href="article-what-is-claude-design.html">מה זה Claude Design</a>.</p>
            <p class="more-link">צריכים אפליקציה ולא אתר? <a href="article-build-app-with-ai.html">בניית אפליקציה עם AI</a>.</p>
            <p class="more-link">רוצים ללמוד לבנות אתרים עם AI צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב</a>.</p>""",
    seo_title="בניית אתר עם AI בחינם ובעברית: מדריך למתחילים",
    lead="בניית אתר עם AI אפשר להתחיל בחינם, בעברית ובלי לכתוב קוד. הנה מה אפשר לעשות בכל מסלול ואיך מפרסמים.",
    visual=ILL_SITE,
    date="15 בדצמבר 2026",
)


ILL_APP = """<div class="ill ill-ap" aria-hidden="true">
    <div class="sw-ask"><small>אתם כותבים</small><span>"אפליקציה לרשימת קניות שאני והבן זוג שלי מעדכנים ביחד"</span></div>
    <div class="ap-phone">
        <b>קניות לשבת</b>
        <div class="ap-row done"><i></i><span>חלה</span></div>
        <div class="ap-row"><i></i><span>גבינה לבנה</span></div>
        <div class="ap-row"><i></i><span>עגבניות</span></div>
        <em>+ הוספה</em>
    </div>
    <div class="vb-fix sw-do"><span>אפליקציה ראשונה, בלי לכתוב קוד</span><b>עובדת ✓</b></div>
</div>"""

build_article(
    "article-build-app-with-ai.html",
    "בניית אפליקציה עם AI: איך עושים את זה בלי לדעת לתכנת",
    "בניית אפליקציה עם AI בלי לדעת לתכנת: מה אפשר לבנות בחינם עם קלוד, מתי צריך קלוד קוד, איך כותבים את הבקשה הראשונה ומה כדאי לדעת לפני שמתחילים.",
    5,
    f"""
            <h2>בניית אפליקציה עם AI: מה זה אומר</h2>
            <p>בניית אפליקציה עם AI היא לתאר במילים מה האפליקציה צריכה לעשות, ולתת לבינה מלאכותית לכתוב את הקוד. מקבלים כלי שעובד בדפדפן, גם בטלפון, ומבקשים תיקונים בעברית.</p>
            <p>אפליקציה קטנה, כמו רשימת קניות או מחשבון, אפשר להתחיל בחינם עם קלוד. אפליקציה שלמה שנשמרת וצומחת דורשת קלוד קוד, שנמצא רק במנוי בתשלום.</p>
            <div class="note-box"><b>חשוב לדעת:</b> כאן מדובר באפליקציה שנפתחת בדפדפן. אפליקציה שמורידים מהחנות של אפל או של גוגל היא שלב נפרד, ואנחנו לא מכסים אותו במאמר הזה.</div>

            <h2>בניית אפליקציה ai בחינם: מה אפשר בלי לשלם</h2>
            <p>במסלול החינמי של קלוד אפשר לבקש כלי קטן, והוא נבנה לידכם בשיחה. קלוד יוצר אותו כ"ארטיפקט", חלון שנפתח ליד השיחה, ואפשר לערוך אותו ולשתף (<a href="https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them" target="_blank" rel="noopener">מקור</a>).</p>
            {rows_html([
                ("מה מקבלים", "כלי קטן שעובד בחלון ליד השיחה, כמו מחשבון, חידון, טבלת מעקב או משחק"),
                ("מה מבקשים בעברית", "מסבירים מה הוא עושה, ומבקשים תיקונים עד שמסתדר"),
                ("מה לא כדאי לצפות", "מערכת עם משתמשים, תשלומים ומאגר גדול של מידע. זה כבר דורש קלוד קוד"),
                ("כמה זה עולה", "0 ₪. יש מגבלת שימוש שמתאפסת כל כמה שעות"),
            ])}
            <p>בדקנו את המחירים והתכונות באתר של Anthropic ב-15 בדצמבר 2026: <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים</a>.</p>

            <h2>בניית אפליקציה באמצעות ai: שתי דרכים להתחיל</h2>
            {table(["הדרך", "מתאימה ל", "מה צריך"], [
                ["קלוד בצ'אט", "כלי קטן לשימוש אישי: מעקב, חישוב, חידון", "חשבון חינמי"],
                ["קלוד קוד", "אפליקציה שלמה שחוזרים אליה ומרחיבים", "מנוי בתשלום (מ-20$ לחודש)"],
            ])}
            <p>מי שלא בטוח, מתחיל בצ'אט. אם אחרי שבוע הכלי נהיה חשוב ורוצים להוסיף לו עוד דברים, עוברים לקלוד קוד. מחירי המנויים: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>
            <p class="more-link">מה קלוד נותן בחינם, ומתי זה נגמר: <a href="article-what-is-claude.html">מה זה קלוד ואיך מתחילים</a>.</p>

            <h2>איך ליצור אפליקציה עם ai: הבקשה הראשונה</h2>
            <p>ככל שהבקשה ספציפית יותר, פחות צריך לתקן אחר כך. מי שלא יודע מה לכתוב מתחיל מהשאלות האלה:</p>
            {steps([
                ("מי משתמש בה", ["אתם לבד, או עוד אנשים? למשל: אני וגם בן הזוג שלי."]),
                ("מה היא עושה", ["משפט אחד על הדבר המרכזי. למשל: רשימת קניות שאפשר לסמן בה מה כבר נלקח."]),
                ("איך היא נראית", ["צבעים, ושמתאים לטלפון. כותבים גם: עברית, מימין לשמאל."]),
                ("מה עוד", ["כפתור הוספה, מחיקה, סינון. מוסיפים אחד-אחד, לא הכול ביחד."]),
            ])}
            <p>עוד על כתיבת בקשות טובות: <a href="article-what-is-prompt.html">מה זה פרומפט ואיך כותבים אחד טוב</a>.</p>

            <h2>מה אפשר לבנות</h2>
            {rows_html([
                ("רשימות ומעקבים", "רשימת קניות, מעקב הוצאות, מעקב אחרי הרגלים"),
                ("חישובים", "מחשבון הצעת מחיר, חלוקת חשבון, חישוב משכורת לפי שעות"),
                ("לעבודה", "יומן תורים, רשימת לקוחות, טופס הזמנות"),
                ("לכיף", "חידון למסיבה, משחק זיכרון לילדים"),
                (None, "דוגמאות"),
                ("מה כתבנו", '"אפליקציה למעקב אחרי הוצאות, עם כפתור להוספת הוצאה וסכום כולל בראש הדף"'),
                ("התיקון הראשון", '"תוסיף קטגוריות ותציג כמה הוצאתי על כל אחת"'),
            ])}
            <p class="more-link">עוד רעיונות: <a href="article-claude-code-examples.html">קלוד קוד דוגמאות: 10 דברים שאפשר לבנות</a>. ואם צריך אתר ולא אפליקציה: <a href="article-build-website-with-ai.html">בניית אתר עם AI</a>.</p>

            <h2>מה כדאי לדעת לפני שמתחילים</h2>
            {duo([
                ("מתאים", "כלי קטן לשימוש אישי או לעסק קטן", "מעקב, חישוב, יומן. מתחילים בחינם ורואים אם זה מספיק."),
                ("פחות מתאים", "מערכת עם כניסה, תשלומים ומידע רגיש", "ברגע שיש סיסמאות של אנשים וכרטיסי אשראי, זו כבר מערכת, ולא כלי קטן. עדיף להתחיל קטן, ולבקש מקלוד לבדוק אבטחה לפני שמשתפים."),
            ])}
            <p class="more-link">אפליקציה שגם עובדת מול אנשים אחרים צריכה גם גיבוי: <a href="article-github-backup.html">איך מגבים פרויקטים ל-Google Drive</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("אפשר לבנות אפליקציה עם AI בחינם?", "כן, כלי קטן. בקלוד החינמי מבקשים כלי ומשתפים אותו. אפליקציה שלמה שנשמרת וצומחת דורשת קלוד קוד, שהוא בתשלום."),
                ("צריך לדעת לתכנת כדי ליצור אפליקציה עם AI?", "לא. מתארים במילים מה היא עושה, ומבקשים תיקונים בעברית. את הקוד לא חייבים לקרוא."),
                ("האפליקציה תעבוד בעברית ומימין לשמאל?", "כן, אם מבקשים. כותבים בבקשה שהכול בעברית, מימין לשמאל, ומתאים לטלפון."),
                ("האפליקציה תהיה בחנות של אפל או של גוגל?", "לא אוטומטית. מה שנבנה בצעדים שכאן נפתח בדפדפן, גם בטלפון. פרסום בחנות הוא שלב נפרד עם כללים משלו."),
                ("כמה זמן לוקח לבנות אפליקציה פשוטה?", "גרסה ראשונה נבנית בכמה דקות. ההתאמות לוקחות יותר, כי אתם מחליטים מה לשנות."),
                ("איפה לומדים לבנות עם AI צעד אחרי צעד?", 'ב<a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או ב<a href="guide-1.html">מדריך הכתוב</a>.'),
            ])}
            <p class="more-link">רוצים ללמוד לבנות עם AI צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב</a>.</p>
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them" target="_blank" rel="noopener">מרכז העזרה של Claude: ארטיפקטים</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>. נבדק ב-15 בדצמבר 2026.</p>""",
    seo_title="בניית אפליקציה עם AI: מדריך למתחילים, בחינם ובעברית",
    lead="בניית אפליקציה עם AI אפשר להתחיל בחינם, בעברית ובלי לכתוב קוד. הנה מה אפשר לבנות, איך כותבים את הבקשה הראשונה ומתי צריך קלוד קוד.",
    visual=ILL_APP,
    date="15 בדצמבר 2026",
)

ILL_HE = """<div class="ill ill-sw" aria-hidden="true">
    <div class="sw-ask"><small>אתם כותבים</small><span>תכתוב לי מייל קצר לבעל הדירה, שהדוד שבור</span></div>
    <div class="sw-page"><b>שלום מר כהן,</b><i></i><i></i><em>בעברית רגילה</em></div>
    <div class="vb-fix sw-do"><span>שאלה בעברית, תשובה בעברית</span><b>עובד ✓</b></div>
</div>"""

build_article(
    "article-claude-in-hebrew.html",
    "קלוד בעברית: מה זה, איך מתחילים והאם הוא עובד",
    "קלוד בעברית: מה זה, איך מתחילים ב-4 צעדים, והאם הוא עובד. כותבים בעברית ומקבלים תשובות בעברית, גם בחינם. מה לעשות כשהטקסט מופיע הפוך.",
    4,
    f"""
            <h2>מה זה קלוד בעברית</h2>
            <p>קלוד (Claude) הוא עוזר AI של חברת Anthropic. מדברים איתו כמו עם אדם: כותבים שאלה, והוא עונה. "קלוד בעברית" פירושו שאפשר לכתוב לו בעברית ולקבל תשובה בעברית. אנשים כותבים אותו גם "קלווד" או "קלואד", וזה אותו דבר.</p>
            <p class="more-link">הסבר מלא מאפס: <a href="article-what-is-claude.html">מה זה קלוד</a>.</p>

            <h2>איך מתחילים עם קלוד בעברית</h2>
            <p>ארבעה צעדים, בלי להתקין כלום אם לא רוצים.</p>
            {steps([
                ("נכנסים לאתר", ['פותחים את <a href="https://claude.ai" target="_blank" rel="noopener">claude.ai</a> בדפדפן.']),
                ("נרשמים", ["עם מייל או חשבון גוגל. המסלול החינמי לא מבקש כרטיס אשראי."]),
                ("כותבים בעברית", ['שואלים משהו אמיתי, למשל: "תעזור לי לכתוב הודעה לבעל הדירה".']),
                ("מבקשים תיקון", ['לא אהבת? כותבים "קצר יותר" או "פחות רשמי", והוא מתקן.']),
            ])}
            <p class="more-link">רוצים אפליקציה על המחשב או בטלפון: <a href="article-download-claude-desktop.html">הורדת קלוד למחשב</a>. וקלוד בתוך כרום: <a href="article-claude-chrome-extension.html">תוסף קלוד לכרום</a>.</p>

            <h2>האם קלוד עובד בעברית</h2>
            <p>כן. כותבים לקלוד בעברית רגילה והוא עונה בעברית. אותו דבר בקלוד קוד: מסבירים במילים מה לבנות, והוא בונה.</p>
            <p>לפי התיעוד של Anthropic, קלוד מתמודד עם רוב שפות העולם שכתובות בתווי יוניקוד, והביצועים משתנים מעט משפה לשפה (<a href="https://platform.claude.com/docs/en/build-with-claude/multilingual-support" target="_blank" rel="noopener">מקור</a>). עברית היא אחת מהן.</p>
            <div class="note-box"><b>חשוב לדעת:</b> Anthropic לא מפרסמת ציון רשמי לעברית. מה שכתוב כאן מבוסס על התיעוד ועל העבודה שלנו, לא על מבחן רשמי.</div>

            <h2>קלוד בעברית חינם</h2>
            <p>יש מסלול חינמי, ואפשר לדבר בו בעברית בדיוק כמו במסלול בתשלום. רק קלוד קוד דורש מנוי.</p>
            {table(["", "Free", "בתשלום (Pro ומעלה)"], [
                ["לכתוב לקלוד בעברית", "כן", "כן"],
                ["קבלת תשובות בעברית", "כן", "כן"],
                ["קלוד קוד", "לא", "כן, מ-20$ לחודש"],
                ["כמה שימוש", "מוגבל, מתאפס כל כמה שעות", "יותר"],
            ])}
            <p class="art-src">נבדק ב-16 בדצמבר 2026 ב<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>.</p>
            <p class="more-link">כל הפרטים על המסלול החינמי: <a href="article-claude-free.html">קלוד בחינם</a>. ומה זה קלוד: <a href="article-what-is-claude.html">הסבר פשוט</a>. והמחירים: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>. ומה עם תמונות? <a href="article-can-claude-create-images.html">האם קלוד יכול ליצור תמונות</a>. ורוצים אפליקציה במחשב? <a href="article-download-claude-desktop.html">הורדת קלוד למחשב</a>.</p>

            <h2>יש קלוד בעברית? מה עם הממשק</h2>
            <p>התשובה כפולה. השיחה בעברית עובדת. אבל התפריטים והכפתורים של האפליקציה לא תורגמו: בין שפות התצוגה שמרכז העזרה של קלוד מונה אין עברית (<a href="https://support.claude.com/en/articles/10769299-how-to-use-claude-in-your-preferred-language" target="_blank" rel="noopener">מקור</a>).</p>
            {rows_html([
                ("מה בעברית", "מה שכותבים לקלוד ומה שהוא עונה"),
                ("מה באנגלית", "הכפתורים, התפריטים וההגדרות. בקורס ובמדריך שלנו כל כפתור מוסבר בעברית"),
                ("מצב קול", "בשפות שאינן אנגלית הוא עדיין בגרסת בטא, לפי מרכז העזרה. לא סומכים עליו לעבודה חשובה"),
            ])}
            <p class="more-link">רוצים לדבר עם המחשב בעברית במקום להקליד: <a href="article-claude-quick-write.html">Quick write, הקלדה קולית בכל מקום במחשב</a>.</p>
            <p class="more-link">רוצים ללמוד בעברית מההתחלה: <a href="course.html">קורס קלוד קוד בעברית, בחינם</a>.</p>

            <h2>קלוד בעברית מימין לשמאל: כשהטקסט נראה הפוך</h2>
            <p>לפעמים נקודה או סימן שאלה קופצים לצד הלא נכון, או שטקסט עם מילים באנגלית מסתדר מוזר. זו בעיית תצוגה ולא בעיה של קלוד.</p>
            {rows_html([
                ("בצ'אט", "מתעלמים. התשובה נכונה גם אם הסימן בצד הלא נכון"),
                ("כשמעתיקים למסמך", "מדביקים ב-Google Docs או בוורד ולוחצים על כפתור כיוון הטקסט מימין לשמאל"),
                ("באתר שקלוד קוד בונה", 'מבקשים בפירוש: "האתר בעברית, הכיוון מימין לשמאל (RTL)". אנחנו עושים ככה בכל פרויקט'),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> לכתוב בעברית רגילה, ובאתר לבקש RTL כבר בבקשה הראשונה.</div>

            <h2>איך לדבר עם קלוד בעברית כדי לקבל תשובה טובה</h2>
            {steps([
                ("כותבים כמו לבן אדם", ["בלי לתרגם לאנגלית בראש. משפט רגיל עובד."]),
                ("אומרים למי ובאיזה טון", ['למשל: "מייל לבעל הדירה, נעים אבל החלטי".']),
                ("מבקשים תיקון במילים", ['"קצר יותר", "פחות רשמי". <a href="article-what-is-prompt.html">איך כותבים פרומפט טוב</a>.']),
                ("בודקים מספרים ושמות", ["בעברית ובכל שפה, עוברים בעין על תאריכים, סכומים ושמות לפני ששולחים."]),
            ])}

            <h2>קלוד קוד בעברית</h2>
            <p>גם קלוד קוד מבין בקשות בעברית. כותבים לו "תבנה לי דף לסטודיו פילאטיס", והוא בונה. בקבצים עצמם הקוד נשאר באנגלית, וזה תקין.</p>
            <p class="more-link">מה זה קלוד קוד: <a href="article-what-is-claude-code.html">הסבר פשוט</a>. ובניית אתר שלם: <a href="article-build-website-with-ai.html">בניית אתר עם AI</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה קלוד בעברית?", "עוזר AI של Anthropic שאפשר לכתוב לו בעברית ולקבל תשובה בעברית."),
                ("איך מתחילים עם קלוד בעברית?", "נכנסים ל-claude.ai, נרשמים עם מייל או חשבון גוגל, וכותבים שאלה בעברית."),
                ("האם קלוד עובד בעברית?", "כן. כותבים בעברית ומקבלים תשובות בעברית, גם בקלוד קוד."),
                ("האם קלוד תומך בעברית בממשק?", "לא. הכפתורים והתפריטים באנגלית (נכון ל-16 בדצמבר 2026). השיחה עצמה בעברית."),
                ("האם קלוד בעברית בחינם?", "כן, אפשר לשוחח בעברית במסלול Free. קלוד קוד דורש מנוי בתשלום."),
                ("האם אפשר לדבר עם קלוד בעברית בקול?", "מצב הקול בשפות שאינן אנגלית עדיין בבטא, לפי מרכז העזרה של Anthropic."),
                ("איך מסדרים קלוד בעברית כשהטקסט הפוך?", "זו תצוגה בלבד. מדביקים ב-Google Docs ומפעילים כיוון מימין לשמאל, ובאתרים מבקשים RTL."),
                ("יש קורס קלוד בעברית?", 'כן, <a href="course.html">הקורס שלנו</a> חינמי ובעברית.'),
            ])}
            <p class="art-src">מקורות: <a href="https://platform.claude.com/docs/en/build-with-claude/multilingual-support" target="_blank" rel="noopener">תמיכה בריבוי שפות</a>, <a href="https://support.claude.com/en/articles/10769299-how-to-use-claude-in-your-preferred-language" target="_blank" rel="noopener">שפת הממשק</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">המחירון</a>. נבדק ב-16 בדצמבר 2026.</p>""",
    seo_title="קלוד בעברית: מה זה ואיך מתחילים (בחינם)",
    lead="קלוד בעברית עובד: כותבים לו בעברית ומקבלים תשובות בעברית, גם במסלול החינמי. רק הכפתורים באפליקציה נשארו באנגלית.",
    visual=ILL_HE,
    date="24 בדצמבר 2026",
)


ILL_USAGE = """<div class="ill ill-us" aria-hidden="true">
    <div class="cx-bar"><small>מכסת 5 השעות</small>
        <div class="cx-track"><i class="us-full">נגמרה</i></div>
        <div class="cx-leg"><span>מתמלאת מחדש בעוד שעתיים</span></div>
    </div>
    <div class="cx-bar us-week"><small>המכסה השבועית</small>
        <div class="cx-track"><i class="us-part">נוצלה</i><i class="cx-d"></i></div>
        <div class="cx-leg"><span>מתאפסת פעם בשבוע</span></div>
    </div>
    <div class="vb-fix us-do"><span>ממשיכים עכשיו עם קרדיטים</span><b>בתשלום</b></div>
</div>"""

build_article(
    "article-claude-usage-credits.html",
    "מנוי, מכסה וקרדיטים בקלוד: על מה משלמים",
    "איך עובד התשלום על קלוד: מה ההבדל בין מנוי לקרדיטים, מתי המכסה מתאפסת (כל 5 שעות וכל שבוע), מה גומר אותה מהר, ומה עושים כשהיא נגמרת.",
    5,
    f"""
            <h2>שלוש דרכים לשלם על קלוד</h2>
            <p>מנוי הוא כמו חבילת גלישה: משלמים מחיר קבוע, מקבלים כמות, והיא מתמלאת מחדש. קרדיטים הם כמו כרטיס נטען: טוענים כסף, וכל שימוש מוריד ממנו.</p>
            {table(["", "מנוי", "קרדיטים", "API"], [
                ["איך משלמים", "מחיר קבוע בחודש", "לפי שימוש", "לפי שימוש"],
                ["מתחדש לבד", "כן, כל 5 שעות וכל שבוע", "לא", "לא"],
                ["מתי משתמשים", "תמיד, זה הבסיס", "כשהמכסה נגמרה, או ל-Fable במנוי Pro", "כשמחברים את קלוד לתוכנה"],
                ["למי", "לכל מי שעובד עם קלוד", "למי שחייב להמשיך עכשיו", "למפתחים"],
            ])}

            <h2>המנויים והמכסה שכל אחד נותן</h2>
            {plans([
                ("Free", "0$", "מעט שימוש", False),
                ("Pro", "20$", "לחודש (17$ בתשלום שנתי)", True),
                ("Max", "100$", "לחודש, פי 5 מ-Pro", True),
                ("Ultra", "200$", "לחודש, פי 10 מ-Pro בשבוע", True),
            ])}
            <p>המכסה משותפת לכל המקומות. הצ'אט, קלוד קוד והאפליקציה במחשב שותים מאותה כוס.</p>
            <p class="art-src">נבדק ב-16 בדצמבר 2026 ב<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>. המנוי שנקרא פעם Max 20x נקרא היום Ultra.</p>
            <p class="more-link">איזה מנוי לבחור: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>מתי המכסה מתאפסת</h2>
            <p>למנוי יש שני שעונים, והם רצים במקביל.</p>
            {rows_html([
                ("מכסת 5 השעות", "מתחילה בהודעה הראשונה ששולחים, ומתמלאת במלואה חמש שעות אחר כך"),
                ("המכסה השבועית", "מתאפסת פעם בשבוע, ביום ובשעה קבועים לחשבון שלכם"),
                ("מכסה נפרדת ל-Fable", "Fable הוא המודל הכי חזק. ב-Max וב-Ultra מותר להשתמש בו עד חצי מהמכסה השבועית, וזה יורד גם מהמכסה הכללית. ב-Pro הוא רץ רק על קרדיטים, מההודעה הראשונה"),
                (None, "דוגמאות"),
                ("שלחתם הודעה ראשונה ב-9:00", "מכסת 5 השעות מתמלאת ב-14:00, גם אם גמרתם אותה כבר ב-10:30"),
                ("גמרתם את המכסה השבועית ביום שלישי", "מחכים ליום האיפוס. מכסת 5 השעות לא עוזרת כאן"),
            ])}
            <div class="note-box"><b>איפה רואים את זה:</b> בהגדרות, תחת Usage. שם כתוב כמה נשאר בכל מכסה ומתי היא מתאפסת.</div>
            <p>בחשבון Ultra מאומת אין מכסת 5 שעות, רק שבועית. את האימות Anthropic עושה לבד, ועד אז חלה מגבלה זמנית.</p>
            <p class="more-link">צילומי מסך של העמוד הזה: <a href="guide-11.html">כמה נשאר מהמנוי</a>.</p>

            <h2>מה גומר את המכסה מהר</h2>
            <p>אין מספר הודעות קבוע. כמה מהר המכסה נגמרת תלוי בכמות העבודה שקלוד עושה, ו-Anthropic לא מפרסמת נוסחה מדויקת.</p>
            {rows_html([
                ("המודל", "מודל חזק צורך יותר. Fable הכי הרבה, Haiku הכי מעט"),
                ("שיחה ארוכה", "ככל שהשיחה מתארכת, כל הודעה חדשה צורכת יותר"),
                ("קבצים גדולים", "מסמך של 200 עמודים צורך יותר ממסמך של עמוד אחד"),
                ("כלים", "חיפוש באינטרנט, מחקר וחיבורים לאפליקציות אחרות צורכים הרבה"),
                ("כמה סוכנים במקביל", "בקלוד קוד כל סוכן שולח בקשות משלו, נוסף על השיחה הראשית. צוות סוכנים צורך הרבה יותר משיחה אחת"),
            ])}
            <p class="art-src">לפי <a href="https://support.claude.com/en/articles/9797557-usage-limit-best-practices" target="_blank" rel="noopener">מרכז העזרה</a> ו<a href="https://code.claude.com/docs/en/costs" target="_blank" rel="noopener">תיעוד העלויות של קלוד קוד</a>.</p>
            <p class="more-link">מה זה סוכנים במקביל: <a href="article-claude-code-subagents.html">סוכני משנה בקלוד קוד</a>.</p>

            <h2>קרדיטים: מה זה ומתי הם נכנסים לפעולה</h2>
            <p>קרדיטים הם כסף שטוענים מראש לחשבון. באנגלית: Usage credits, ופעם קראו לזה Extra usage. הם קיימים ב-Pro, ב-Max וב-Ultra.</p>
            {rows_html([
                ("מתי הם עובדים", "כשאחת המכסות נגמרה. עד אז המנוי משלם"),
                ("החריג", "במנוי Pro, כל שימוש ב-Fable יורד מהקרדיטים מההודעה הראשונה, גם כשהמכסה מלאה"),
                ("כמה זה עולה", "לפי שימוש, במחירון ה-API. מודל חזק יותר עולה יותר"),
                ("האם הם מתחדשים", "לא. נגמרו, צריך לטעון שוב"),
                ("האם הם מקדימים את האיפוס", "לא. המכסה מתאפסת באותה שעה, עם קרדיטים או בלי"),
                ("תוקף", "קרדיטים שנקנו מ-7 בדצמבר 2026 פגים אחרי 12 חודשים. מה שנקנה לפני כן לא פג"),
                ("החזר כספי", "בדרך כלל אין"),
            ])}
            <p>וזה המחירון שלפיו הקרדיטים יורדים. המחיר הוא למיליון טוקנים, וטוקן הוא חתיכה של מילה.</p>
            {table(["מודל", "מה שקלוד קורא", "מה שקלוד כותב"], [
                ["Haiku 5.5", "0.10$ (בבקשה ארוכה: 0.50$)", "0.50$ (בבקשה ארוכה: 2.50$)"],
                ["Sonnet 5.5", "2$", "10$"],
                ["Opus 5.5", "4$", "20$"],
                ["Fable 5.2", "8$", "40$"],
            ])}
            <p>בקשה ארוכה ב-Haiku היא בקשה שקלוד קורא בה יותר מ-100 אלף טוקנים. ואלה מחירי הבסיס: Fable עולה פי 4 מ-Sonnet. שלושה סוכנים על Fable, כל אחד קורא פרויקט שלם, ו-20$ עלולים להיגמר בתוך דקות.</p>
            <p class="art-src">נבדק ב-16 בדצמבר 2026: <a href="https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans" target="_blank" rel="noopener">ניהול קרדיטים</a>, <a href="https://platform.claude.com/docs/en/about-claude/pricing" target="_blank" rel="noopener">מחירון ה-API</a>.</p>

            <h2>איך לא מקבלים חשבון מפתיע</h2>
            {steps([
                ("קובעים תקרה חודשית", ["בהגדרות הקרדיטים קובעים סכום מקסימלי לחודש. כשמגיעים אליו, קלוד עוצר."]),
                ("בודקים את הטעינה האוטומטית", ["יש אפשרות שהחשבון ייטען לבד כשהיתרה יורדת. משאירים אותה כבויה עד שמבינים כמה אתם צורכים."]),
                ("עובדים על קרדיטים בזהירות", ["סוכן אחד, מודל Sonnet, ושיחה חדשה כשעוברים לנושא חדש."]),
            ])}

            <h2>ומה זה API</h2>
            <p>API הוא הדרך של תוכנות לדבר עם קלוד. למשל חנות אינטרנטית שרוצה שקלוד יענה ללקוחות שלה. משלמים שם רק לפי שימוש, בחשבון נפרד, ואין מסלול חינמי.</p>
            <p>מי שעובד בצ'אט או בקלוד קוד לא צריך API. ב-Max וב-Ultra מקבלים כל חודש גם יתרת API (100$ או 200$), אבל היא נפרדת: היא לא מגדילה את המכסה ולא משלמת על קלוד קוד. צריך להפעיל אותה בחשבון ה-API, ומה שלא נוצל עד סוף החודש נמחק.</p>
            <p class="art-src">מקור: <a href="https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers" target="_blank" rel="noopener">יתרת API למנויים</a>.</p>

            <h2>המכסה נגמרה. מה עושים</h2>
            {duo([
                ("זה קורה לפעמים", "מחכים או טוענים קצת", "אם זה דחוף, טוענים סכום קטן עם תקרה. אם לא, חוזרים אחרי האיפוס."),
                ("זה קורה כל יום", "משדרגים מנוי", "ב-Max המכסה גדולה פי 5 מ-Pro, במחיר קבוע ובלי מונה שרץ."),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מנוי שמתאים לכמות העבודה, וקרדיטים רק כדי לסיים משהו דחוף. מחיר קבוע לא מפתיע בסוף החודש.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה ההבדל בין מנוי לקרדיטים בקלוד?", "מנוי הוא מחיר קבוע שנותן מכסה שמתחדשת. קרדיטים הם כסף שטוענים מראש ויורד לפי שימוש, והם נכנסים לפעולה כשהמכסה נגמרה, או כשמשתמשים ב-Fable במנוי Pro."),
                ("כל כמה זמן המכסה של קלוד מתאפסת?", "יש שתי מכסות: אחת מתמלאת חמש שעות אחרי ההודעה הראשונה, ואחת מתאפסת פעם בשבוע."),
                ("קניתי קרדיטים ב-20$. זה כמו מנוי Pro ב-20$?", "לא. המנוי נותן מכסה שמתחדשת כל 5 שעות וכל שבוע. קרדיטים הם סכום חד פעמי שיורד לפי שימוש."),
                ("למה הקרדיטים נגמרו כל כך מהר?", "בדרך כלל בגלל מודל חזק, כמה סוכנים במקביל או שיחה ארוכה. כל אלה מגדילים את כמות העבודה, והקרדיטים יורדים לפיה."),
                ("אפשר להגביל כמה כסף יורד על קרדיטים?", "כן. בהגדרות קובעים סכום מקסימלי לחודש."),
                ("המכסה של קלוד קוד נפרדת מהמכסה של הצ'אט?", "לא. זו אותה מכסה, וכל מה שעושים בשניהם נספר יחד."),
                ("שעות העומס מקטינות את המכסה?", "בדפים הרשמיים אין כלל כזה (נכון ל-16 בדצמבר 2026). כתוב רק שייתכנו מגבלות נוספות כדי לנהל עומס."),
                ("יש לי מנוי, ובכל זאת ירד לי כסף על קלוד קוד. למה?", "בודקים בהגדרות, תחת Usage, אם ירדו קרדיטים. זה קורה כשמכסה נגמרה, כשמשתמשים ב-Fable במנוי Pro, או כשהטעינה האוטומטית פועלת. אפשרות נוספת: קלוד קוד מחובר לחשבון API במקום למנוי."),
            ])}
            <p class="more-link">עוד דרכים לחסוך במכסה: <a href="article-claude-code-clear-compact.html">מתי מנקים שיחה ומתי מכווצים אותה</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים</a>, <a href="https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work" target="_blank" rel="noopener">איך עובדות מגבלות השימוש</a>, <a href="https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans" target="_blank" rel="noopener">ניהול קרדיטים</a>, <a href="https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan" target="_blank" rel="noopener">קלוד קוד עם מנוי</a>, <a href="https://platform.claude.com/docs/en/about-claude/pricing" target="_blank" rel="noopener">מחירון ה-API</a>. נבדק ב-16 בדצמבר 2026.</p>""",
    seo_title="מנוי, מכסה וקרדיטים בקלוד: איך התשלום עובד",
    lead="מנוי של קלוד נותן מכסה שמתמלאת מחדש כל 5 שעות וכל שבוע. קרדיטים הם כסף נפרד שיורד לפי שימוש, בדרך כלל אחרי שהמכסה נגמרה.",
    visual=ILL_USAGE,
    date="16 בדצמבר 2026",
)


ILL_DSN = """<div class="ill ill-dn" aria-hidden="true">
    <div class="dn-ask"><small>אתם כותבים</small><span>עמוד נחיתה לחנות פרחים, עם תמונה גדולה וכפתור הזמנה</span></div>
    <div class="dn-canvas"><b>פרחי הגינה</b><i class="dn-pic"></i><i></i><em>להזמנה</em></div>
    <div class="vb-fix dn-do"><span>העיצוב נבנה לצד השיחה</span><b>בלי Figma</b></div>
</div>"""

build_article(
    "article-what-is-claude-design.html",
    "מה זה Claude Design (קלוד דיזיין) ואיך משתמשים בו",
    "מה זה Claude Design, או קלוד דיזיין בעברית: כלי של Anthropic שמצייר עיצובים, מצגות ואבות טיפוס לפי תיאור במילים. איפה פותחים אותו, כמה עולה, ואיך עובדים איתו.",
    5,
    f"""
            <h2>מה זה Claude Design (קלוד דיזיין)</h2>
            <p>Claude Design, שבעברית מכנים אותו קלוד דיזיין, הוא כלי של Anthropic שמצייר בשבילכם עיצובים לפי תיאור במילים. אתם כותבים מה צריך, והעיצוב מופיע על לוח ציור ליד השיחה. אחר כך מתקנים אותו בשיחה, בהערות או בגרירה.</p>
            <p>אין מה להוריד. זה חלק מקלוד, עם אותו חשבון ואותה מכסה. אפשר לבנות בו דגמים ראשוניים (אבות טיפוס) של אפליקציה, עמודי נחיתה, מצגות ומסמכי עמוד אחד. Anthropic השיקה אותו ב-17 באפריל 2026 (<a href="https://www.anthropic.com/news/claude-design-anthropic-labs" target="_blank" rel="noopener">הודעת ההשקה</a>).</p>
            {rows_html([
                ("מה הוא עושה", "מצייר עיצוב לפי תיאור, ומתקן לפי ההערות שלכם"),
                ("למי הוא מתאים", "למי שרוצה לראות איך משהו ייראה לפני שמשלמים למי שיבנה אותו"),
                ("מה יוצא ממנו", "קובץ לשמירה (PDF, PNG, HTML), או שליחה לכלים כמו Canva ו-Lovable"),
            ])}

            <h2>איפה פותחים Claude Design היום</h2>
            <p>האתר העצמאי של Claude Design נסגר ב-14 בדצמבר 2026. היום הוא חלק מקלוד עצמו, כסוג של ארטיפקט, כלומר דף שקלוד בונה לצד השיחה. ארבע דרכים להתחיל:</p>
            {rows_html([
                ("בשיחה רגילה", "מבקשים עיצוב, למשל &quot;תכין לי עמוד אחד מההצעה הזאת&quot;. או בוחרים Output ואז Design בתפריט שליד תיבת ההודעה"),
                ("בלשונית Artifacts", "בוחרים תבנית Design"),
                ("בקלוד קוד", "כותבים <code>/design</code>, באפליקציה למחשב או בטרמינל"),
                ("באפליקציה בטלפון", "מבקשים עיצוב ומחכים לתוצאה בלשונית Artifacts. אפשר לערוך גם שם"),
            ])}
            <p class="more-link">ועוד על ההבדל בין הצ'אט לקלוד קוד: <a href="article-claude-code-vs-claude-chat.html">קלוד קוד או קלוד בצ'אט</a>.</p>

            <h2>כמה עולה קלוד דיזיין, והאם הוא בחינם</h2>
            <p>אין מחיר נפרד. הוא זמין בכל המסלולים, כולל החינמי, ודולק כברירת מחדל (<a href="https://support.claude.com/en/articles/14604416-get-started-with-claude-design" target="_blank" rel="noopener">מרכז העזרה</a>). המכסה היא כמו חבילת גלישה: העיצוב נספר ממנה כמו כל שיחה, וכשהיא נגמרת מחכים שתתחדש או משדרגים.</p>
            {table(["", "Free", "מנוי בתשלום"], [
                ["עיצוב מתיאור", "כן", "כן"],
                ["מערכת עיצוב של המותג", "לא כלולה", "כן"],
                ["גודל המכסה", "קטן", "לפי המנוי"],
            ])}
            <p class="more-link">על המכסה ועל מה שגומר אותה: <a href="article-claude-usage-credits.html">מנוי, מכסה וקרדיטים בקלוד</a>. ומחירי המנויים: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>איך עובדים עם קלוד דיזיין: עיצוב ראשון</h2>
            {steps([
                ("פותחים שיחה", ["בקלוד, מבקשים עיצוב או בוחרים Output ואז Design."]),
                ("כותבים מה בונים", ["מה בונים, איך זה יסודר, מה כתוב בו ולמי זה מיועד. למשל: &quot;עמוד נחיתה לחנות פרחים, תמונה גדולה למעלה, שלושה מוצרים ממחירון, לקהל שמזמין מתנה&quot;."]),
                ("מוסיפים הקשר", ["צילום מסך של עיצוב שאהבתם, מסמך או קוד של האתר הקיים. בלי זה הוא ימציא סגנון משלו, ועם צילום מסך הוא יתקרב לסגנון שלכם."]),
                ("מסתכלים על הלוח", ["הגרסה הראשונה בדרך כלל לא מושלמת, וזה בסדר."]),
                ("מתקנים, ואז משתפים או מייצאים", ["מתקנים עד שמרוצים, ואז לוחצים Share."]),
            ])}
            <p class="more-link">איך כותבים בקשה טובה לקלוד בכלל: <a href="article-what-is-prompt.html">מה זה פרומפט</a>.</p>

            <h2>שלוש דרכים לתקן עיצוב</h2>
            {duo([
                ("שיחה", "לשינוי גדול", "&quot;תעשה את הצבעים כהים ופשוטים יותר&quot;, &quot;תראה לי שלוש דרכים לסדר את העמוד&quot;."),
                ("הערה על חלק מהעיצוב", "לשינוי קטן", "לוחצים על חלק מהעיצוב וכותבים מה לשנות בו, למשל &quot;הכפתור הזה גדול יותר&quot;. אפשר גם לגרור ולשנות גודל ישר על הלוח."),
            ])}
            <p>אם הערה לא נקלטה או נעלמה, מדביקים אותה בשיחה. מרכז העזרה מכיר את התקלה הזאת.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> שיחה כשמשנים את העמוד כולו, הערה כשמשנים דבר אחד.</div>

            <h2>מערכת עיצוב: איך העיצוב מתאים למותג</h2>
            <p>מערכת עיצוב היא כמו דף הוראות של המותג: אילו צבעים, איזה פונט ואילו כפתורים. כשיש אחת, כל עיצוב חדש יוצא כבר בצבעים ובפונט שלכם.</p>
            <p>אפשר להעלות קבצי עיצוב, לחבר חשבון GitHub (מקום שבו שומרים קוד) או לבחור תיקייה במחשב. בקלוד קוד הפקודה <code>/design-sync</code> שולחת את מערכת העיצוב לקלוד, וההמשך נבנה בכפתורים ובכותרות שכבר יש לכם. בלי מערכת עיצוב העמוד יעבוד, אבל ייראה כמו כל עמוד אחר.</p>

            <h2>איך מייצאים ולאן שולחים</h2>
            <p>לוחצים Share ואז Export. הקבצים: HTML, PDF, PNG ו-ZIP (תחת More formats). HTML הוא קובץ של דף אינטרנט, ו-ZIP הוא תיקייה דחוסה. אפשר גם לשלוח ישר לכלים כמו Canva, Lovable, Base44, Replit, v0, Vercel, Netlify, Gamma, Miro ו-Wix.</p>
            <p>אין עדיין היסטוריית גרסאות, כלומר אי אפשר לחזור לגרסה קודמת. לפני שינוי גדול שמרו עותק (<a href="https://support.claude.com/en/articles/14604416-get-started-with-claude-design" target="_blank" rel="noopener">מרכז העזרה</a>).</p>

            <h2>איך הופכים עיצוב של קלוד דיזיין לאתר אמיתי</h2>
            <p>כשהעיצוב מוכן, פותחים את התפריט שמתחת לשם העיצוב ובוחרים Hand off to Claude Code (<a href="https://support.claude.com/en/articles/14604416-get-started-with-claude-design" target="_blank" rel="noopener">מרכז העזרה</a>).</p>

            <h2>קלוד דיזיין, קלוד קוד או Canva: מה בוחרים</h2>
            {table(["", "מה הוא עושה", "מתי משתמשים"], [
                ["Claude Design", "מצייר עיצוב מתיאור", "כשצריך לראות איך זה ייראה"],
                ["קלוד קוד", "בונה תוכנה אמיתית", "כשהעיצוב מוכן ורוצים אתר שעובד"],
                ["Canva", "ממשיכים לערוך שם", "כשרוצים להמשיך בכלי שמכירים"],
            ])}
                        <p>איך זה מתחבר לבניית אתר מההתחלה: <a href="article-build-website-with-ai.html">בניית אתר עם AI</a>. וללמוד קלוד קוד צעד אחרי צעד: <a href="course.html">הקורס החינמי</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה קלוד דיזיין?", "זה Claude Design, כלי של Anthropic שמצייר עיצובים, אבות טיפוס, מצגות ומסמכי עמוד אחד לפי תיאור במילים, ומתקנים אותו בשיחה."),
                ("האם Claude Design בחינם?", "הוא זמין גם במסלול החינמי של קלוד ודולק כברירת מחדל. מערכות עיצוב למותג לא נכללות במסלול החינמי."),
                ("כמה עולה Claude Design?", "אין מחיר נפרד. העבודה נספרת מהמכסה של המנוי שלכם."),
                ("איפה נכנסים ל-Claude Design אחרי שהאתר שלו נסגר?", "בתוך קלוד: בשיחה, בלשונית Artifacts, בקלוד קוד עם /design ובאפליקציה לטלפון."),
                ("האם צריך להיות מעצב כדי להשתמש בו?", "לא. כותבים מה צריך, ומתקנים לפי מה שרואים."),
                ("מה ההבדל בין קלוד לקלוד דיזיין?", "קלוד רגיל עונה בטקסט. קלוד דיזיין הוא החלק בתוכו שמצייר עיצוב ליד השיחה, ואפשר לערוך אותו בהערות ובגרירה."),
                ("מה ההבדל בין Claude Design לקלוד קוד?", "Claude Design מצייר איך זה ייראה. קלוד קוד בונה את התוכנה האמיתית, ואפשר להעביר אליו עיצוב מוכן."),
                ("צריך להוריד משהו כדי להשתמש בקלוד דיזיין, ב-Windows או ב-Mac?", "לא. הוא בתוך קלוד, באתר, באפליקציה ובקלוד קוד, בלי הורדה נפרדת."),
                ("אפשר להשתמש ב-Claude Design מהטלפון?", "כן. בטלפון מבקשים ועורכים, ואת הגדרות השיתוף משנים במחשב."),
                ("האם Claude Design מחליף את Figma?", "לא בטוח. Anthropic לא מציגה אותו כתחליף. אם אתם עובדים ב-Figma, נסו עיצוב אחד בשניהם."),
            ])}
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/14604416-get-started-with-claude-design" target="_blank" rel="noopener">התחלה עם Claude Design</a>, <a href="https://www.anthropic.com/news/claude-design-anthropic-labs" target="_blank" rel="noopener">הודעת ההשקה</a>, <a href="https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude" target="_blank" rel="noopener">מעבר מהגרסה העצמאית</a>. נבדק ב-29 בדצמבר 2026.</p>""",
    seo_title="קלוד דיזיין (Claude Design): מה זה ואיך משתמשים בו",
    lead="קלוד דיזיין, או Claude Design, הוא כלי של Anthropic שמצייר עיצובים, מצגות ואבות טיפוס לפי תיאור במילים. הוא בחינם, והוא נמצא היום בתוך קלוד.",
    visual=ILL_DSN,
    date="17 בדצמבר 2026",
)


ILL_FREE = """<div class="ill ill-fr" aria-hidden="true">
    <div class="fr-card"><div class="fr-top"><b>Free</b><strong>0$</strong></div>
        <div class="fr-row"><i></i>צ'אט בעברית</div>
        <div class="fr-row"><i></i>חיפוש באינטרנט</div>
        <div class="fr-row"><i></i>קבצים ומסמכים</div>
        <div class="fr-row no"><i></i>קלוד קוד</div>
    </div>
    <div class="fr-meter"><small>מכסה: כל 5 שעות</small><div class="fr-track"><i></i></div></div>
</div>"""

build_article(
    "article-claude-free.html",
    "קלוד בחינם: מה מקבלים במסלול Free ומתי המכסה נגמרת",
    "קלוד בחינם: כן, יש מסלול Free בלי כרטיס אשראי. מה כלול בו, מה חסר (קלוד קוד, Opus), איך עובדת המכסה כל 5 שעות, ומתי כדאי לשדרג.",
    4,
    f"""
            <h2>האם קלוד בחינם</h2>
            <p>כן. יש מסלול Free שעולה 0, והוא כולל שיחה, חיפוש באינטרנט ויצירת קבצים. הגבלה אחת: כמות השימוש מוגבלת, כל 5 שעות וגם כל שבוע (<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים</a>).</p>
            <p>זה אותו קלוד שמשלמים עליו במסלולים אחרים, רק עם פחות שימוש ובלי כמה תכונות. לא צריך להתחיל בתשלום כדי לנסות.</p>

            <h2>מה כלול במסלול החינמי</h2>
            {table(["", "Free"], [
                ["שיחה באתר, בטלפון ובאפליקציה למחשב", "כן"],
                ["חיפוש באינטרנט", "כן"],
                ["יצירה ועריכה של קבצים", "כן"],
                ["חיבורים לשירותים אחרים (Connectors)", "כן"],
                ["פרויקטים", "עד 5"],
                ["זיכרון, ארטיפקטים, סקילים ומצב קול", "כן"],
                ["שיחה אנונימית (Incognito)", "כן"],
            ])}
            <p class="art-src">נבדק ב-18 בדצמבר 2026 ב<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>.</p>
            <p class="more-link">מה זה קלוד ואיך מתחילים: <a href="article-what-is-claude.html">הסבר פשוט</a>. ובעברית: <a href="article-claude-in-hebrew.html">קלוד בעברית</a>.</p>

            <h2>מה לא כלול בקלוד בחינם</h2>
            {rows_html([
                ("קלוד קוד", "לא כלול. הוא מתחיל במסלול Pro (<a href='article-claude-code-price.html'>כמה עולה קלוד קוד</a>)"),
                ("הדגם Opus", "לא זמין ב-Free. זמינים Sonnet ו-Haiku"),
                ("Research", "לא כלול"),
                ("Claude בכרום", "לא כלול"),
                ("משימות מתוזמנות", "לא כלולות"),
            ])}
            <p>כלומר אפשר לדבר, לכתוב ולנתח קבצים, אבל לא לבנות אתר שלם בקלוד קוד. ללמוד איך עושים את זה אפשר בלי לשלם: <a href="course.html">הקורס החינמי</a>.</p>

            <h2>איך עובדת המכסה: מתי קלוד בחינם נגמר</h2>
            <p>דמיינו חבילת גלישה. אין ספירה של הודעות, יש מכסה, והיא נגמרת מהר יותר כשהשיחה ארוכה, הקובץ גדול והדגם חזק. Anthropic לא מפרסמת מספר הודעות קבוע.</p>
            {rows_html([
                ("מכסת 5 שעות", "מתחילה כשאתם שולחים הודעה ראשונה, ומתמלאת מחדש חמש שעות אחר כך, לפי מרכז העזרה"),
                ("מכסה שבועית", "מתאפסת פעם בשבוע, בזמן קבוע שנקבע לחשבון"),
                ("מה גומר אותה מהר", "שיחות ארוכות, קבצים גדולים ושימוש בדגם חזק"),
            ])}
            <p class="art-src">מרכז העזרה מתאר את שתי המכסות בעיקר בהקשר של מסלולים בתשלום. ל-Free אין שם מספרים מדויקים, ו-Anthropic יכולה לשנות אותם.</p>
            <p class="more-link">הסבר מלא על מכסה וקרדיטים: <a href="article-claude-usage-credits.html">מנוי, מכסה וקרדיטים בקלוד</a>.</p>

            <h2>איך לחסוך במכסה</h2>
            {steps([
                ("פותחים שיחה חדשה לכל נושא", ["שיחה ארוכה נשלחת כולה בכל הודעה, ולכן היא אוכלת יותר."]),
                ("מבקשים הכול בהודעה אחת", ["במקום חמש הודעות קטנות, הודעה אחת ברורה. <a href='article-what-is-prompt.html'>איך כותבים פרומפט טוב</a>."]),
                ("מעלים רק את מה שצריך", ["קובץ גדול גומר את המכסה מהר. מעלים את העמודים הרלוונטיים."]),
                ("מחכים לאיפוס", ["כשהמכסה נגמרת, חוזרים אחרי חמש שעות מההודעה הראשונה."]),
            ])}

            <h2>קלוד בחינם לסטודנטים</h2>
            <p>בדף המחירים של Anthropic לא מצאנו הטבה חינמית לסטודנטים. יש שם מסלול Education, אבל הוא מיועד למוסדות שלמים ולא ליחידים. אם המוסד שלכם הצטרף, הוא יעדכן אתכם.</p>

            <h2>מתי כדאי לעבור מקלוד בחינם ל-Pro</h2>
            {duo([
                ("נשארים ב-Free", "אם המכסה מספיקה", "שאלות, כתיבה, סיכומים ועבודה מדי פעם."),
                ("עוברים ל-Pro", "אם נתקעים או רוצים קלוד קוד", "20$ לחודש, או 17$ בחודש בתשלום שנתי (200$ מראש)."),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים ב-Free. משדרגים רק כשהמכסה נגמרת לכם שוב ושוב, או כשרוצים לבנות עם קלוד קוד.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם קלוד בחינם?", "כן, יש מסלול Free. הוא כולל שיחה, חיפוש באינטרנט וקבצים, עם מכסה מוגבלת."),
                ("האם קלוד חינמי לגמרי?", "המסלול הבסיסי חינמי. קלוד קוד ודגם Opus דורשים מנוי בתשלום."),
                ("האם קלוד קוד בחינם?", "לא. לפי דף המחירים, קלוד קוד לא כלול ב-Free ומתחיל ב-Pro."),
                ("קלוד בחינם בעברית?", "כן, כותבים ומקבלים תשובות בעברית גם ב-Free. אפשר לקרוא עוד ב<a href='article-claude-in-hebrew.html'>קלוד בעברית</a>."),
                ("מתי המכסה של קלוד מתאפסת?", "מכסת 5 השעות מתמלאת חמש שעות אחרי ההודעה הראשונה, והשבועית פעם בשבוע בזמן קבוע."),
                ("כמה הודעות אפשר לשלוח בקלוד בחינם?", "אין מספר קבוע. זה תלוי באורך השיחה, בגודל הקבצים ובדגם."),
                ("יש קלוד בחינם לסטודנטים?", "לא מצאנו הטבה חינמית לסטודנטים בדף המחירים של Anthropic."),
                ("כמה עולה Pro?", "20$ לחודש, או 17$ בחודש בתשלום שנתי."),
            ])}
            <p class="art-src">מקורות: <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים</a>, <a href="https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work" target="_blank" rel="noopener">איך עובדות מגבלות השימוש</a>. נבדק ב-18 בדצמבר 2026.</p>""",
    seo_title="קלוד בחינם: מה כלול ב-Free ומתי המכסה נגמרת",
    lead="קלוד בחינם קיים: מסלול Free בלי תשלום, עם שיחה, חיפוש וקבצים. מה שחסר זה קלוד קוד, והמכסה מתמלאת מחדש כל 5 שעות.",
    visual=ILL_FREE,
    date="18 בדצמבר 2026",
)

ILL_COP = """<div class="ill ill-cp" aria-hidden="true">
    <div class="cp-ask"><small>אותה בקשה לשניהם</small><span>תתקן את הכפתור שלא עובד בדף ההזמנות</span></div>
    <div class="cp-row">
        <div class="cp-c cp-hl"><b>קלוד קוד</b><small>עובד לבד על כמה קבצים</small><p>מצאתי את הבעיה, תיקנתי בשלושה קבצים ובדקתי.</p><em>סיים ✓</em></div>
        <div class="cp-c"><b>Copilot</b><small>עוזר בתוך העורך</small><p class="cp-line"><i></i><i></i><i></i></p><em>הצעה בשורה</em></div>
    </div>
</div>"""

build_article(
    "article-claude-code-vs-copilot.html",
    "מה ההבדל בין קלוד קוד ל-Copilot ומה מתאים למי שלא מתכנת",
    "קלוד קוד או GitHub Copilot: מה ההבדל, איפה כל אחד עובד, כמה עולה קלוד קוד, ומה לבחור אם לא כותבים קוד בעצמכם.",
    4,
    f"""
            <h2>Claude Code או Copilot: ההבדל בקצרה</h2>
            <p>קלוד קוד הוא עוזר שמקבל משימה במילים ועובד עליה בעצמו. Copilot של GitHub הוא עוזר שיושב בתוך עורך הקוד ומציע שורות תוך כדי שמתכנת כותב.</p>
            <p>אם אתם לא כותבים קוד בעצמכם, קלוד קוד הרבה יותר קרוב למה שאתם צריכים: אתם מסבירים מה רוצים, והוא בונה.</p>
            {duo([
                ("קלוד קוד", "מקבל משימה ועובד עליה", "כותבים בעברית 'תבנה דף הזמנות', והוא יוצר קבצים, מריץ ובודק. אפשר לעבוד בלי לראות קוד בכלל."),
                ("Copilot", "מציע תוך כדי כתיבה", "נבנה בשביל מי שכותב קוד בעורך. יש לו גם מצב שיחה ומצב סוכן, אבל הוא עדיין חלק מסביבת מתכנתים."),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> קלוד קוד, אם אתם לא מתכנתים. Copilot מתאים בעיקר למי שכבר יושב בעורך קוד כל יום.</div>

            <h2>קלוד קוד מול Copilot: איפה כל אחד עובד</h2>
            <p>קלוד קוד עובד בכמה מקומות, ואתם בוחרים את הנוח לכם (<a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">מקור</a>).</p>
            {rows_html([
                ("טרמינל", "החלון השחור שמקלידים בו פקודות. הדרך הבסיסית"),
                ("תוסף VS Code", "חלון שיחה לצד הקבצים, כולל בקרסר ובעורכים דומים"),
                ("JetBrains", "תוסף לעורכי הקוד של JetBrains"),
                ("אפליקציה למחשב", "בלי טרמינל בכלל"),
                ("דפדפן וטלפון", "claude.ai/code, בלי להתקין כלום"),
            ])}
            <p class="more-link">רוצים להתחיל בדפדפן? <a href="article-claude-code-online.html">קלוד קוד אונליין</a>. ואיפה עובדים בפועל: <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.</p>

            <h2>Claude Code vs Copilot pricing: כמה עולה כל אחד</h2>
            <p>קלוד קוד כלול במסלולי התשלום של קלוד, ולא במסלול החינמי (<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים</a>).</p>
            {plans([
                ("Free", "0$", "שיחה בלבד", False),
                ("Pro", "20$", "17$ בתשלום שנתי", True),
                ("Max", "100$", "פי 5 משימוש Pro", True),
                ("Ultra", "200$", "הכי הרבה שימוש", True),
            ])}
            <p>המחירים של Copilot נקבעים ב-GitHub ומשתנים, ולכן לא העתקנו אותם לכאן. את המחירון העדכני רואים בדף התוכניות של GitHub. השוואת מחיר אמיתית תלויה גם בכמה משתמשים, ולא רק במחיר החודשי.</p>
            <p class="art-src">נבדק ב-18 בדצמבר 2026 ב<a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>.</p>
            <p class="more-link">כל המחירים בהרחבה: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>. ומה כלול בחינם: <a href="article-claude-free.html">קלוד בחינם</a>.</p>

            <h2>האם Copilot עובד גם עם Claude</h2>
            <p>כן, בחלק מהתוכניות של Copilot אפשר לבחור דגמים של Anthropic. זה לא הופך אותו לקלוד קוד: הדגם אותו דגם, אבל הכלי עצמו שונה, כי קלוד קוד הוא אפליקציה של Anthropic שבנויה סביב עבודה עצמאית על פרויקט.</p>
            <div class="note-box"><b>חשוב לדעת:</b> מה זמין באיזו תוכנית של Copilot משתנה. בודקים בדף של GitHub לפני שמשלמים.</div>

            <h2>Claude Code או Copilot לעבודה עם GitHub</h2>
            <p>קלוד קוד מתחבר ל-GitHub: אפשר להפעיל אותו ב-GitHub Actions כדי שיבדוק בקשות שינוי ויסדר נושאים (<a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">מקור</a>). לא צריך לבחור: הרבה אנשים משתמשים ב-GitHub לשמירת הפרויקט וגם בקלוד קוד לעבודה עליו.</p>
            <p class="more-link">שומרים את הפרויקט ב-GitHub? <a href="article-github-backup.html">איך מגבים פרויקטים</a>.</p>

            <h2>מה מתאים למי שלא מתכנת</h2>
            {steps([
                ("אם אתם רוצים לבנות אתר או אפליקציה", ['קלוד קוד. מתארים במילים, ומקבלים תוצאה. <a href="article-build-website-with-ai.html">בניית אתר עם AI</a>.']),
                ("אם אתם מתכנתים שכותבים כל יום בעורך", ["Copilot נוח כי הוא כבר שם. אפשר גם לשלב עם קלוד קוד."]),
                ("אם אתם לא בטוחים", ["מתחילים בקלוד החינמי, ועוברים לקלוד קוד כשרוצים לבנות."]),
            ])}
            <p class="more-link">עוד על קרסר וקודקס: <a href="article-claude-code-vs-codex-cursor.html">קלוד קוד, קודקס או קרסר</a>. ובין קלוד לצ'אט: <a href="article-claude-vs-chatgpt.html">קלוד או ChatGPT</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה ההבדל בין Claude Code ל-Copilot?", "קלוד קוד מקבל משימה ועובד עליה לבד. Copilot מציע קוד תוך כדי שמתכנת כותב בעורך."),
                ("מה עדיף, Claude Code או Copilot?", "למי שלא מתכנת: קלוד קוד. למתכנת שיושב בעורך כל היום: Copilot הוא נוח, וקלוד קוד מוסיף עבודה עצמאית על משימות גדולות."),
                ("Claude Code vs Copilot pricing: מה זול יותר?", "קלוד קוד מ-20$ לחודש (17$ בשנתי). את המחיר של Copilot בודקים בדף של GitHub, כי הוא משתנה."),
                ("אפשר להשתמש ב-Claude Code ב-VS Code?", 'כן. יש תוסף ל-VS Code, וגם לקרסר ולעורכים דומים. <a href="article-claude-code-vs-codex-cursor.html">עוד על קרסר</a>.'),
                ("האם קלוד קוד בחינם?", 'לא במסלול Free. הוא כלול ב-Pro ומעלה. <a href="article-claude-code-price.html">כל המחירים</a>.'),
                ("איפה לומדים קלוד קוד בעברית?", 'ב<a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או ב<a href="guide-1.html">מדריך הכתוב</a>.'),
            ])}
            <p class="more-link">רוצים ללמוד צעד אחרי צעד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="guide-1.html">המדריך הכתוב</a>.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">התיעוד של קלוד קוד</a>, <a href="https://code.claude.com/docs/en/vs-code" target="_blank" rel="noopener">קלוד קוד ב-VS Code</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">דף המחירים של Anthropic</a>. נבדק ב-18 בדצמבר 2026.</p>""",
    seo_title="Claude Code או Copilot: ההבדל, המחיר ומה לבחור",
    lead="קלוד קוד עובד על משימה לבד, ו-Copilot מציע שורות בתוך עורך הקוד. הנה איפה כל אחד עובד, כמה עולה קלוד קוד, ומה מתאים למי שלא מתכנת.",
    visual=ILL_COP,
    date="18 בדצמבר 2026",
)


ILL_DUET = """<div class="ill ill-dt" aria-hidden="true">
    <div class="dt-phone">
        <small>הבוקר, 7:30</small>
        <div class="dt-msg"><b>דואט</b><p>יש לכם 3 פגישות היום. הכנתי סיכום לכל אחת.</p></div>
        <div class="dt-msg"><b>דואט</b><p>רוצים שאשלח ללקוח את ההצעה המעודכנת?</p><span class="dt-btns"><em>כן</em><em>עוד לא</em></span></div>
    </div>
    <div class="dt-side"><span>מייל</span><span>יומן</span><span>דרייב</span><span>Slack</span></div>
</div>"""

build_article(
    "article-claude-duet.html",
    "קלוד דואט: מה זה, כמה עולה ואיך מתחילים",
    "קלוד דואט הוא סוכן AI אישי של Anthropic שמתחיל לעבוד לפני שמבקשים. מה הוא עושה, כמה עולה, באילו מסלולים הוא זמין, מה הוא לא יעשה ואיך מתחילים.",
    5,
    f"""
            <h2>מה זה קלוד דואט</h2>
            <p>קלוד דואט הוא סוכן AI אישי של Anthropic. כותבים לו הודעות כמו לבן אדם, והוא יכול להתחיל לעבוד גם לפני שביקשתם (<a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet" target="_blank" rel="noopener">מרכז העזרה</a>).</p>
            <p>דמיינו עוזר אישי שמגיע בבוקר, כבר קרא את המיילים והיומן, ומניח לכם על השולחן דף עם מה שחשוב להיום. את הדף הזה דואט שולח כל בוקר. ומה זה בכלל סוכן? <a href="article-what-is-ai-agent.html">מה זה סוכן AI</a>.</p>
            <p class="art-src">דואט הוא אפליקציה נפרדת, לא חלק מהאפליקציה הרגילה של קלוד. הוא משתמש באותו חשבון, אותו זיכרון ואותם סקילים ותוספים.</p>

            <h2>מה קלוד דואט עושה</h2>
            {rows_html([
                ("דף בוקר", "כל בוקר הוא שולח סיכום של מה שמחכה לכם"),
                ("הכנה לפגישות", "לפני פגישה הוא מכין לכם רקע ונקודות"),
                ("עבודה מראש", "הוא מתחיל משימה בלי שביקשתם, ושואל אתכם לפני צעד רגיש"),
                ("עבודה גם כשהטלפון סגור", "הוא רץ על מחשב משלו בענן, ולכן ממשיך אחרי שסוגרים את האפליקציה"),
            ])}
            <p class="more-link">ההבדל בינו לבין קלוד קוד וקלוד Cowork: <a href="article-claude-code-vs-cowork.html">קלוד קוד או Cowork</a>. וקלוד בתוך הדפדפן: <a href="article-claude-chrome-extension.html">תוסף קלוד לכרום</a>.</p>

            <h2>איך סוכן AI אישי כמו דואט עובד</h2>
            {steps([
                ("מחברים אפליקציות", ["אתם בוחרים בעצמכם מה לחבר, ואפשר לנתק בכל רגע."]),
                ("הוא קורא ומתכנן", ["הוא עובר על מה שחיברתם ומחליט מה דחוף."]),
                ("הוא עובד על מחשב משלו", ["יש לו מחשב ודפדפן בענן, לכן הוא יכול להיכנס גם לאתרים שאין להם חיבור מוכן."]),
                ("הוא שואל לפני צעד רגיש", ["שליחת הודעה חשובה או תשלום עוברים אישור שלכם. אפשר לאשר פעם אחת או להגדיר כלל קבוע."]),
            ])}

            <h2>כמה עולה קלוד דואט ובאילו מסלולים</h2>
            <p>אין תשלום נוסף. דואט כלול במסלולים Pro, Max, Ultra ו-Team, והשימוש בו נספר באותה מכסה של המנוי שלכם.</p>
            {table(["מסלול", "דואט"], [
                ["Free", "לא כלול"],
                ["Pro, Max, Ultra", "כלול, בלי תוספת"],
                ["Team", "כלול, אבל הארגון צריך להפעיל אותו"],
                ["Enterprise", "לא זמין לכולם, אפשר לבקש גישה מוקדמת"],
            ])}
            <p>עבודה שדואט מתחיל לבד נספרת במכסה השבועית ולא במכסת 5 השעות. כשהמכסה נגמרת, דף הבוקר וההודעות נעצרים עד האיפוס. איך עובדת המכסה: <a href="article-claude-usage-credits.html">מנוי, מכסה וקרדיטים בקלוד</a>, וכמה עולים המסלולים: <a href="article-claude-code-price.html">מחירי קלוד</a>.</p>
            <p class="art-src">נבדק ב-20 בדצמבר 2026 ב<a href="https://claude.com/product/claude-duet" target="_blank" rel="noopener">דף המוצר</a> וב<a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet" target="_blank" rel="noopener">מרכז העזרה</a> של Anthropic.</p>

            <h2>מה אפשר לחבר לקלוד דואט</h2>
            <p>מרכז העזרה מונה בין השאר Gmail, Google Calendar, Google Drive, Slack, QuickBooks, HubSpot, Docusign ו-Calendly. Anthropic כותבת שיש מעל 15,000 חיבורים ותוספים בשוק של קלוד, ומאתר בלי חיבור דואט יכול להיכנס דרך הדפדפן שלו.</p>

            <h2>מה קלוד דואט לא יעשה</h2>
            {rows_html([
                ("קנייה בלי לשאול", "הוא מבקש אישור לפני כל קנייה, ובכל קנייה משתמש בכרטיס חד-פעמי"),
                ("מסחר בניירות ערך", "אסור, גם אם תאשרו"),
                ("העברת כסף בין חשבונות", "אסור, גם אם תאשרו"),
                ("שיחות טלפון והודעות SMS", "הוא לא מתקשר ולא שולח SMS לאחרים"),
                ("כניסה לחשבון של מישהו אחר", "אסור"),
            ])}
            <p>Anthropic גם מזהירה שהוא עלול לטעות בקריאת שרשור או בהערכה של מה דחוף. לכן הצעדים הרגישים עוברים אצלכם.</p>

            <h2>האם קלוד דואט בעברית וזמין בישראל</h2>
            <p>ישראל נמצאת ברשימת 153 המדינות שבהן דואט זמין. מדינות האיחוד האירופי (EEA), בריטניה ושווייץ עדיין לא ברשימה.</p>
            <p>עברית לא מוזכרת בשום עמוד רשמי של Anthropic, ולכן לא נכתוב שהיא נתמכת. קלוד עצמו כותב ומבין עברית, וזה מפורט כאן: <a href="article-claude-in-hebrew.html">קלוד בעברית</a>. כדאי לנסות שיחה אחת בעברית ולראות.</p>

            <h2>איפה משתמשים בקלוד דואט</h2>
            <p>באפליקציה לאייפון ולאנדרואיד, באפליקציה למק (macOS) ובאתר claude.ai/duet. גרסה ל-Windows או ל-Linux לא נמצאה בדפים הרשמיים.</p>

            <h2>איך מתחילים עם קלוד דואט</h2>
            {steps([
                ("בודקים שיש לכם מנוי", ["צריך Pro, Max, Ultra או Team. ב-Free דואט לא עובד. <a href='article-claude-free.html'>מה כלול בקלוד בחינם</a>."]),
                ("נכנסים", ["מורידים את האפליקציה, או פותחים claude.ai/duet."]),
                ("מחברים אפליקציה אחת", ["מתחילים מיומן או ממייל. את השאר מוסיפים אחר כך."]),
                ("כותבים לו מה חשוב לכם", ["כמו שמסבירים לעוזר חדש. <a href='article-what-is-prompt.html'>איך כותבים בקשה טובה</a>."]),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> אם כבר יש לכם מנוי Pro, מנסים את דואט עם היומן בלבד, בלי תוספת תשלום. אם אין מנוי, לא משלמים בשבילו, ובינתיים מתחילים עם <a href="course.html">הקורס החינמי</a>.</div>

            <h2>קלוד דואט או קלוד רגיל</h2>
            {duo([
                ("קלוד רגיל", "מחכה שתשאלו", "עונה כשאתם כותבים. מתאים לשאלות, כתיבה וניתוח."),
                ("קלוד דואט", "מתחיל לבד", "שולח דף בוקר, מכין לפגישות ושואל לפני צעד רגיש."),
            ])}
            <p class="more-link">מתלבטים בין קלוד לסוכן של מטא? <a href="article-muse-vs-claude.html">מיוז או קלוד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה קלוד דואט?", "סוכן AI אישי של Anthropic. כותבים לו כמו לבן אדם, והוא יכול להתחיל לעבוד לפני שביקשתם."),
                ("כמה עולה קלוד דואט?", "אין תשלום נוסף. הוא כלול ב-Pro, Max, Ultra ו-Team, ונספר במכסה של המנוי."),
                ("האם קלוד דואט בחינם?", "לא. במסלול Free הוא לא כלול."),
                ("איך מפעילים סוכן AI אישי?", "מורידים את דואט או נכנסים ל-claude.ai/duet, מחברים אפליקציה אחת, וכותבים לו מה חשוב לכם."),
                ("האם קלוד דואט עובד בעברית?", "לא נמצא אזכור רשמי לעברית. קלוד עצמו עובד בעברית, ומומלץ לנסות."),
                ("האם קלוד דואט זמין בישראל?", "כן, ישראל ברשימת המדינות שבהן הוא זמין."),
                ("על איזה דגם דואט רץ?", "ברירת המחדל היא Claude Opus 5.5. ב-Max ו-Ultra אפשר לעבור ל-Fable 5.2."),
                ("מה ההבדל בין דואט לסוכן AI רגיל?", "סוכן רגיל מחכה למשימה. דואט שולח דף בוקר ופותח משימות בעצמו, ושואל אתכם לפני צעד רגיש. <a href='article-what-is-ai-agent.html'>עוד על סוכנים</a>."),
            ])}
            <p class="art-src">מקורות: <a href="https://claude.com/product/claude-duet" target="_blank" rel="noopener">דף המוצר</a>, <a href="https://claude.com/resources/articles/claude-duet-waitlist-lifted" target="_blank" rel="noopener">ההודעה מ-10 בדצמבר 2026</a>, <a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet" target="_blank" rel="noopener">מרכז העזרה</a>. נבדק ב-20 בדצמבר 2026.</p>""",
    seo_title="קלוד דואט: מה זה, כמה עולה ואיך מתחילים",
    lead="קלוד דואט הוא סוכן AI אישי של Anthropic. הוא שולח דף בוקר, מכין לפגישות ומתחיל משימות לפני שביקשתם. הוא כלול ב-Pro ומעלה, בלי תוספת תשלום.",
    visual=ILL_DUET,
    date="20 בדצמבר 2026",
)


ILL_CHROME = """<div class="ill ill-ch" aria-hidden="true">
    <div class="ch-win">
        <div class="ch-bar"><i></i><i></i><i></i><span>mail.example.com</span></div>
        <div class="ch-body">
            <div class="ch-page"><b></b><u></u><u></u><u></u><em>שלח</em></div>
            <div class="ch-panel">
                <small>Claude</small>
                <div class="ch-msg"><p>מלא לי את הטופס מהפרטים בגיליון</p></div>
                <div class="ch-msg ch-ans"><p>מילאתי 4 שדות. לשלוח?</p><span class="ch-btns"><em>כן</em><em>עוד לא</em></span></div>
            </div>
        </div>
    </div>
</div>"""

build_article(
    "article-claude-chrome-extension.html",
    "תוסף קלוד לכרום: מה הוא עושה ואיך מתקינים",
    "תוסף קלוד לכרום (Claude in Chrome) פותח את קלוד בחלונית בצד הדפדפן, והוא יכול ללחוץ ולמלא טפסים בשבילכם. איך מתקינים, כמה עולה, אם זה בטוח ומה עושים כשלא מתחבר.",
    5,
    f"""
            <h2>מה זה תוסף קלוד לכרום</h2>
            <p>תוסף הוא תוספת קטנה שמתקינים בדפדפן, כמו אפליקציה בטלפון. התוסף של קלוד נקרא Claude in Chrome, והוא פותח חלונית עם קלוד בצד של כרום. קלוד רואה את הדף שפתוח אצלכם, ויכול ללחוץ על כפתורים, להקליד ולמלא טפסים באתרים שכבר התחברתם אליהם (<a href="https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome" target="_blank" rel="noopener">מרכז העזרה</a>).</p>
            <p>דמיינו עוזר שיושב לידכם ליד המחשב, מחזיק את העכבר שלכם, ואתם רואים כל מה שהוא עושה. אם אתם מכירים את הצ'אט של קלוד, זה אותו קלוד, רק בתוך הדפדפן: <a href="article-what-is-claude.html">מה זה קלוד</a>.</p>

            <h2>מה אפשר לעשות עם התוסף</h2>
            {rows_html([
                ("סיכום והשוואה", "קלוד קורא כמה לשוניות פתוחות ומשווה ביניהן. גוררים לשוניות לקבוצה שלו והוא רואה את כולן"),
                ("העתקת פרטים ומילוי טפסים", "הוא שולף פרטים מדף אחד ומכניס אותם לטופס או למסמך, בלי שתעתיקו אחד אחד"),
                ("עבודה ברקע", "הוא ממשיך במשימה גם כשעוברים ללשונית אחרת, כל עוד כרום פתוח"),
                ("קבצים מוכנים", "הוא יכול להחזיר קובץ Excel, מצגת או דוח, בלי שתעתיקו ותדביקו"),
                ("בדיקת אתר למי שבונה אחד", "הוא קורא שגיאות מהדפדפן ובודק שהדף שבניתם עובד"),
            ])}

            <h2>איך מתקינים את התוסף</h2>
            {steps([
                ("פותחים את גוגל כרום", ["הוראות ההתקנה הרשמיות מדברות על גוגל כרום. במכשירי נייד ובדפדפנים אחרים מרכז העזרה כותב שהוא לא נתמך."]),
                ("מחפשים אותו בחנות של כרום", ["החנות נקראת Chrome Web Store. מחפשים Claude in Chrome, או לוחצים על Add to Chrome בדף <a href='https://claude.com/chrome' target='_blank' rel='noopener'>claude.com/chrome</a>."]),
                ("לוחצים Add to Chrome", ["כרום מוסיף את התוסף ומציג רשימת הרשאות."]),
                ("מתחברים עם חשבון קלוד", ["אותו חשבון שאתם משתמשים בו באתר ובאפליקציה. אין לכם? <a href='article-what-is-claude.html'>איך פותחים חשבון</a>."]),
                ("מצמידים את התוסף", ["לוחצים על סמל חתיכת הפאזל בסרגל של כרום, ואז על סיכת התליה ליד Claude. כך הסמל תמיד בהישג יד."]),
                ("פותחים את החלונית", ["לוחצים על סמל Claude, והחלונית נפתחת בצד ונשארת פתוחה בזמן שגולשים."]),
            ])}

            <h2>הורדת תוסף קלוד לכרום: בחינם או בתשלום</h2>
            <p>דף המוצר של Anthropic כותב שהתוסף זמין בכל המסלולים בתשלום. במסלול החינמי הוא לא כלול.</p>
            {table(["מסלול", "התוסף"], [
                ["Free", "לא כלול"],
                ["Pro, Max, Ultra", "כלול"],
                ["Team", "כלול, והמנהל של הארגון יכול להגביל באילו אתרים הוא עובד"],
                ["Enterprise", "כלול, אבל בעל החשבון בארגון צריך להפעיל אותו"],
            ])}
            <p>מה כלול בחינם: <a href="article-claude-free.html">קלוד בחינם</a>. כמה עולה מסלול: <a href="article-claude-usage-credits.html">מנוי וקרדיטים בקלוד</a>.</p>

            <h2>האם התוסף בטוח</h2>
            <p>Anthropic עצמה כותבת שהוא "עדיין מסוכן", גם עם מערכות הגנה. הסיכון הראשי נקרא prompt injection: אתר יכול להחביא בתוך הדף הוראות לקלוד, כמו פתק שמישהו הדביק על דלת. קלוד עלול לקרוא את הפתק ולציית.</p>
            {rows_html([
                ("מה Anthropic ממליצה לא לעשות", "בנקים, ניהול סיסמאות, מידע רפואי ומה שקשור להתחברויות"),
                ("על מה קלוד שואל", "הוא עוצר ומחכה לאישור שלכם לפני קנייה, פעולה כספית וכל דבר שאי אפשר לבטל"),
                ("מצב אישור אוטומטי", "קלוד בודק כל פעולה לפני שהוא מבצע אותה, ועוצר כשצריך אתכם. זו ברירת המחדל בחלונית"),
                ("מצב הרשאות (Permissions Mode)", "אתם מאשרים אתר אחרי אתר"),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים במצב הרשאות, על אתרים מוכרים ועל משימות שאפשר לראות איך הן מסתיימות.</div>

            <h2>תוסף קלוד קוד לכרום</h2>
            <p>יש גם חיבור בין התוסף לקלוד קוד, הכלי של קלוד לבניית אתרים ותוכנות. קלוד קוד בונה את האתר, והתוסף פותח אותו בדפדפן, לוחץ, בודק ומדווח על שגיאות. מה זה קלוד קוד: <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.</p>
            {steps([
                ("מתקינים את התוסף", ["צריך גרסה 1.0.36 ומעלה."]),
                ("מפעילים את קלוד קוד עם הכרום", ["כותבים בחלון שבו קלוד קוד רץ: claude --chrome"]),
                ("מבקשים ממנו לבדוק משהו", ["למשל לפתוח את האתר שבניתם ולנסות למלא את טופס ההתחברות."]),
            ])}
            <p>צריך מנוי ישיר של Anthropic. <a href="course.html">הקורס החינמי של קלוד קוד</a> מתחיל מההתחלה.</p>

            <h2>קלוד קוד לא מזהה את התוסף</h2>
            <p>התיעוד הרשמי מציע לעבור על זה לפי הסדר:</p>
            {rows_html([
                ("בדיקה שהוא מותקן", "פותחים בכרום את הכתובת chrome://extensions ובודקים שהתוסף מופיע ומופעל"),
                ("חיבור מחדש", "כותבים בקלוד קוד /chrome ובוחרים באפשרות לחבר מחדש (Reconnect extension)"),
                ("הפעלה מחדש", "סוגרים ופותחים את כרום ואת קלוד קוד"),
            ])}
            <p>תקלות אחרות בקלוד קוד: <a href="article-claude-code-not-working.html">קלוד קוד לא עובד</a>.</p>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם הוא עובד ב-Windows?", "כן. התיעוד של קלוד קוד מתאר את החיבור ב-Windows, ב-macOS וב-Linux."),
                ("האם אפשר להשתמש בסקילים בתוסף?", "כן. סקילים, תוספים וחיבורים שהגדרתם זמינים בחלונית. מה זה סקיל: <a href='article-claude-skills.html'>10 סקילים לקלוד</a>."),
            ])}
            <p class="art-src">מקורות: <a href="https://claude.com/chrome" target="_blank" rel="noopener">דף המוצר</a>, <a href="https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome" target="_blank" rel="noopener">מרכז העזרה</a>, <a href="https://code.claude.com/docs/en/chrome" target="_blank" rel="noopener">תיעוד קלוד קוד</a>. נבדק ב-30 בדצמבר 2026.</p>""",
    seo_title="תוסף קלוד לכרום: מה הוא עושה ואיך מתקינים",
    lead="תוסף קלוד לכרום פותח את קלוד בחלונית בצד הדפדפן. הוא קורא את הדף שפתוח, ויכול ללחוץ ולמלא טפסים בשבילכם. צריך מנוי בתשלום, ובמסלול החינמי הוא לא כלול.",
    visual=ILL_CHROME,
    date="30 בדצמבר 2026",
)


ILL_QW = """<div class="ill ill-qw" aria-hidden="true">
    <div class="qw-doc">
        <small>מייל חדש</small>
        <p>היי דנה, הפגישה ביום חמישי מתאימה לי<span class="qw-cur"></span></p>
        <div class="qw-bar"><span class="qw-wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span><em>מקשיב...</em></div>
    </div>
    <div class="qw-keys">
        <span class="qw-key qw-on"><b>⌘</b>Command ימני</span>
        <span class="qw-plus">מחזיקים ומדברים</span>
    </div>
</div>"""

build_article(
    "article-claude-quick-write.html",
    "Claude Quick Write: הקלדה קולית בכל מקום במחשב",
    "Quick write הוא כלי באפליקציית קלוד למחשב: מחזיקים מקש, מדברים, והטקסט נכתב איפה שהסמן עומד, בכל תוכנה. איך מפעילים, אילו מקשים, האם זה עובד בעברית ומה עם פרטיות.",
    4,
    f"""
            <h2>מה זה Quick Write</h2>
            <p>Quick write הוא כלי הקלדה קולית באפליקציית קלוד למחשב. מחזיקים מקש אחד, מדברים, והמילים נכתבות איפה שהסמן עומד: במייל, בוואטסאפ למחשב, בוורד או בתיבת חיפוש (<a href="https://support.claude.com/en/articles/18981055" target="_blank" rel="noopener">מרכז העזרה</a>).</p>
            <p>דמיינו מזכיר שיושב לידכם ומקליד כל מה שאתם אומרים, ולפעמים גם מנסח בשבילכם. הוא יצא בגרסת ניסיון (בטא) ב-17 בדצמבר 2026.</p>
            <p>הוא גם מנקה את הדיבור: אם התבלבלתם ותיקנתם את עצמכם באמצע משפט, נכתב רק המשפט הנכון.</p>

            <h2>מה צריך כדי להשתמש בו</h2>
            {table(["מה", "מה צריך"], [
                ["מסלול", "Free, Pro, Max או Ultra (חשבון פרטי). ב-Team וב-Enterprise לא מופיע"],
                ["מחשב", "Mac עם macOS 14 ומעלה, Windows, או Linux עם X11"],
                ["אפליקציה", "אפליקציית קלוד למחשב, גרסה 19.28495.0 ומעלה"],
                ["אינטרנט", "חובה. בלי חיבור זה לא עובד"],
            ])}
            <p>כן, גם במסלול החינמי. מה עוד כלול בו: <a href="article-claude-free.html">קלוד בחינם</a>. עוד לא התקנתם את האפליקציה? <a href="article-download-claude-desktop.html">הורדת קלוד למחשב</a>.</p>

            <h2>איך מפעילים את Quick Write</h2>
            {steps([
                ("פותחים את ההגדרות", ["באפליקציית קלוד למחשב לוחצים על השם שלכם ואז Settings. אפשר גם לכתוב quick בחיפוש של ההגדרות."]),
                ("נכנסים ל-Desktop app", ["שם יש מקטע בשם Quick write."]),
                ("מדליקים את Dictate anywhere", ["זה המתג שאומר 'הקלדה בכל מקום'. קוראים את ההודעה על מה נשלח ולוחצים Got it."]),
                ("במק: מאשרים שתי הרשאות", ["Accessibility (גישה לכתוב בתוכנות אחרות) ו-Microphone (מיקרופון). המק שואל לבד."]),
            ])}

            <h2>שלושת המקשים</h2>
            <p>יש שלוש דרכים לעבוד. כל אחת עם מקש משלה:</p>
            {rows_html([
                ("הקלדה: מה שאומרים נכתב", "במק מחזיקים Command ימני. ב-Windows מחזיקים Ctrl ימני"),
                ("בקשה בקול: קלוד כותב בשבילכם", "במק Command ימני + Option ימני. ב-Windows Ctrl ימני + Shift ימני"),
                ("בקשה בכתב", "במק מחזיקים Option ימני. ב-Windows מחזיקים Alt ימני"),
            ])}
            <p>Esc מבטל. ההקלטה נעצרת לבד אחרי שתי דקות. את המקשים אפשר לשנות באותו מקטע בהגדרות.</p>

            <h2>דוגמאות</h2>
            {rows_html([
                ("הקלדה רגילה", "מחזיקים Command ימני בתוך מייל ואומרים 'היי דנה, יום חמישי מתאים לי'. המשפט נכתב במייל"),
                ("בקשה בקול", "עומדים בתשובה למייל, לוחצים על שני המקשים ואומרים 'תענה לה שחמישי מתאים ותשאל באיזו שעה'. קלוד כותב תשובה שלמה"),
                ("פרומפט ארוך", "אומרים לקלוד במילים שלכם מה אתם רוצים, והוא כותב פרומפט מסודר בתיבה של כלי אחר. <a href='article-what-is-prompt.html'>מה זה פרומפט</a>"),
                ("תיקון טקסט", "מסמנים פסקה, מבקשים 'תקצר את זה', והוא מחליף אותה"),
            ])}

            <h2>האם זה עובד בעברית</h2>
            <p>כן. בדקנו הקלדה בעברית והיא נכתבה נכון, כולל מילים באנגלית באמצע המשפט. בדפים הרשמיים של Anthropic עברית עוד לא מופיעה ברשימה.</p>
            <p>מומלץ לנסות משפט אחד. אם מילה מסוימת יוצאת לא נכון (שם של מוצר, שם של לקוח), מוסיפים אותה ב-Words to recognize, רשימת מילים שקלוד ילמד לזהות. ועל עברית בקלוד בכלל: <a href="article-claude-in-hebrew.html">קלוד בעברית</a>.</p>

            <h2>איפה Quick Write לא עובד</h2>
            {rows_html([
                ("טרמינל", "לא כותב שם"),
                ("שדות סיסמה ומנהלי סיסמאות", "לא כותב ולא קורא"),
                ("תוכנות שחסמתם", "יש רשימה בהגדרות של תוכנות שבהן הוא לא יכתוב אף פעם"),
                ("Google Docs", "כדי לשנות טקסט, מדביקים אותו בתיבת הבקשה"),
                ("עורכי קוד", "טקסט של כמה שורות מגיע עם כפתור העתקה במקום להיכתב"),
            ])}

            <h2>פרטיות: מה נשמר ומה נשלח</h2>
            {rows_html([
                ("ההקלטה", "לא נשמרת"),
                ("מה שאתם מקלידים כרגיל", "קלוד בודק רק איזה מקש נלחץ, לא שומר את מה שכתבתם"),
                ("מסך", "לא מצלם את המסך. אם צריך לקרוא טקסט מהחלון, הוא שואל קודם"),
                ("אימון", "לא משמש לאימון הדגם, חוץ מבדיקות בטיחות"),
                ("מכסה", "הבקשות לא מופיעות בהיסטוריית השיחות, אבל נספרות במכסה. <a href='article-claude-usage-credits.html'>איך עובדת המכסה</a>"),
            ])}
            <p>את מה שנשמר רואים ומוחקים ב-Settings, Privacy, Your data, Quick write, Manage.</p>

            <h2>Quick Write או Quick Entry</h2>
            {duo([
                ("Quick entry", "פותח שיחה", "חלון קטן של קלוד שקופץ מכל מקום במק. שואלים ומקבלים תשובה בחלון."),
                ("Quick write", "כותב אצלכם", "הטקסט נכתב בתוך התוכנה שבה אתם עובדים, איפה שהסמן."),
            ])}
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מדליקים את Quick write ומתחילים רק מהמקש הראשון, הקלדה רגילה. אחרי יום-יומיים מוסיפים את הבקשה בקול.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה Claude Quick Write?", "כלי הקלדה קולית באפליקציית קלוד למחשב. מחזיקים מקש, מדברים, והטקסט נכתב איפה שהסמן עומד."),
                ("איך עושים הקלדה קולית בעברית במחשב עם קלוד?", "מדליקים את Dictate anywhere ב-Settings, Desktop app, Quick write, ואז מחזיקים Command ימני (במק) או Ctrl ימני (ב-Windows) ומדברים."),
                ("האם Quick Write בחינם?", "כן. הוא זמין גם במסלול Free, וגם ב-Pro, Max ו-Ultra."),
                ("האם זה עובד ב-Windows?", "כן. גם במק (macOS 14 ומעלה) ובלינוקס עם X11."),
                ("למה לא קורה כלום כשאני מחזיק את המקש?", "מחזיקים קצת יותר זמן בלי מקשים אחרים, ובודקים ש-Dictate anywhere דלוק, שיש הרשאת מיקרופון ושיש אינטרנט."),
                ("האם קלוד מקליט אותי כל הזמן?", "לא. האודיו נשלח רק כשמחזיקים את המקש, והוא לא נשמר."),
            ])}
            <p class="more-link">רוצים ללמוד לעבוד עם קלוד מההתחלה? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/18981055" target="_blank" rel="noopener">מרכז העזרה של Anthropic</a>, <a href="https://claude.com/changelog/dictate-with-quick-write" target="_blank" rel="noopener">הודעת ההשקה מ-17 בדצמבר 2026</a>. נבדק ב-20 בדצמבר 2026.</p>""",
    seo_title="Claude Quick Write: הקלדה קולית בעברית בכל מקום במחשב",
    lead="מחזיקים מקש אחד, מדברים, והטקסט נכתב בכל תוכנה במחשב. הנה איך מפעילים את Quick write, אילו מקשים לוחצים ומה קורה עם עברית ופרטיות.",
    visual=ILL_QW,
    date="20 בדצמבר 2026",
)


def build_soon():
    """עמוד "בשיפוצים": מוגש במקום עמודי הקורס עד שהקורס חוזר. ממורכז, בלי איורים."""
    import home_mint
    body = f'''    <div class="wrap full">
        <section class="c-hero a-hero">
        {header("course.html")}
        </section>
    </div>
    <main class="soon">
        <h1 class="soon-big"><span class="grad">בשיפוצים</span></h1>
        <p class="soon-sub">משפצים את הקורס כדי שיהיה עוד יותר קל ללמוד.<br>וכמו תמיד: הוא נשאר בחינם.</p>
        <div class="btns"><a href="articles.html" class="btn">בינתיים, למאמרים <span class="arr">‹</span></a><a href="index.html" class="btn-2">לדף הבית</a></div>
    </main>
    <style>
        .soon {{ min-height: 62vh; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 18px; padding: 40px 16px 80px; }}
        .soon-big {{ font-size: clamp(72px, 16vw, 200px); line-height: .95; margin: 0; font-weight: 700; letter-spacing: -.02em; }}
        .soon-sub {{ font-size: clamp(18px, 2.4vw, 22px); color: var(--neutral-500, #6b7280); margin: 0; }}
        .soon .btns {{ justify-content: center; margin-top: 8px; }}
    </style>
{home_mint.footer(CHAPTERS, ARTICLES, READY)}'''
    (SITE / "soon.html").write_text(page("הקורס בשיפוצים – תכף חוזרים | Free AI", "משפצים את הקורס ותכף חוזרים. הקורס נשאר בחינם.", body, css="home.css"))
    print("soon.html done")


ILL_IMG = """<div class="ill ill-im" aria-hidden="true">
    <div class="im-ask"><small>הבקשה</small><span>"תצייר לי תמונה של חתול"</span></div>
    <div class="im-pair">
        <div class="im-box im-no"><b>יוצר תמונה</b><div class="im-pic"></div><em>לא</em></div>
        <div class="im-box im-yes"><b>מבין תמונה</b><div class="im-pic"></div><em>כן</em></div>
    </div>
    <div class="vb-fix im-do"><span>את התמונה עצמה מייצר כלי אחר</span><b>קלוד עוזר סביבה ✓</b></div>
</div>"""

build_article(
    "article-can-claude-create-images.html",
    "האם קלוד יכול ליצור תמונות וסרטונים? מה כן ומה לא",
    "קלוד לא יוצר ולא עורך תמונות, והוא לא מכין סרטונים מתיאור. מה הוא כן עושה עם תמונות, מה אפשר לקבל ממנו במקום (עיצובים, שקופיות, אנימציה), ואיך מקבלים תמונה בכל זאת.",
    4,
    f"""
            <h2>האם קלוד יכול ליצור תמונות</h2>
            <p>לא. קלוד קורא תמונות ומבין אותן, אבל לא מייצר תמונה חדשה. כך Anthropic עונה על זה בתיעוד הרשמי: קלוד הוא מודל שמבין תמונות בלבד, והוא לא יוצר, לא עורך ולא משנה אותן (<a href="https://platform.claude.com/docs/en/build-with-claude/vision" target="_blank" rel="noopener">התיעוד</a>).</p>
            <p>דמיינו מבקר אמנות מעולה. הוא מסתכל על ציור ויכול לספר לכם מה יש בו, מה חסר ואיך לשפר אותו. אבל הוא לא מחזיק מכחול. אם תבקשו ממנו "תצייר לי חתול", הוא יסביר לכם מה אפשר לעשות במקום.</p>

            <h2>האם קלוד יודע ליצור סרטונים</h2>
            <p>גם לא. קלוד לא מכין סרטון מתיאור כמו "סרטון של חוף בשקיעה". מה שכן קיים הוא Claude Motion: כלי שמזיז דברים שכבר יש לכם, כמו גרפים, טקסט, צורות ותמונות, ואתם משנים בו כל מילה, מספר או תזמון.</p>
            <p>Motion זמין היום רק ב-Team וב-Enterprise (<a href="https://claude.com/changelog" target="_blank" rel="noopener">יומן השינויים</a>). במסלולים האישיים הוא לא כלול.</p>

            <h2>מה קלוד כן עושה עם תמונות</h2>
            {rows_html([
                ("מתאר מה יש בתמונה", "מעלים תמונה והוא מספר מה רואים בה"),
                ("קורא טקסט מתמונה", "צילום של קבלה, שלט או מסמך הופך לטקסט שאפשר להעתיק"),
                ("מבין גרפים וטבלאות", "שולחים צילום מסך של גרף והוא מסביר מה הוא אומר"),
                ("נותן משוב", "על עיצוב, על דף נחיתה או על ציור: מה עובד ומה כדאי לשנות"),
            ])}
            <p>הוא מקבל קבצי JPEG, PNG, GIF ו-WebP. תמונה מונפשת (GIF שזז) נקראת רק בפריים הראשון, וב-claude.ai כל תמונה יכולה להיות עד 10 מגה. מי שרוצה לדעת איך מתחילים: <a href="article-what-is-claude.html">מה זה קלוד</a>.</p>

            <h2>קלוד עריכת תמונות: אפשר?</h2>
            <p>לא. הוא לא מסיר רקע, לא מבהיר פנים ולא מוחק אדם מהצילום. גם זה כתוב במפורש: הוא לא עורך ולא משנה תמונות. הוא כן יכול להגיד לכם מה לתקן ולכתוב לכם את ההוראה לכלי עריכה אחר.</p>

            <h2>מה מקבלים מקלוד במקום תמונה</h2>
            <p>לא הכל תמונה. הרבה ממה שאנשים מחפשים כשהם כותבים "תמונה" הוא בעצם עיצוב, ואת זה קלוד עושה.</p>
            {table(["מה רוצים", "מה עושים", "באיזה מסלול"], [
                ["תמונה של חתול, נוף או אדם", "קלוד לא יוצר. צריך כלי תמונות נפרד", "-"],
                ["דף, שקופיות או עיצוב", "מבקשים מקלוד. <a href='article-what-is-claude-design.html'>Claude Design</a> בונה אותם", "גם Free"],
                ["גרף, תרשים או דף קטן שרואים מיד", "Artifacts: קלוד בונה והתוצאה מופיעה לצד השיחה", "גם Free"],
                ["אנימציה לגרף או לטקסט", "Claude Motion", "Team ו-Enterprise"],
                ["אתר שלם עם תמונות", "<a href='article-build-website-with-ai.html'>בונים אתר עם קלוד קוד</a>, ואת התמונות מביאים מבחוץ", "מנוי בתשלום"],
            ])}
            <p class="art-src">מה כלול בכל מסלול: <a href="https://claude.com/pricing" target="_blank" rel="noopener">עמוד המחירים</a>. אצלנו: <a href="article-claude-free.html">מה כלול בקלוד בחינם</a>.</p>

            <h2>איך מקבלים תמונה בכל זאת</h2>
            {steps([
                ("מבקשים מקלוד לנסח את הבקשה", ["כותבים לו מה אתם צריכים, והוא מחזיר תיאור מדויק: מה בתמונה, באיזה סגנון, באילו צבעים. <a href='article-what-is-prompt.html'>איך כותבים בקשה טובה</a>."]),
                ("מדביקים את התיאור בכלי שיוצר תמונות", ["זה כלי אחר, לא קלוד. הוא מחזיר את התמונה."]),
                ("מחזירים את התמונה לקלוד", ["הוא מסתכל עליה ואומר מה לתקן בתיאור, ואז מנסים שוב."]),
            ])}
            <p>יש גם דרך לחבר כלי כזה ישירות אל קלוד, ואז התמונה חוזרת אליו בתוך השיחה. כך עובד חיבור כזה: <a href="article-what-is-mcp.html">מה זה MCP</a>. Anthropic הודיעה ב-18 בדצמבר 2026 שקלוד רואה עכשיו את התמונה עצמה כשכלי מחובר מחזיר אחת, ולא רק שורת טקסט עליה. זה עדיין בבטא ב-API.</p>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> לעיצובים, שקופיות וגרפים משתמשים בקלוד. לתמונה של משהו אמיתי או דמיוני משתמשים בכלי תמונות נפרד, וקלוד עוזר לכתוב לו את הבקשה. רוצים ללמוד לעבוד עם קלוד מההתחלה? <a href="course.html">הקורס החינמי</a>.</div>

            <h2>קלוד או כלי תמונות</h2>
            {duo([
                ("קלוד", "מבין ומסביר", "קורא תמונות, כותב תיאורים, נותן משוב ובונה עיצובים ושקופיות."),
                ("כלי תמונות נפרד", "מצייר", "מייצר תמונה חדשה מתיאור. את התיאור כדאי לכתוב עם קלוד."),
            ])}

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם קלוד יכול ליצור תמונות?", "לא. Anthropic כותבת שקלוד מבין תמונות בלבד: הוא לא יוצר, לא עורך ולא משנה אותן."),
                ("האם קלוד יודע לייצר תמונות?", "לא. הוא יודע לתאר תמונה, לקרוא ממנה טקסט ולכתוב לכם בקשה לכלי שיוצר תמונות."),
                ("קלוד עריכת תמונות: אפשר?", "לא. הוא לא עורך תמונות. הוא כן יכול להגיד מה לתקן."),
                ("האם קלוד יכול ליצור סרטונים?", "לא מתיאור. קיים Claude Motion שמזיז גרפים, טקסט וצורות, אבל הוא ב-Team וב-Enterprise בלבד."),
                ("האם קלוד יודע לערוך סרטונים?", "לא מצאנו בדפים הרשמיים של Anthropic עריכת סרטון. הוא כן מבין תמונות, וב-GIF מונפש קורא רק את הפריים הראשון."),
                ("מה אפשר להעלות לקלוד?", "תמונות JPEG, PNG, GIF ו-WebP. ב-claude.ai עד 10 מגה לתמונה."),
                ("האם יש משהו שדומה ליצירת תמונות בקלוד?", "יש עיצובים: Claude Design בונה דפים ושקופיות, ו-Artifacts מציגים גרפים ודפים קטנים ליד השיחה. שניהם גם ב-Free. <a href='article-what-is-claude-design.html'>עוד על Claude Design</a>."),
                ("איך מקבלים תמונה מקלוד?", "אי אפשר. כותבים איתו תיאור, ומדביקים אותו בכלי שיוצר תמונות."),
            ])}
            <p class="art-src">מקורות: <a href="https://platform.claude.com/docs/en/build-with-claude/vision" target="_blank" rel="noopener">תיעוד ראייה של Anthropic</a>, <a href="https://claude.com/changelog" target="_blank" rel="noopener">יומן השינויים</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">עמוד המחירים</a>. נבדק ב-21 בדצמבר 2026.</p>""",
    seo_title="האם קלוד יכול ליצור תמונות וסרטונים? מה כן ומה לא",
    lead="קלוד לא יוצר תמונות ולא עורך אותן, והוא לא מכין סרטונים מתיאור. הוא כן קורא תמונות, בונה עיצובים ושקופיות, והוא עוזר לכתוב בקשה לכלי תמונות.",
    visual=ILL_IMG,
    date="21 בדצמבר 2026",
)


ILL_BZ = """<div class="ill ill-bz" aria-hidden="true">
    <div class="bz-list">
        <span><b>חשבונית</b>ממתינה 12 ימים</span>
        <span><b>ליד חדש</b>שאל על מחיר</span>
        <span><b>סוף חודש</b>דוח לרואה החשבון</span>
    </div>
    <div class="bz-go"><i></i>סוכן AI מכין<i></i></div>
    <div class="bz-ok">
        <small>טיוטה מוכנה</small>
        <p>תזכורת תשלום ל-3 לקוחות</p>
        <span class="bz-btns"><em>אישור</em><em>שינוי</em></span>
    </div>
</div>"""

ILL_AU = """<div class="ill ill-bz ill-au" aria-hidden="true">
    <div class="bz-list">
        <span><b>כל יום ב-8:00</b>סיכום המיילים של אתמול</span>
        <span><b>כל יום שני</b>דוח שבועי מהגיליון</span>
        <span><b>1 לחודש</b>חשבוניות שלא שולמו</span>
    </div>
    <div class="bz-go"><i></i>קלוד מריץ לבד<i></i></div>
    <div class="bz-ok">
        <small>היום, 8:00</small>
        <p>הסיכום מוכן: 4 מיילים דחופים, 2 פגישות</p>
        <span class="bz-btns"><em>נפתח</em></span>
    </div>
</div>"""

build_article(
    "article-ai-agent-for-business.html",
    "סוכן AI לעסק: מה הוא עושה, כמה עולה ואיך מתחילים",
    "סוכן AI לעסק הוא עוזר שמטפל בחשבוניות, בלקוחות ובדוחות, ושואל אתכם לפני שהוא שולח או משלם. מה Anthropic מציעה לעסקים קטנים, מה אפשר לחבר, כמה זה עולה ואיך מתחילים.",
    5,
    f"""
            <h2>מה זה סוכן AI לעסק</h2>
            <p>סוכן AI לעסק הוא עוזר דיגיטלי שמבצע עבודה משרדית במקום שתעשו אותה ידנית: רודף אחרי חשבונית שלא שולמה, עונה לליד חדש, מכין דוח לסוף חודש. את ההחלטה האחרונה אתם מקבלים.</p>
            <p>דמיינו עובד חדש שעובר על המייל והחשבונות, מכין הכול על שולחן, ומחכה שתחתמו. ומה זה בכלל סוכן? <a href="article-what-is-ai-agent.html">מה זה סוכן AI</a>.</p>
            <p>Anthropic הוציאה לזה חבילה מוכנה ב-13 במאי 2026, בשם Claude for Small Business. היא רצה בתוך Cowork, האפליקציה של קלוד שעובדת על קבצים וכלים שבחרתם (<a href="https://www.anthropic.com/news/claude-for-small-business" target="_blank" rel="noopener">ההודעה של Anthropic</a>).</p>

            <h2>מה סוכן AI יכול לעשות בעסק קטן</h2>
            <p>Anthropic מציגה 15 תהליכי עבודה מוכנים, בכספים, תפעול, מכירות, שיווק, משאבי אנוש ושירות לקוחות. הנה כמה מהם:</p>
            {rows_html([
                ("רדיפה אחרי חשבוניות", "מדרג מי באיחור ומכין תזכורות לאישור שלכם"),
                ("סגירת חודש", "משווה בין החשבונות, מסמן אי-התאמות ומכין דוח רווח והפסד בשפה פשוטה"),
                ("דוח שבועי", "סיכום של העסק שמגיע לסלאק כל יום שני בבוקר"),
                ("לידים", "עונה לפנייה חדשה ומציע מועדים לפגישה"),
                ("שיווק", "לוח פרסומים לשבועיים וחומרים גרפיים"),
                ("הצעת מחיר", "בונה אותה מהודעה קולית ומתמונות"),
            ])}
            <p class="art-src">הרשימה מהודעת ההשקה ומדף הפתרונות של Anthropic. הם מדגישים שהתשלום של המשכורות מוכן להגשה שלכם, והסוכן לא מגיש כלום בעצמו.</p>

            <h2>איך סוכן AI לעסקים קטנים עובד</h2>
            {steps([
                ("מפעילים את החבילה", ["בתוך Cowork מפעילים את Claude for Small Business. זו התקנה בלחיצה."]),
                ("מחברים את הכלים", ["מחברים את התוכנות שכבר יש לכם, למשל תוכנת הנהלת חשבונות או מערכת לקוחות."]),
                ("בוחרים משימה", ["למשל סגירת חודש או רדיפה אחרי חשבוניות."]),
                ("מאשרים", ["הסוכן מראה תוכנית לפני שהוא פועל. שום דבר לא נשלח, לא מתפרסם ולא משולם בלי אישור שלכם."]),
                ("מפעילים בלוח זמנים", ["אחרי שהאמנתם בתהליך, קובעים מתי הוא רץ: כל יום שני, בסוף חודש, או כשנכנס ליד חדש."]),
            ])}
            <p class="more-link">איך כותבים לסוכן בקשה ברורה: <a href="article-what-is-prompt.html">פרומפט: מה זה ואיך כותבים</a>.</p>

            <h2>מה אפשר לחבר לסוכן AI של עסק</h2>
            <p>ב-Anthropic מונים בהשקה את QuickBooks, PayPal, HubSpot, Canva, Docusign, Google Workspace ו-Microsoft 365. בדף הפתרונות מופיעים גם Shopify, Stripe, Gusto, Xero, Slack ו-Zapier, ועוד כ-25 חיבורים.</p>
            <p>אם תוכנה שלכם לא ברשימה, אפשר לעבוד גם מגיליון או ממייל שהעברתם לקלוד. החיבורים עצמם עובדים בשיטה שנקראת MCP: <a href="article-what-is-mcp.html">מה זה MCP</a>.</p>
            <p class="art-src">נבדק ב-21 בדצמבר 2026 ב<a href="https://www.anthropic.com/news/claude-for-small-business" target="_blank" rel="noopener">הודעת ההשקה</a> וב<a href="https://claude.com/solutions/small-business" target="_blank" rel="noopener">דף הפתרונות לעסקים קטנים</a>.</p>

            <h2>כמה עולה סוכן AI לעסק</h2>
            <p>על החבילה עצמה אין מחיר בנפרד בדפים של Anthropic. היא רצה בתוך Cowork, ו-Cowork זמין רק במנויים בתשלום. דף הפתרונות כותב: Pro לאדם אחד, Team לעסק עם יותר מאדם אחד, שניהם חודש אחרי חודש.</p>
            {table(["מצב", "איזה מסלול"], [
                ["עסק של אדם אחד", "Pro"],
                ["עסק עם כמה אנשים", "Team"],
                ["רק רוצים לנסות שיחה", "Free, אבל בלי Cowork"],
            ])}
            <p>הסכום המדויק נמצא בדף המחירים של Anthropic ומשתנה, ולכן לא נכתוב אותו כאן: <a href="https://claude.com/pricing" target="_blank" rel="noopener">claude.com/pricing</a>. איך המכסה נגמרת: <a href="article-claude-usage-credits.html">מנוי, מכסה וקרדיטים</a>, ומחירי קלוד בעברית: <a href="article-claude-code-price.html">כמה עולה קלוד</a>.</p>

            <h2>מה הסוכן לא יעשה בלי אישור</h2>
            {rows_html([
                ("לשלוח מייל ללקוח", "הוא מכין טיוטה, ואתם לוחצים אישור"),
                ("לשלם", "שום תשלום לא יוצא בלי שאתם מאשרים"),
                ("להגיש משכורות", "הוא מכין, ואתם מגישים"),
                ("לראות מה שאין לכם", "הוא רואה רק מה שהחשבון שחיברתם רואה"),
            ])}
            <p>אתם בוחרים כמה פעמים הוא שואל. מי שרוצה שליטה מלאה משאיר אישור לכל צעד. רק כשאתם סומכים על תהליך, מעבירים אותו לריצה אוטומטית.</p>

            <h2>האם סוכן AI לעסק עובד בעברית ובישראל</h2>
            <p>בדפים של Anthropic לא כתוב באילו מדינות החבילה זמינה, ולא באילו שפות. ההשקה והסדנאות שלה היו בערים בארצות הברית. לכן אי אפשר להבטיח לכם שהיא פועלת לעסק ישראלי.</p>
            <p>קלוד עצמו כותב ומבין עברית: <a href="article-claude-in-hebrew.html">קלוד בעברית</a>. כדאי להתחיל מניסוי קטן, על משימה אחת, לפני שמחברים את כל העסק.</p>

            <h2>צ'אטבוט או סוכן AI לעסק</h2>
            {duo([
                ("צ'אטבוט", "עונה", "מחכה לשאלה ועונה עליה. לא נוגע בחשבוניות ולא פותח משימות."),
                ("סוכן AI", "עובד", "מחובר לכלים שלכם, מתכנן, מכין עבודה ומחכה לאישור."),
            ])}
            <p class="more-link">סוכן אישי שמתחיל לעבוד גם לפני שמבקשים: <a href="article-claude-duet.html">קלוד דואט</a>. וההבדל בין הכלים של קלוד: <a href="article-claude-code-vs-cowork.html">קלוד קוד או Cowork</a>.</p>

            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים בתהליך אחד שמעצבן אתכם כל חודש, למשל רדיפה אחרי חשבוניות, ומשאירים אישור לכל צעד. רק אחרי חודש בלי הפתעות מפעילים אותו לבד. ומי שרוצה ללמוד איך לבנות כלים כאלה בעצמו: <a href="course.html">הקורס החינמי</a>.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה סוכן AI לעסק?", "עוזר דיגיטלי שמבצע עבודה משרדית בעסק, כמו חשבוניות, לידים ודוחות, ומחכה לאישור שלכם לפני שהוא שולח או משלם."),
                ("סוכן AI לעסקים קטנים: מה יש היום?", "Anthropic הוציאה ב-13 במאי 2026 את Claude for Small Business, חבילה של חיבורים ו-15 תהליכי עבודה מוכנים שרצה בתוך Cowork."),
                ("כמה עולה סוכן AI לעסק?", "אין מחיר נפרד לחבילה. צריך מנוי בתשלום: Pro לאדם אחד או Team לכמה אנשים. המחיר המעודכן בדף המחירים של Anthropic."),
                ("איך מתחילים עם סוכן AI בעסק?", "מפעילים את החבילה ב-Cowork, מחברים תוכנה אחת, בוחרים משימה אחת ומאשרים את התוכנית שהסוכן מציג."),
                ("האם סוכן AI יכול לשלם או לשלוח מיילים בלי אישור?", "לא כשהוא במצב אישור. כל תהליך מתחיל כך, ואתם מחליטים מתי להעביר אותו לריצה אוטומטית."),
                ("אפשר להשתמש בו בעברית?", "קלוד כותב ומבין עברית, אבל Anthropic לא כותבת באילו שפות ומדינות החבילה זמינה. כדאי לנסות משימה אחת."),
                ("מה ההבדל בין סוכן AI לצ'אטבוט?", "צ'אטבוט עונה על שאלות. סוכן מחובר לכלים, מכין עבודה ומחכה לאישור. <a href='article-what-is-ai-agent.html'>עוד על סוכנים</a>."),
                ("אפשר לבנות סוכן לעסק בלי לתכנת?", "כן, בעזרת קלוד קוד ובקשות בעברית. <a href='course.html'>הקורס החינמי</a> מסביר איך."),
            ])}
            <p class="art-src">מקורות: <a href="https://www.anthropic.com/news/claude-for-small-business" target="_blank" rel="noopener">Introducing Claude for Small Business</a> (13 במאי 2026), <a href="https://claude.com/solutions/small-business" target="_blank" rel="noopener">Claude for Small Business</a>. נבדק ב-21 בדצמבר 2026.</p>""",
    seo_title="סוכן AI לעסק: מה הוא עושה, כמה עולה ואיך מתחילים",
    lead="סוכן AI לעסק מטפל בחשבוניות, בלקוחות ובדוחות, ומחכה לאישור שלכם לפני שהוא שולח או משלם. הנה מה ש-Anthropic מציעה לעסקים קטנים, מה אפשר לחבר וכמה זה עולה.",
    visual=ILL_BZ,
    date="21 בדצמבר 2026",
)


build_article(
    "article-ai-automation.html",
    "אוטומציה עם AI: איך מפעילים משימות לבד עם קלוד, בלי לתכנת",
    "אוטומציה עם AI היא משימה שקלוד מבצע לבד בשעה שקבעתם: סיכום מיילים, דוח שבועי, מעקב אחרי חשבוניות. איך מפעילים, מה זה עולה ומה לא כדאי להפעיל בלי אישור.",
    5,
    f"""
            <h2>מה זה אוטומציה עם AI</h2>
            <p>אוטומציה עם AI היא משימה שקלוד עושה לבד, בשעה שקבעתם, בלי שתפתחו שיחה ותבקשו. כותבים את הבקשה פעם אחת, ואחר כך מקבלים את התוצאה כל בוקר או כל יום שני.</p>
            <p>דמיינו שעון מעורר שלא מעיר אתכם אלא עושה עבודה. אוטומציה רגילה יודעת לעשות רק מה שהגדרתם צעד אחרי צעד. כאן כותבים בעברית מה רוצים, וקלוד מבין לבד איך. ומה זה סוכן? <a href="article-what-is-ai-agent.html">מה זה סוכן AI</a>.</p>

            <h2>אוטומציה AI לעסקים: מה אפשר להפעיל</h2>
            <p>Anthropic מציינת בדף העזרה של Cowork כמה שימושים נפוצים. הנה הם, עם דוגמה לעסק:</p>
            {rows_html([
                ("סיכום בוקר", "קלוד עובר על מיילים, יומן והודעות מאתמול, ומכין לכם עמוד אחד"),
                ("דוח שבועי", "מושך מספרים מהגיליון ומהכלים המחוברים ומסדר אותם לסיכום"),
                ("מעקב", "בודק כל שבוע מה קורה אצל מתחרים או בנושא שמעניין אתכם"),
                ("סדר בקבצים", "ממיין ומנקה תיקייה שהתמלאה"),
                ("עדכון לצוות", "מכין סיכום סטטוס מהכלים שהצוות עובד בהם"),
            ])}
            <p class="art-src">הרשימה מ<a href="https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork" target="_blank" rel="noopener">דף העזרה של Anthropic על משימות מתוזמנות ב-Cowork</a>, נבדק ב-22 בדצמבר 2026.</p>

            <h2>איך מפעילים אוטומציה עם AI בקלוד</h2>
            {steps([
                ("פותחים שיחה בקלוד", ["אין צורך להתקין שום דבר נוסף. משימות מתוזמנות זמינות בכל המנויים בתשלום."]),
                ("כותבים מה רוצים ומתי", ["למשל: ״כל יום שני ב-9:00 תסכם את ההודעות של השבוע בערוצי הצוות שלי״."]),
                ("עונים על שאלות קלוד", ["הוא שואל על התדירות ועל מה בדיוק לעשות, ואז מציג שם, לוח זמנים והוראות."]),
                ("לוחצים ״Schedule״", ["זהו. המשימה מופיעה ברשימה ״Scheduled״ בתפריט הצד."]),
                ("בודקים תוצאה ראשונה", ["מריצים אותה פעם אחת ידנית, בודקים שהתוצאה מה שרציתם, ואז משאירים אותה לרוץ."]),
            ])}
            <p>אפשר גם להגדיר ידנית: שם, בקשה, מצב אישור, ותדירות. התדירות יכולה להיות כל שעה, כל יום, כל שבוע, בימי חול, או רק כשלוחצים. בכל משימה אפשר גם לבחור מודל ותיקייה.</p>
            <p class="more-link">איך כותבים בקשה ברורה: <a href="article-what-is-prompt.html">פרומפט: מה זה ואיך כותבים</a>.</p>

            <h2>כלי אוטומציה AI: שלוש דרכים בקלוד קוד</h2>
            <p>מי שעובד בקלוד קוד מקבל שלוש אפשרויות לתזמון, לפי הטבלה של Anthropic:</p>
            {table(["", "ענן", "Desktop", "/loop"], [
                ["איפה רץ", "אצל Anthropic", "במחשב שלכם", "במחשב שלכם"],
                ["המחשב צריך להיות דלוק", "לא", "כן", "כן"],
                ["שיחה צריכה להיות פתוחה", "לא", "לא", "כן"],
                ["גישה לקבצים במחשב", "לא", "כן", "כן"],
                ["מרווח מינימלי", "שעה", "דקה", "דקה"],
            ])}
            <p>משימה בענן יכולה לרוץ לפי שעה, אבל גם לפי קריאה מכלי אחר, או כשמשהו קורה בגיטהאב, למשל כשנפתחת בקשת מיזוג חדשה. התכונה הזאת עדיין בתצוגה מקדימה, כלומר Anthropic עשויה לשנות אותה.</p>
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/scheduled-tasks" target="_blank" rel="noopener">Run prompts on a schedule</a>, <a href="https://code.claude.com/docs/en/routines" target="_blank" rel="noopener">Automate work with scheduled tasks</a>. נבדק ב-22 בדצמבר 2026.</p>
            <p class="more-link">ואם רוצים שקלוד קוד יגיב לאירוע, כמו שמירת קובץ: <a href="article-claude-code-hooks.html">Hooks בקלוד קוד</a>.</p>

            <h2>אוטומציה עסקית AI או אוטומציה רגילה</h2>
            {duo([
                ("אוטומציה רגילה", "כללים קבועים", "אם קרה X, תעשה Y. מצוין למשימות זהות: העתקת שורה מטופס לגיליון. נשברת כשמשהו משתנה בפורמט."),
                ("אוטומציה עם AI", "הבנה של הטקסט", "קלוד קורא, מבין ומסכם. מתאים למיילים, הודעות ומסמכים שכל פעם נראים אחרת."),
            ])}
            <p>כלים רגילים כמו Zapier מחברים תוכנות זו לזו. קלוד יכול להתחבר אליהם, והחיבורים עובדים בשיטה שנקראת MCP: <a href="article-what-is-mcp.html">מה זה MCP</a>.</p>

            <h2>כמה עולה אוטומציה עם AI</h2>
            <p>משימות מתוזמנות ב-Cowork כלולות בכל מנוי בתשלום (Pro, Max, Ultra, Team, Enterprise). במסלול החינמי אין. משימות בענן בקלוד קוד זמינות באותם מנויים.</p>
            <p>כל ריצה נספרת במכסה שלכם, כמו שיחה רגילה. משימה שרצה כל שעה תאכל מהמכסה הרבה יותר ממשימה שרצה פעם בשבוע: <a href="article-claude-usage-credits.html">מנוי, מכסה וקרדיטים</a>. את המחיר המעודכן בודקים ב-<a href="https://claude.com/pricing" target="_blank" rel="noopener">claude.com/pricing</a>, ועוד על מסלולים: <a href="article-claude-code-price.html">כמה עולה קלוד</a>.</p>

            <h2>מה לא כדאי להפעיל בלי אישור</h2>
            {rows_html([
                ("שליחת מייל ללקוח", "תנו לו להכין טיוטה ושלחו בעצמכם"),
                ("תשלום", "אף פעם לא לאפשר לשלם בלי אישור"),
                ("מחיקת קבצים", "קודם מריצים על תיקייה של בדיקה"),
                ("פרסום ברשת", "טיוטה כן, פרסום אחרי שראיתם"),
            ])}
            <p>בהגדרות המשימה יש מצב אישור. אם חיבור מוגדר אצלכם ״Always ask״, משימה מתוזמנת תחכה לתשובה שלכם או תסיים בלי החיבור הזה. לכן מתחילים בקטן: משימה אחת שרק קוראת ומסכמת, ואחרי חודש בלי הפתעות מוסיפים עוד.</p>

            <h2>קורס אוטומציה AI: איך לומדים בחינם</h2>
            <p>אין צורך בקורס בתשלום כדי להתחיל. מספיק לכתוב לקלוד בעברית מה אתם רוצים ומתי. ומי שרוצה ללמוד את כל התמונה, מההתקנה ועד בניית כלים משלו, ימצא את זה ב<a href="course.html">קורס החינמי של Free AI</a>. והמסלול לעסק קטן: <a href="article-ai-agent-for-business.html">סוכן AI לעסק</a>.</p>

            <div class="note-box"><b>מה אנחנו בוחרים:</b> משימה אחת שחוזרת על עצמה כל שבוע וגוזלת לכם חצי שעה, למשל דוח שבועי. מפעילים אותה ב-Cowork, בודקים את התוצאה הראשונה ביד, ורק אז משאירים אותה לרוץ.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("מה זה אוטומציה עם AI?", "משימה שקלוד מבצע לבד בשעה שקבעתם, אחרי שכתבתם את הבקשה פעם אחת. למשל סיכום מיילים כל בוקר."),
                ("איך מפעילים אוטומציה AI לעסקים?", "פותחים שיחה בקלוד, כותבים מה רוצים ובאיזו תדירות, ומאשרים ב-Schedule. צריך מנוי בתשלום."),
                ("אילו כלי אוטומציה AI יש בקלוד?", "משימות מתוזמנות ב-Cowork, ובקלוד קוד: משימות בענן, משימות ב-Desktop ופקודת /loop."),
                ("האם המחשב צריך להיות דלוק?", "במשימות ב-Cowork ובענן לא, אלא אם בחרתם תיקייה במחשב, ואז כן. ב-Desktop וב-/loop כן."),
                ("מה ההבדל בין אוטומציה עסקית AI לאוטומציה רגילה?", "רגילה מריצה כללים קבועים. עם AI קלוד קורא ומבין טקסט שכל פעם שונה, כמו מיילים ומסמכים."),
                ("יש קורס אוטומציה AI בחינם?", "<a href='course.html'>הקורס החינמי של Free AI</a> מלמד לעבוד עם קלוד מאפס, כולל בניית כלים שחוסכים עבודה."),
                ("כמה פעמים ביום אפשר להריץ משימה?", "ב-Cowork: כל שעה, יום, שבוע או ידנית. בענן בקלוד קוד המרווח המינימלי הוא שעה. ב-Desktop ו-/loop אפשר כל דקה."),
                ("אפשר לבנות אוטומציה בלי לתכנת?", "כן. ב-Cowork הכול נעשה בשיחה בעברית. <a href='article-what-is-ai-agent.html'>עוד על סוכנים</a>."),
            ])}
            <p class="art-src">מקורות: <a href="https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork" target="_blank" rel="noopener">Schedule recurring tasks in Claude Cowork</a>, <a href="https://code.claude.com/docs/en/routines" target="_blank" rel="noopener">Automate work with scheduled tasks</a>, <a href="https://code.claude.com/docs/en/scheduled-tasks" target="_blank" rel="noopener">Run prompts on a schedule</a>. נבדק ב-22 בדצמבר 2026.</p>""",
    seo_title="אוטומציה עם AI: איך מפעילים משימות לבד עם קלוד",
    lead="אוטומציה עם AI היא משימה שקלוד עושה לבד בשעה שקבעתם: סיכום מיילים, דוח שבועי, מעקב אחרי חשבוניות. הנה איך מפעילים, מה זה עולה ומה לא כדאי להשאיר בלי אישור.",
    visual=ILL_AU,
    date="22 בדצמבר 2026",
)



ILL_WA = """<div class="ill ill-bz ill-au" aria-hidden="true">
    <div class="bz-list">
        <span><b>Telegram</b>ערוץ רשמי של Anthropic</span>
        <span><b>Discord</b>ערוץ רשמי של Anthropic</span>
        <span><b>iMessage</b>ערוץ רשמי, רק במק</span>
    </div>
    <div class="bz-go"><i></i>וואטסאפ? עוד לא<i></i></div>
    <div class="bz-ok">
        <small>הודעה לקלוד, מהטלפון</small>
        <p>תבדוק אם הבנייה במחשב הסתיימה</p>
        <span class="bz-btns"><em>נשלח</em></span>
    </div>
</div>"""

build_article(
    "article-whatsapp-ai-agent.html",
    "סוכן AI בוואטסאפ: מה אפשר לעשות היום עם קלוד",
    "אין חיבור רשמי בין קלוד לוואטסאפ. מה כן קיים: ערוצים רשמיים בטלגרם, דיסקורד ו-iMessage, ותוספים של חברות אחרות לוואטסאפ. מה כדאי לבחור ומה לא לעשות.",
    5,
    f"""
            <h2>סוכן AI בוואטסאפ: מה קיים היום</h2>
            <p>החברה שמפתחת את קלוד, Anthropic, לא הוציאה חיבור רשמי לוואטסאפ, כלומר אי אפשר להוסיף את קלוד לשיחה בוואטסאפ בלחיצה. מה שיש הוא ערוצים רשמיים לשלוש אפליקציות אחרות, ותוספים של חברות אחרות שמחברים לוואטסאפ על אחריותכם.</p>
            <p>סוכן הוא עוזר שעושה משימות ולא רק עונה, ובאתר יש עליו הסבר מלא: <a href="article-what-is-ai-agent.html">מה זה סוכן AI</a>. כאן נבדוק רק איך מדברים איתו מהטלפון.</p>

            <h2>הערוצים הרשמיים של קלוד קוד</h2>
            <p>ערוץ הוא דרך לשלוח הודעה לקלוד קוד שרץ במחשב שלכם, ולקבל ממנו תשובה, מהטלפון. Anthropic מציעה שלושה:</p>
            {rows_html([
                ("Telegram", "יוצרים בוט דרך BotFather, מתקינים את התוסף ומחברים לפי קוד אישור"),
                ("Discord", "יוצרים בוט בפורטל המפתחים של Discord ומתקינים את התוסף"),
                ("iMessage", "קורא את ההודעות במחשב מק ועונה דרכן. בלי בוט ובלי שירות חיצוני"),
            ])}
            <p>הערוצים בתצוגה מקדימה (research preview), כלומר Anthropic עשויה לשנות אותם. הם דורשים התחברות עם חשבון claude.ai או מפתח API, ולא עובדים דרך Amazon Bedrock, Google Cloud או Microsoft Foundry. ארגונים בתוכניות Team ו-Enterprise צריכים להפעיל אותם בעצמם.</p>
            <p class="art-src">מקור: <a href="https://code.claude.com/docs/en/channels" target="_blank" rel="noopener">Push events into a running session with channels</a>. נבדק ב-22 בדצמבר 2026.</p>

            <h2>איך יוצרים סוכן AI בוואטסאפ</h2>
            <p>יש שתי דרכים, ושתיהן לא של Anthropic:</p>
            {duo([
                ("תוסף מוכן", "חיבור של חברה אחרת", "בחנות התוספים של קלוד יש תוספים לוואטסאפ של חברות אחרות. חלקם מסומנים כמאומתים על ידי Anthropic. מתקינים, מחברים את החשבון ומתחילים."),
                ("בוט משלכם", "בנייה עם קלוד קוד", "מבקשים מקלוד קוד לבנות שירות שמקבל הודעות מוואטסאפ ושולח אותן לקלוד. צריך חשבון עסקי בוואטסאפ ושרת שרץ כל הזמן."),
            ])}
            <p>בשתי הדרכים ההודעות שלכם עוברות דרך שירות של צד שלישי. לפני שמחברים, בודקים מה הוא שומר ומי רואה את ההודעות. עם לקוחות זה חשוב במיוחד: <a href="article-ai-agent-for-business.html">סוכן AI לעסק</a>.</p>
            <p class="art-src">התוספים בחנות: <a href="https://claude.com/marketplace/plugins" target="_blank" rel="noopener">claude.com/marketplace/plugins</a>. נבדק ב-22 בדצמבר 2026.</p>

            <h2>סוכן AI אישי בוואטסאפ: מה מתאים למי</h2>
            {table(["", "ערוץ רשמי", "תוסף של חברה אחרת", "בוט משלכם"], [
                ["עובד עם וואטסאפ", "לא", "כן", "כן"],
                ["מי אחראי", "Anthropic", "החברה שבנתה אותו", "אתם"],
                ["עלות", "כלול במנוי", "תלוי בתוסף", "שרת וחשבון עסקי"],
                ["רמת קושי", "קל", "קל", "מתקדם"],
            ])}
            <p>אם הטלפון הוא רק דרך להזיז את העבודה במחשב, טלגרם עושה את אותו הדבר, בחינם ובחיבור רשמי. אם הלקוחות שלכם כבר בוואטסאפ ואתם רוצים שיקבלו מענה, בוט משלכם או תוסף מתאימים יותר.</p>

            <h2>מה לא להשאיר בלי אישור</h2>
            {rows_html([
                ("מענה ללקוחות", "קודם טיוטות שאתם מאשרים, ורק אחר כך מענה אוטומטי"),
                ("מחירים והבטחות", "הסוכן לא מתחייב על מחיר או מועד בלי אישור"),
                ("מידע אישי", "לא שולחים לסוכן מספרי כרטיס, סיסמאות או תעודות זהות"),
            ])}
            <p>סוכן ש"מדבר" בשם העסק יכול לטעות. מתחילים בקטן, קוראים את ההודעות הראשונות ביד, ורק אחר כך נותנים לו לעבוד לבד. ועל משימות שרצות לפי שעון, בלי הודעה: <a href="article-ai-automation.html">אוטומציה עם AI</a>.</p>

            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים בערוץ הרשמי של טלגרם, כדי להבין איך זה מרגיש לדבר עם סוכן מהטלפון. ורק אם צריך דווקא וואטסאפ, בודקים תוסף מוכן לפני שבונים בוט משלכם.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("יש סוכן AI בוואטסאפ של קלוד?", "לא רשמי. Anthropic מציעה ערוצים לטלגרם, דיסקורד ו-iMessage. לוואטסאפ יש רק תוספים של חברות אחרות."),
                ("איך ליצור סוכן AI בוואטסאפ?", "מתקינים תוסף של חברה אחרת מחנות התוספים, או מבקשים מקלוד קוד לבנות בוט שמחובר לחשבון עסקי בוואטסאפ."),
                ("מה זה סוכן AI אישי בוואטסאפ?", "עוזר שמקבל הודעה מהטלפון ועושה משימה בשבילכם. עם קלוד זה אפשרי כרגע בערוצים הרשמיים, לא בוואטסאפ עצמו."),
                ("אפשר לבנות סוכן AI בוואטסאפ בחינם?", "הערוצים הרשמיים כלולים במנוי של קלוד קוד. בוט וואטסאפ דורש לרוב שרת וחשבון עסקי, ולכן יש עלות. <a href='article-claude-code-price.html'>כמה עולה קלוד קוד</a>."),
                ("האם זה בטוח?", "הערוצים הרשמיים כוללים רשימת מורשים, כך שרק החשבון שלכם יכול לשלוח הודעות. בתוסף של חברה אחרת בודקים בעצמכם מה נשמר."),
                ("צריך לדעת לתכנת?", "בערוצים הרשמיים ובתוספים לא. בבוט משלכם קלוד קוד כותב את הקוד, ואתם מתארים בעברית מה רוצים: <a href='course.html'>הקורס החינמי</a>."),
            ])}
            <p class="art-src">מקורות: <a href="https://code.claude.com/docs/en/channels" target="_blank" rel="noopener">Channels</a>, <a href="https://claude.com/marketplace/plugins" target="_blank" rel="noopener">Claude plugins marketplace</a>. נבדק ב-22 בדצמבר 2026.</p>""",
    seo_title="סוכן AI בוואטסאפ: מה אפשר לעשות היום עם קלוד",
    lead="אין חיבור רשמי בין קלוד לוואטסאפ. הנה מה שכן קיים, איך יוצרים סוכן AI בוואטסאפ ואיזו דרך מתאימה למי.",
    visual=ILL_WA,
    date="22 בדצמבר 2026",
)


ILL_56 = """<div class="ill ill-pr" aria-hidden="true">
    <div class="pr-bill">
        <small>מחיר ב-API למיליון טוקנים: קלט / פלט</small>
        <div class="pr-row"><span>Opus 5.6</span><b dir="ltr">4$ / 20$</b></div>
        <div class="pr-row"><span>Sonnet 5.6</span><b dir="ltr">2$ / 10$</b></div>
    </div>
</div>"""

_SRC56 = '<a href="https://www.anthropic.com/news/claude-opus-5-6" target="_blank" rel="noopener">ההודעה של Anthropic</a>'

build_article(
    "article-claude-opus-sonnet-5-6.html",
    "Opus 5.6 ו-Sonnet 5.6: מה חדש וכמה עולה",
    "Anthropic הוציאה את Claude Opus 5.6 ו-Sonnet 5.6. מה השתפר, כמה זה עולה, מה מקבלים בחינם, איפה הם חלשים יותר ומה עם המכסה הכפולה לחגים.",
    3,
    f"""
            <h2>מה יצא</h2>
            <p>ב-21 בדצמבר 2026 יצאו שני מודלים. מודל הוא ה"מוח" שעונה לכם, ובוחרים אותו ברשימה ליד תיבת הכתיבה.</p>
            {duo([
                ("Opus 5.6", "המוח החזק", "לעבודה ארוכה ומסובכת: בנייה, מחקר, עיצוב ותלת-ממד."),
                ("Sonnet 5.6", "היומיומי", "מהיר וזול בחצי. עכשיו ברירת המחדל גם בחשבון החינמי."),
            ])}

            <h2>מה השתפר ב-Opus 5.6</h2>
            {rows_html([
                ("בודק את עצמו", "קורא את החומר לעומק ועובר על העבודה שלו לפני שהוא מגיש"),
                ("רואה טוב יותר", "הרכיב פאזל על המסך עם עכבר ומקלדת ב-5 מתוך 5 ניסיונות. Opus 5.5 לא סיים אף פעם"),
                ("תלת-ממד", "במבחן שרטוט הנדסי קפץ מ-65% ל-91%"),
                ("אוטומציות", "במבחן משימות אוטומטיות עלה מ-27% ל-63%"),
                ("קוד", "במבחן תכנות קשה עלה מ-47% ל-58%"),
            ])}

            <h2>מה השתפר ב-Sonnet 5.6</h2>
            {rows_html([
                ("מסמכים", "מצא 94% מהטעויות ששתלו ב-540 עמודים. הקודם מצא 65%"),
                ("מצגות", "1,048 תיקונים מתוך 1,048 נעשו נכון. הקודם פספס 44"),
                ("עיצוב", "תיקן 34% יותר באגים בעיצוב של אפליקציה"),
                ("תשובות", "בודקים מוקדמים אומרים שהן ברורות יותר"),
            ])}
            <p class="art-src">המספרים מהמבחנים של Anthropic עצמה ({_SRC56}). עוד לא נבדקו באופן בלתי תלוי.</p>

            <h2>כמה זה עולה</h2>
            <p>במנוי לא משלמים יותר. המחירים כאן הם ל-API, כלומר למי שמחבר את קלוד לתוכנה משלו. טוקן הוא חתיכת מילה. קלט זה מה ששולחים, פלט זה מה שקלוד כותב. "קלט חוזר" הוא טקסט שקלוד כבר קרא ושמר, ו"בלי לחכות" אומר ששולחים הרבה בקשות ומקבלים תשובות אחר כך (מחיר קלט / פלט).</p>
            {table(["מיליון טוקנים", "Opus 5.6", "Sonnet 5.6"], [
                ["קלט", "4$", "2$"],
                ["פלט", "20$", "10$"],
                ["קלט חוזר", "0.20$", "0.10$"],
                ["בלי לחכות", "2$ / 10$", "1$ / 5$"],
            ])}
            <p class="art-src">אותם מחירים כמו 5.5 (<a href="https://platform.claude.com/docs/en/about-claude/pricing" target="_blank" rel="noopener">מחירון Anthropic</a>). בקלוד קוד Sonnet 5.6 יוצא בערך 10% יותר יקר מהקודם ברמת המאמץ הרגילה. רמת Low מוזילה.</p>

            <h2>מכסה כפולה עד 3 בינואר</h2>
            {rows_html([
                ("פי 2 מכסה", "במגבלת 5 השעות ובמגבלה השבועית, עד 3 בינואר 2027. מופעל לבד"),
                ("למי", "Pro, Max, Ultra ו-Team, לחשבונות שנפתחו לפני 21 בדצמבר. לא בחינם"),
                ("איפוס אחד במתנה", "Settings ואז Usage. לנצל עד 24 בדצמבר (שעון קליפורניה)"),
            ])}
            <p class="art-src"><a href="https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion" target="_blank" rel="noopener">תנאי המבצע המלאים</a>.</p>

            <h2>איפה זה פחות טוב</h2>
            {rows_html([
                ("חסימות", "שאלות בסייבר, ביולוגיה והצפנה לפעמים עוברות למודל ישן יותר, עם הודעה על המסך"),
                ("Sonnet בטרמינל", "במבחן פקודות ירד קצת, מ-68.8% ל-67.9%"),
                ("עבודת משרד", "במבחן חיצוני אחד (AA-Briefcase) שניהם ירדו מעט"),
            ])}

            <div class="note-box"><b>מה אנחנו בוחרים:</b> Sonnet 5.6 ליום-יום, ו-Opus 5.6 כשבונים משהו גדול או כשסונט נתקע. ומי שעוד לא בנה כלום: <a href="guide-1.html">מתחילים כאן</a>.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם Opus 5.6 בחינם?", "בחשבון החינמי ברירת המחדל היא Sonnet 5.6. את Opus 5.6 מקבלים במסלולים בתשלום."),
                ("כמה עולה Claude Opus 5.6?", "ב-API: 4$ למיליון טוקנים קלט ו-20$ פלט. במנוי אין תוספת."),
                ("מה ההבדל בין Opus 5.6 ל-Sonnet 5.6?", "Opus חזק יותר למשימות ארוכות ומסובכות. Sonnet זול בחצי ומספיק לרוב העבודה."),
                ("5.5 נעלם?", "לא. Opus 5.5 ו-Sonnet 5.5 נשארים זמינים."),
            ])}
            <p class="art-src">מקורות: {_SRC56}, <a href="https://the-decoder.com/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-with-improved-computer-use-and-spatial-reasoning/" target="_blank" rel="noopener">The Decoder</a>. נבדק ב-22 בדצמבר 2026.</p>""",
    seo_title="Claude Opus 5.6 ו-Sonnet 5.6: מה השתפר וכמה זה עולה",
    lead="שני מודלים חדשים, אותו מחיר. הנה מה השתפר, איפה הם חלשים יותר ומה מקבלים במתנה לחגים.",
    visual=ILL_56,
    date="22 בדצמבר 2026",
)


ILL_DL = """<div class="ill ill-dl" aria-hidden="true">
    <div class="dl-page">
        <small>claude.com/download</small>
        <span class="dl-btn on">macOS · הורדה</span>
        <span class="dl-btn">Windows · הורדה</span>
        <span class="dl-btn">Microsoft Store</span>
        <span class="dl-btn">Linux · בטא</span>
    </div>
    <div class="dl-go"><i></i>פותחים את הקובץ<i></i></div>
    <div class="dl-app">
        <div class="dl-tabs"><span class="on">Chat</span><span>Cowork</span><span>Code</span></div>
        <p>שלום, במה אפשר לעזור?</p>
        <em>נכנסים עם החשבון</em>
    </div>
</div>"""

build_article(
    "article-download-claude-desktop.html",
    "הורדת קלוד למחשב: איך מורידים ומתקינים את האפליקציה",
    "איך מורידים את קלוד למחשב ב-Windows, ב-Mac ובלינוקס: מאיפה, מה הדרישות, כמה צעדים, האם צריך מנוי, ומה ההבדל בין האפליקציה לדפדפן ולטלפון.",
    4,
    f"""
            <h2>הורדת קלוד למחשב: מה מורידים</h2>
            <p>מורידים את אפליקציית קלוד (Claude Desktop) מהדף הרשמי claude.com/download. היא עובדת ב-Mac, ב-Windows ובלינוקס (בטא), והיא חינמית להורדה ולשימוש בצ'אט, גם בלי מנוי (<a href="https://claude.com/download" target="_blank" rel="noopener">מקור</a>).</p>
            <p>דמיינו את קלוד כחנות. בדפדפן נכנסים אליה דרך הרחוב. האפליקציה היא קיצור דרך ישר לדלת, עם עוד כמה דברים שרק היא יודעת לעשות.</p>

            <h2>איך מורידים קלוד למחשב, צעד אחרי צעד</h2>
            {steps([
                ("נכנסים לדף ההורדה", ["כותבים בדפדפן claude.com/download. אל תורידו ממקום אחר: רק מהאתר של Anthropic."]),
                ("בוחרים את המחשב שלכם", ["ב-Mac לוחצים על macOS ואז Download. ב-Windows לוחצים על Windows ואז Download."]),
                ("פותחים את הקובץ שירד", ["ההתקנה מסתיימת בלחיצה. אין צורך לענות על שאלות."]),
                ("פותחים את קלוד", ["ב-Mac מתיקיית Applications. ב-Windows מתפריט התחל (Start)."]),
                ("נכנסים לחשבון", ["אין לכם חשבון? <a href='guide-3.html'>כך פותחים חשבון בקלוד</a>."]),
            ])}
            <p class="art-src">מקור: <a href="https://support.claude.com/en/articles/10065433-installing-claude-desktop" target="_blank" rel="noopener">Install Claude Desktop</a>. נבדק ב-23 בדצמבר 2026.</p>

            <h2>קלוד למחשב להורדה: מה הדרישות</h2>
            {table(["מערכת", "מה צריך", "הערה"], [
                ["Mac", "macOS 13 (Ventura) ומעלה", "קובץ אחד לכל המחשבים, גם עם שבב של אינטל וגם של אפל"],
                ["Windows", "Windows 10 ומעלה", "יש גרסה למעבד רגיל וגרסה ל-ARM64. אפשר גם דרך Microsoft Store"],
                ["Linux", "Ubuntu 22.04 או Debian 12 ומעלה", "גרסת בטא. מתקינים בפקודת apt"],
            ])}
            <p class="art-src">מקורות: <a href="https://claude.com/download" target="_blank" rel="noopener">דף ההורדה</a>, <a href="https://code.claude.com/docs/en/desktop-quickstart" target="_blank" rel="noopener">Get started with the desktop app</a>. נבדק ב-23 בדצמבר 2026.</p>

            <h2>אפליקציית קלוד למחשב: האם צריך מנוי</h2>
            <p>לא. האפליקציה זמינה בכל המסלולים, כולל החינמי. אבל לא כל מה שבתוכה פתוח לכולם:</p>
            {rows_html([
                ("Chat, שיחה עם קלוד", "בכל המסלולים, גם בחינם"),
                ("Code, קלוד קוד באפליקציה", "במסלולים בתשלום: Pro, Max, Ultra, Team ו-Enterprise"),
                ("Cowork, קלוד שעובד על הקבצים שלכם", "במסלולים בתשלום"),
            ])}
            <p>מה כלול בחינם ומתי זה נגמר: <a href="article-claude-free.html">קלוד בחינם</a>. ואת המחירים בודקים כאן: <a href="article-claude-code-price.html">כמה עולה קלוד קוד</a>.</p>

            <h2>האפליקציה או הדפדפן: מה עדיף</h2>
            {duo([
                ("בדפדפן", "claude.ai, בלי להתקין כלום", "נכנסים מכל מחשב ומתחילים. מתאים לשימוש חד-פעמי או למחשב של מישהו אחר."),
                ("באפליקציה", "קלוד תמיד קרוב", "היא תמיד זמינה מהמחשב, יש בה כניסה מהירה מכל מקום, והיא יכולה להתחבר לקבצים ולכלים שלכם."),
            ])}
            <p>השיחות, הפרויקטים והזיכרון מתעדכנים בין המחשב, הדפדפן והטלפון, כל עוד נכנסתם לאותו חשבון (<a href="https://claude.com/download" target="_blank" rel="noopener">מקור</a>).</p>

            <h2>קלוד לאייפון ולאנדרואיד</h2>
            <p>לטלפון יש אפליקציה נפרדת. הכי קל להוריד אותה מהדף claude.ai/mobile, או לסרוק את הקוד שמופיע בדף ההורדה. אם מחברים את הטלפון והמחשב, אפשר להתחיל משימה בטלפון ולתת לקלוד במחשב לעבוד עליה (Cowork).</p>

            <h2>קלוד קוד למחשב</h2>
            <p>קלוד קוד הוא מצב עבודה שבו קלוד בונה ועורך קבצים בתיקייה במחשב שלכם. הוא כבר נמצא בתוך האפליקציה: לוחצים על Code בסרגל הצדדי של האפליקציה. צריך לשם כך מנוי בתשלום.</p>
            <p>מי שמעדיף לעבוד בטרמינל (החלון השחור של הפקודות) מתקין את קלוד קוד בנפרד: <a href="guide-4.html">התקנת קלוד קוד</a>. ומה זה בכלל: <a href="article-what-is-claude-code.html">מה זה קלוד קוד</a>.</p>

            <h2>אחרי ההתקנה</h2>
            <div class="note-box"><b>הסרגל הצדדי בצד ימין ב-Windows?</b> יש לזה פתרון: <a href="article-claude-app-sidebar-right.html">הסיידבר של Claude בצד ימין</a>. ועל כתיבה בעברית: <a href="article-claude-in-hebrew.html">קלוד בעברית</a>.</div>
            <div class="note-box"><b>מה אנחנו בוחרים:</b> מורידים את האפליקציה אם משתמשים בקלוד כל יום, ונשארים בדפדפן אם זה פעם בשבוע.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("איך מורידים קלוד למחשב?", "נכנסים ל-claude.com/download, בוחרים macOS או Windows, לוחצים Download, פותחים את הקובץ ונכנסים עם החשבון."),
                ("האם הורדת קלוד למחשב בחינם?", "כן. ההורדה והצ'אט חינמיים. קלוד קוד ו-Cowork באפליקציה דורשים מנוי בתשלום."),
                ("מה הדרישות להתקנת קלוד על המחשב?", "ב-Mac: macOS 13 ומעלה. ב-Windows: Windows 10 ומעלה. בלינוקס: Ubuntu 22.04 או Debian 12 ומעלה."),
                ("אפשר להוריד קלוד קוד למחשב?", "כן. הוא נמצא בלשונית Code באפליקציה, וגם אפשר להתקין אותו בטרמינל. צריך מנוי בתשלום."),
                ("האם יש קלוד לאייפון?", "כן. אפליקציה נפרדת, מהדף claude.ai/mobile או מחנות האפליקציות."),
                ("מה ההבדל בין האפליקציה לאתר claude.ai?", "אותו קלוד ואותן שיחות. האפליקציה תמיד זמינה מהמחשב, עם כניסה מהירה, ויכולה להתחבר לקבצים ולכלים שלכם."),
            ])}
            <p class="more-link">רוצים ללמוד לעבוד עם קלוד קוד מאפס? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>, או <a href="article-what-is-claude.html">מה זה קלוד</a>.</p>
            <p class="art-src">מקורות: <a href="https://claude.com/download" target="_blank" rel="noopener">claude.com/download</a>, <a href="https://support.claude.com/en/articles/10065433-installing-claude-desktop" target="_blank" rel="noopener">מרכז העזרה</a>, <a href="https://code.claude.com/docs/en/desktop-quickstart" target="_blank" rel="noopener">תיעוד קלוד קוד</a>. נבדק ב-23 בדצמבר 2026.</p>""",
    seo_title="הורדת קלוד למחשב: איך מורידים ומתקינים (Windows ו-Mac)",
    lead="הורדת קלוד למחשב לוקחת כמה דקות: נכנסים לדף ההורדה הרשמי, בוחרים Mac או Windows ופותחים את הקובץ. כאן הדרישות, מה חינם ומה בתשלום.",
    visual=ILL_DL,
    date="23 בדצמבר 2026",
)


ILL_MUSE = """<div class="ill ill-dt" aria-hidden="true">
    <div class="dt-phone">
        <small>מה כל אחד עושה</small>
        <div class="dt-msg"><b>מיוז</b><p>מצאתי שולחן לשניים ביום חמישי ב-20:00. להזמין?</p><span class="dt-btns"><em>כן</em><em>עוד לא</em></span></div>
        <div class="dt-msg"><b>קלוד</b><p>קראתי את החוזה. סעיף 7 מאפשר להעלות לכם את שכר הדירה.</p></div>
    </div>
    <div class="dt-side"><span>הזמנות</span><span>קניות</span><span>מסמכים</span><span>אתרים</span></div>
</div>"""

build_article(
    "article-muse-vs-claude.html",
    "מיוז או קלוד: מה ההבדל ומה כל אחד עושה",
    "מיוז של מטא מבצע סידורים: קניות, הזמנות ומיילים. קלוד חזק בכתיבה, במסמכים ובבניית אתרים. מה כל אחד עושה, כמה עולה ואיך מפעילים נכון.",
    4,
    f"""
            <h2>מה ההבדל בין מיוז לקלוד</h2>
            <p>מיוז (Muse) הוא סוכן AI של מטא, החברה של פייסבוק. קלוד (Claude) הוא ה-AI של חברת Anthropic.</p>
            {duo([
                ("מיוז", "שליח לסידורים", "מזמין מקום, משווה מחירים, ממלא טפסים ושולח מיילים."),
                ("קלוד", "עוזר במשרד", "כותב, קורא מסמכים ארוכים, בונה טבלאות, מצגות ואתרים."),
            ])}
            <p class="more-link">המילה סוכן חדשה לכם? <a href="article-what-is-ai-agent.html">מה זה סוכן AI</a>. ועל קלוד מההתחלה: <a href="article-what-is-claude.html">מה זה קלוד</a>.</p>

            <h2>מה כל אחד עושה ומה לא</h2>
            {table(["משימה", "מיוז", "קלוד"], [
                ["הזמנת מסעדה", "כן", "אפשר לנסות בדואט, בתשלום"],
                ["קניות", "משווה מחירים, וקונה אחרי אישור", "דואט משווה. תשלום דרכו עוד לא נפתח בארץ"],
                ["סיכום קובץ", "כן", "כן, גם בחינם"],
                ["מסמך, טבלה, מצגת", "מסמך וטבלה. מצגת לא ברשימה של מטא", "כן, גם בחינם"],
                ["בניית אתר", "כלי קטן של עמוד אחד", "כן, עם קלוד קוד, בתשלום"],
                ["וואטסאפ", "כן", '<a href="article-whatsapp-ai-agent.html">אין חיבור רשמי</a>'],
            ])}
            <p>קלוד קוד הוא הכלי של קלוד לבניית אתרים ותוכנות. דואט הוא הסוכן האישי שלו, והכי דומה למיוז. <a href="article-claude-duet.html">מה זה קלוד דואט</a>.</p>

            <h2>כמה עולים מיוז וקלוד</h2>
            {table(["", "מיוז", "קלוד"], [
                ["חינם", "כן, עד מגבלה שבועית", "כן, עם מגבלה לכל 5 שעות ומגבלה שבועית"],
                ["המנוי הראשון", "20$ לחודש (Power)", "20$ לחודש (Pro)"],
                ["למי שמשתמש הרבה", "100$ לחודש (Maximum)", "100$ (Max) או 200$ (Ultra) לחודש"],
            ])}
            <p>מחירי מיוז הם מהדף של מטא בדולרים. בעיתונות בארץ דווח על 65 ו-330 ש״ח לחודש, אז לפני שמשלמים מסתכלים על המחיר שמופיע באפליקציה. מה מקבלים בקלוד בלי לשלם: <a href="article-claude-free.html">קלוד בחינם</a>.</p>

            <h2>איך מפעילים את מיוז</h2>
            {steps([
                ("נכנסים", ["דרך האתר muse.ai, האפליקציה לאייפון ולאנדרואיד או וואטסאפ. בחנות האפליקציות בודקים שהמפתח הוא Meta Platforms, Inc."]),
                ("מחברים רק מה שצריך", ["ב-Settings ואז Connectors בוחרים לאילו אפליקציות תהיה לו גישה, למשל יומן. פייסבוק ואינסטגרם יכולים להתחבר לבד, אם חיברתם אותם לאותו חשבון של מטא, אז כדאי להציץ ברשימה."]),
                ("מבקשים שישאל תמיד", ["ב-Settings ואז Permissions בוחרים Always ask. יש שם הגדרה אחת לאפליקציות ואחת לאתרים, אז משנים את שתיהן."]),
                ("נותנים סידור עם כל הפרטים", ["תאריך, תקציב ומה לא מתאים לכם."]),
            ])}
            <p><b>דוגמה לבקשה:</b> תמצא מסעדה איטלקית בחיפה ליום חמישי ב-20:00, לשני אנשים, עד 150 ש״ח לאדם. תראה לי שלוש אפשרויות לפני שאתה מזמין.</p>

            <h2>איך מפעילים את קלוד</h2>
            {steps([
                ("פותחים שיחה", ["באתר claude.ai או באפליקציה. מתחילים בחשבון החינמי."]),
                ("מצרפים את החומר", ["קובץ, צילום מסך או טקסט שהעתקתם. קלוד עובד הרבה יותר טוב כשהוא רואה את הדבר עצמו."]),
                ("מסבירים למי זה מיועד", ["הצעת מחיר ללקוח קבוע נכתבת אחרת מהצעה למישהו חדש."]),
                ("מתקנים בשיחה", ["כותבים מה לשנות, למשל: תקצר לחצי ותוריד את הפתיחה."]),
            ])}
            <p><b>דוגמה לבקשה:</b> צירפתי חוזה שכירות. תסביר לי במילים פשוטות על מה אני חותם, ותסמן סעיפים שכדאי לשאול עליהם את בעל הדירה.</p>
            <p class="more-link">עוד על ניסוח בקשות: <a href="article-what-is-prompt.html">מה זה פרומפט</a>.</p>

            <div class="note-box"><b>מה אנחנו בוחרים:</b> מתחילים בשניהם בחינם. מיוז לסידור אחד קטן, קלוד למסמך אחד אמיתי. אחרי שבוע רואים למי חזרתם יותר, ורק עליו חושבים לשלם.</div>

            <h2>שאלות נפוצות</h2>
            {faq_html([
                ("האם מיוז עובד בישראל ובעברית?", "כן. הוא נפתח בישראל ב-17 בדצמבר 2026, עם ממשק בעברית, לפי הדיווחים בארץ. שיחה קולית חיה בעברית עוד לא נפתחה."),
                ("ומה עם קלוד בעברית?", 'קלוד מבין וכותב עברית. <a href="article-claude-in-hebrew.html">קלוד בעברית</a>.'),
                ("מיוז רואה את הסיסמאות שלי?", "מטא אומרת שלא, וגם לא את פרטי התשלום. היא גם אומרת שהשיחות לא עוברות למערכות הפרסום שלה. אם לא רוצים שהשיחות יעזרו לאמן את ה-AI של מטא, מכבים את זה בהגדרות."),
                ("מאיזה גיל מותר להשתמש במיוז?", "מגיל 18."),
                ("מיוז יכול לטעות?", "כן. מטא עצמה כותבת בחנות האפליקציות שהוא עלול לטעות או לעשות פעולה לא צפויה. לפני שמאשרים הזמנה, קוראים את התאריך והסכום."),
            ])}
            <p class="more-link">רוצים לבנות אתר או כלי משלכם עם קלוד? <a href="course.html">קורס קלוד קוד בחינם ובעברית</a>.</p>
            <p class="art-src">מקורות: <a href="https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/" target="_blank" rel="noopener">ההודעה של מטא על מיוז</a>, <a href="https://www.meta.com/help/subscriptions/1021145227643680/" target="_blank" rel="noopener">המנויים של מיוז</a>, <a href="https://www.meta.com/help/superintelligence/1385290430137537/" target="_blank" rel="noopener">האישורים במיוז</a>, <a href="https://apps.apple.com/in/app/muse-from-meta/id6760173601" target="_blank" rel="noopener">מיוז בחנות של אפל</a>, <a href="https://www.slate.co.il/en/news/2026-12-17-meta-launches-muse-ai-agent-in-israel-with-hebrew" target="_blank" rel="noopener">ההשקה בישראל</a>, <a href="https://claude.com/pricing" target="_blank" rel="noopener">המחירים של קלוד</a>. נבדק ב-29 בדצמבר 2026.</p>""",
    seo_title="מיוז או קלוד: מה ההבדל, כמה עולה ומה לבחור",
    lead="מיוז של מטא עושה בשבילכם סידורים, כמו הזמנות וקניות. קלוד חזק בכתיבה, במסמכים ובבניית אתרים. אפשר לנסות את שניהם בחינם.",
    visual=ILL_MUSE,
    date="29 בדצמבר 2026",
)


build_articles_index()
build_home()
build_soon()
import home2 as _h2
_h2.build()  # עמוד הבית הראשי (המבנה של Mintlify), נכתב מעל index.html

# הפוטר הגדול במאמרים (אחרי שכל המאמרים ידועים)
import home_mint as _hm
for _n, *_ in ARTICLES:
    _f = SITE / _n
    _f.write_text(_f.read_text().replace("<!--big-footer-->", ""))

# העמודים המשפטיים (פרטיות, תנאים, נגישות) בעיצוב החדש
import legal_pages as _lp
_lp.build()

# עמודי הסקילים בעיצוב החדש
import skills_mint as _sk
_sk.build()

# עמודי הקורסים (כל הקורסים, Lovable, Claude Code)
import courses_mint as _cm
_cm.build()

# כתובות אתרים בטקסט הופכות לכפתור: ⟦go:כתובת⟧ או ⟦go:כתובת|תווית⟧
import re as _re
_GO = _re.compile(r"⟦go:([^|⟧]+)(?:\|([^⟧]+))?⟧")
def _go_plain(m): return m.group(2) or m.group(1)
def _go_btn(m):
    url, lab = m.group(1), m.group(2) or m.group(1)
    rel = "sponsored noopener" if "ref=" in url else "noopener"  # קישור שותפים
    return (f'<a class="btn btn-2 go-btn" href="https://{url}" target="_blank" rel="{rel}" dir="ltr">{lab}'
            '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></a>')
for _f in SITE.glob("*.html"):
    _t = _f.read_text()
    if "⟦go:" not in _t:
        continue
    _t = _re.sub(r"<script.*?</script>|<title>.*?</title>|<template.*?</template>|<[^>]*⟦go:[^>]*>", lambda m: _GO.sub(_go_plain, m.group(0)), _t, flags=_re.S)
    _f.write_text(_GO.sub(_go_btn, _t))

# שכבת SEO (canonical, שיתוף, נתונים מובנים, sitemap) – תמיד בסוף הבנייה
import runpy as _runpy
_runpy.run_path(str(Path(__file__).resolve().parents[1] / "seo" / "seo_build.py"), run_name="__main__")
