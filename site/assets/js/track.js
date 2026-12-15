/* מעקב אנונימי: צפיות בעמודים (מאמרים, פרקי מדריך וקורס, סקילים) והורדות של סקילים.
   נשמר בטבלת events ב-Supabase. מזהה אקראי בדפדפן, בלי שם ובלי מייל (אם המשתמש מחובר נשמר גם המזהה שלו). */
(function () {
  var CFG = window.FA_AUTH || {};
  if (!CFG.url || /^(localhost|127\.)/.test(location.hostname)) return;
  try { if (self !== top && top.location.host === location.host) return; } catch (e) {}
  var ref = CFG.url.split('//')[1].split('.')[0];

  function vid() {
    try {
      var v = localStorage.getItem('fa_vid');
      if (!v) { v = (crypto.randomUUID ? crypto.randomUUID() : String(Math.random()).slice(2) + Date.now()); localStorage.setItem('fa_vid', v); }
      return v;
    } catch (e) { return 'anon-' + String(Math.random()).slice(2, 12); }
  }
  function token() {
    try { var s = JSON.parse(localStorage.getItem('sb-' + ref + '-auth-token')); return s && s.access_token; } catch (e) { return null; }
  }
  function slug() { return (location.pathname.replace(/\/+$/, '').split('/').pop() || 'index').replace(/\.html$/, ''); }
  function send(event, item) {
    var body = { event: event, path: slug(), item: item || null, visitor: vid(), referrer: (document.referrer || '').slice(0, 200) || null };
    try {
      fetch(CFG.url + '/rest/v1/events', {
        method: 'POST', keepalive: true,
        headers: { 'Content-Type': 'application/json', apikey: CFG.key, Authorization: 'Bearer ' + (token() || CFG.key), Prefer: 'return=minimal' },
        body: JSON.stringify(body)
      }).catch(function () {});
    } catch (e) {}
  }

  // צפייה: פעם אחת לכל עמוד בכל 30 דקות (רענון לא סופר שוב)
  var k = 'fa_pv_' + slug(), now = Date.now(), last = 0;
  try { last = +sessionStorage.getItem(k) || 0; sessionStorage.setItem(k, now); } catch (e) {}
  if (now - last > 30 * 60 * 1000) send('view');

  // הורדה: לחיצה על קישור הורדה או על קובץ ZIP. הפריט הוא שם עמוד הסקיל.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[download], a[href$=".zip"]');
    if (a) send('download', slug());
  }, true);
})();
