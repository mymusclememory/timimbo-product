// Cookie notice for Google Analytics (Consent Mode v2).
// The page's head sets the default: analytics off in the EEA, UK and Switzerland until someone accepts,
// on elsewhere until someone declines. This script asks once, remembers the answer in localStorage
// (tm-consent: granted or denied) and adds a "Cookie settings" link to the footer to change it.
(function () {
  var KEY = 'tm-consent';
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    if (window.gtag) gtag('consent', 'update', { analytics_storage: v });
  }

  var css = '.ck{position:fixed;left:16px;right:16px;bottom:16px;z-index:1000;max-width:560px;margin:0 auto;' +
    'background:#161B22;color:#EDF1F7;border:1px solid #2A3340;border-radius:14px;padding:16px 18px;' +
    'box-shadow:0 18px 40px -16px rgba(0,0,0,.6);font:400 15px/1.5 Inter,system-ui,sans-serif;' +
    'display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px}' +
    '.ck p{margin:0;flex:1 1 260px;color:#C9D1DD}' +
    '.ck-b{display:flex;gap:8px;flex:0 0 auto}' +
    '.ck button{font:600 15px Inter,system-ui,sans-serif;min-height:44px;padding:0 18px;border-radius:999px;cursor:pointer;border:1px solid #2A3340;background:transparent;color:#EDF1F7}' +
    '.ck button.ok{background:#EDF1F7;color:#0D1015;border-color:#EDF1F7}' +
    '.ck button:focus-visible,.ck-set:focus-visible{outline:2px solid #43C6E8;outline-offset:2px}' +
    '.ck-set{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;min-height:44px;text-decoration:none}' +
    '.ck-set:hover{text-decoration:underline}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var box;
  function show() {
    if (box) return;
    box = document.createElement('div');
    box.className = 'ck'; box.setAttribute('role', 'region'); box.setAttribute('aria-label', 'Cookie notice');
    box.innerHTML = '<p>This site uses Google Analytics cookies to see which work people view. No ads, and no data is sold.</p>' +
      '<div class="ck-b"><button type="button" class="no">Decline</button><button type="button" class="ok">Accept</button></div>';
    box.querySelector('.ok').onclick = function () { set('granted'); close(); };
    box.querySelector('.no').onclick = function () { set('denied'); close(); };
    document.body.appendChild(box);
  }
  function close() { if (box) { box.remove(); box = null; } }

  function init() {
    if (!get()) show();
    var spot = document.querySelector('footer .fl') || document.querySelector('footer .wrap');
    if (spot) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'ck-set'; b.textContent = 'Cookie settings';
      b.onclick = show;
      spot.appendChild(b);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
