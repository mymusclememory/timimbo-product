// BannerFactory case study: scroll-triggered animations.
// The HTML already shows every final frame, so with reduced motion (or no IntersectionObserver)
// this script does nothing and visitors see static, complete visuals.
(function () {
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  function onView(el, fn, threshold) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); fn(e.target); } });
    }, { threshold: threshold || 0.35 });
    io.observe(el);
  }

  // Step 1 (upload) and the before/after bars: CSS does the motion once .play is added.
  document.querySelectorAll('[data-step="upload"], .bv-ba').forEach(function (el) {
    el.classList.add('anim');
    onView(el, function (t) { t.classList.add('play'); });
  });

  // Step 2: type the headline, then the tagline.
  var type = document.querySelector('[data-step="type"]');
  if (type) {
    var fields = [].slice.call(type.querySelectorAll('.ty-txt'));
    fields.forEach(function (f) { f.textContent = ''; });
    onView(type, function () {
      var i = 0;
      (function next() {
        if (i >= fields.length) return;
        var f = fields[i], text = f.dataset.text, box = f.parentNode, n = 0;
        box.classList.add('on');
        var tick = setInterval(function () {
          n++; f.textContent = text.slice(0, n);
          if (n >= text.length) {
            clearInterval(tick);
            setTimeout(function () { if (i < fields.length - 1) box.classList.remove('on'); i++; next(); }, 380);
          }
        }, 60);
      })();
    });
  }

  // Step 3: every banner starts as the same master layout, then fans out to its own size.
  var stage = document.querySelector('.fan-stage');
  if (stage) {
    var L = JSON.parse(stage.dataset.layout);
    var parts = ['logo', 'head', 'prod', 'badge', 'cta'];
    var apply = function (b, spec) {
      b.style.cssText = spec.box + ';--i:' + b.style.getPropertyValue('--i');
      parts.forEach(function (k) { b.querySelector('.fe-' + k).style.cssText = spec[k]; });
    };
    var banners = [].slice.call(stage.querySelectorAll('.fan-b'));
    stage.classList.add('hold');
    stage.parentNode.parentNode.classList.add('anim');
    banners.forEach(function (b, i) {
      apply(b, L.master);
      b.style.left = (41.7 + i * 0.35) + '%'; b.style.top = (34.8 + i * 0.6) + '%';
    });
    void stage.offsetWidth;
    stage.classList.remove('hold');
    onView(stage, function () {
      setTimeout(function () {
        stage.parentNode.parentNode.classList.add('play');
        banners.forEach(function (b) { apply(b, L[b.dataset.size]); });
      }, 450);
    }, 0.4);
  }

  // Stat tiles: count up from zero.
  var stats = document.querySelector('.bv-stats');
  if (stats) {
    var nums = [].slice.call(stats.querySelectorAll('[data-count]'));
    nums.forEach(function (n) { n.textContent = '0'; });
    onView(stats, function () {
      var t0 = performance.now(), dur = 1200;
      (function frame(t) {
        var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        nums.forEach(function (n) { n.textContent = Math.round(e * +n.dataset.count); });
        if (p < 1) requestAnimationFrame(frame);
      })(t0);
    });
  }
})();
