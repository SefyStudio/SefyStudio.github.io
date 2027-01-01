// SefyStudio site: Sefy on the home page, copy email, current year. No tracking, no cookies.
(function () {
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Sefy looks at the pointer and ducks behind the page when poked
  var hero = document.querySelector('.hero'), eyes = document.querySelector('.sefy .eyes'), poke = document.querySelector('.poke');
  if (hero && eyes && poke) {
    if (matchMedia('(hover: hover) and (prefers-reduced-motion: no-preference)').matches) {
      hero.addEventListener('pointermove', function (e) {
        var r = poke.getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2), d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 260);
        eyes.style.transform = 'translate(' + (dx / d * 30 * k - 8).toFixed(1) + 'px,' + (dy / d * 20 * k).toFixed(1) + 'px)';
      });
      hero.addEventListener('pointerleave', function () { eyes.style.transform = ''; });
    }
    poke.addEventListener('click', function () {
      hero.classList.add('duck');
      setTimeout(function () { hero.classList.remove('duck'); }, 750);
    });
  }

  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var text = b.getAttribute('data-copy'), label = b.textContent;
      var done = function () { b.textContent = b.getAttribute('data-done') || 'Copied'; setTimeout(function () { b.textContent = label; }, 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () { location.href = 'mailto:' + text; });
      else location.href = 'mailto:' + text;
    });
  });
})();
