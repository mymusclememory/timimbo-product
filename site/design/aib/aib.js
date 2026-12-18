// AIB case study: a reading progress bar and a light parallax on the hero image only.
// Nothing moves for visitors who ask for reduced motion; the progress bar still tracks.
(function () {
  var bar = document.querySelector('.aib-progress span');
  var hero = document.querySelector('.aib-hero-img img');
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ticking = false;
  function update() {
    ticking = false;
    var max = document.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, scrollY / max) : 0) + ')';
    if (hero && !still) {
      var r = hero.parentNode.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) { var lim = r.height * 0.06, t = Math.max(-lim, Math.min(lim, -r.top * 0.15)); hero.style.transform = 'translate3d(0,' + Math.round(t) + 'px,0) scale(1.15)'; }
    }
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  addEventListener('resize', update);
  update();
})();
