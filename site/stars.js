/* Twinkling stars behind the home page title: about 20 frames a second, only while on screen. */
(function () {
  var c = document.getElementById('stars');
  if (!c) return;
  var x = c.getContext('2d'), stars = [], t = 0, last = 0, visible = true;
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function draw() {
    x.clearRect(0, 0, c.width, c.height);
    x.fillStyle = '#FFE9B0';
    stars.forEach(function (s) {
      x.globalAlpha = 0.35 + 0.65 * Math.abs(Math.sin(t + s.p));
      x.beginPath(); x.arc(s.x, s.y, s.r * devicePixelRatio, 0, 6.29); x.fill();
    });
    x.globalAlpha = 1;
  }
  function size() {
    c.width = c.offsetWidth * devicePixelRatio; c.height = c.offsetHeight * devicePixelRatio; stars = [];
    for (var i = 0; i < 160; i++) stars.push({ x: Math.random() * c.width, y: Math.random() * c.height, r: Math.random() * 1.6 + 0.3, p: Math.random() * 6.28 });
    draw();
  }
  function loop(now) {
    if (!visible) return;
    if (now - last > 48) { t += (last ? Math.min(now - last, 100) : 0) * 0.001; last = now; draw(); }
    requestAnimationFrame(loop);
  }
  size(); addEventListener('resize', size);
  if (still) return;
  if ('IntersectionObserver' in window) {
    visible = false;
    new IntersectionObserver(function (e) {
      var was = visible; visible = e[0].isIntersecting;
      if (visible && !was) { last = 0; requestAnimationFrame(loop); }
    }).observe(c);
  } else requestAnimationFrame(loop);
})();
