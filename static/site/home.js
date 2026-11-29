/* Concise homepage (proposal by Tunmise, 29 Nov 2026): arch that opens on scroll, moving-words ticker,
   campus photo swap and staggered reveals. Ported from the King's Portal concept site. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function ease(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }

  /* 1. The arch opens to full screen as you scroll through the hero */
  var hero = document.getElementById('kpHero');
  var frame = document.getElementById('kpPortal');
  var copy = document.getElementById('kpHeroCopy');
  var through = document.getElementById('kpThrough');
  var hdr = document.querySelector('.hdr');
  var ticking = false;

  function measure() {
    if (!hero) { return; }
    var h = hdr ? hdr.offsetHeight : 72;
    hero.style.setProperty('--hdr', h + 'px');
    var pin = hero.querySelector('.kp-hero__pin');
    if (copy && pin) {
      var y = window.scrollY;
      var bottom = copy.getBoundingClientRect().bottom - pin.getBoundingClientRect().top;
      if (y === 0 || bottom > 0) { hero.style.setProperty('--arch-top', Math.round(bottom + 28) + 'px'); }
    }
  }
  function update() {
    ticking = false;
    if (!hero || !frame || reduce.matches) { return; }
    var pinEl = hero.querySelector('.kp-hero__pin');
    if (pinEl && getComputedStyle(pinEl).position !== 'sticky') {
      /* short or landscape screens: the CSS turns the effect off, so leave the text alone */
      frame.style.setProperty('--p', '0');
      if (copy) { copy.style.opacity = ''; copy.style.transform = ''; copy.style.pointerEvents = ''; }
      return;
    }
    var vh = window.innerHeight;
    var r = hero.getBoundingClientRect();
    var h = hdr ? hdr.offsetHeight : 72;
    var total = r.height - (vh - h);
    var raw = total > 0 ? clamp((h - r.top) / total) : 0;
    var p = ease(clamp((raw - 0.04) / 0.55));
    frame.style.setProperty('--p', p.toFixed(4));
    if (copy) {
      var c = clamp(1 - raw / 0.16);
      copy.style.opacity = c.toFixed(3);
      copy.style.transform = 'translateY(' + (-(1 - c) * 40).toFixed(1) + 'px)';
      copy.style.pointerEvents = c < 0.4 ? 'none' : '';
    }
    if (through) {
      var t = clamp((raw - 0.6) / 0.2);
      through.style.opacity = t.toFixed(3);
      through.style.transform = 'translateY(' + ((1 - t) * 30).toFixed(1) + 'px)';
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  if (hero) {
    measure();
    if (document.fonts && document.fonts.ready) { document.fonts.ready.then(function () { measure(); update(); }); }
    window.addEventListener('resize', function () { measure(); update(); });
    window.addEventListener('scroll', onScroll, { passive: true });
    /* keyboard: if focus lands on a faded hero button, scroll back so it is visible */
    if (copy) { copy.addEventListener('focusin', function () { if (parseFloat(copy.style.opacity || '1') < 0.9) { window.scrollTo(0, Math.max(0, hero.offsetTop - (hdr ? hdr.offsetHeight : 72))); } }); }
    reduce.addEventListener('change', function () {
      if (reduce.matches && frame) { frame.style.setProperty('--p', '0'); if (copy) { copy.style.opacity = ''; copy.style.transform = ''; copy.style.pointerEvents = ''; } }
      update();
    });
    update();
  }

  /* 2. Fire video inside the arch (same files and pause button as before) */
  var video = document.getElementById('heroFire');
  var btn = document.getElementById('heroMotion');
  if (video && btn) {
    var phone = window.matchMedia('(max-width: 700px)');
    var paused = false, src = '';
    var conn = navigator.connection || {};
    var setBtn = function () {
      btn.setAttribute('aria-pressed', String(paused));
      btn.setAttribute('aria-label', paused ? 'Play background effect' : 'Pause background effect');
      btn.classList.toggle('is-paused', paused);
    };
    var sync = function () {
      if (reduce.matches || conn.saveData) {
        video.pause(); video.removeAttribute('src'); video.load(); src = ''; btn.hidden = true; return;
      }
      var want = phone.matches ? video.getAttribute('data-phone') : video.getAttribute('data-desktop');
      if (want !== src) { src = want; video.src = want; video.load(); }
      btn.hidden = false; setBtn();
      if (!paused) { video.play().catch(function () { btn.hidden = true; }); }
    };
    btn.addEventListener('click', function () {
      paused = !paused; setBtn();
      if (paused) { video.pause(); } else { video.play().catch(function () { btn.hidden = true; }); }
    });
    phone.addEventListener('change', sync);
    reduce.addEventListener('change', sync);
    if (document.readyState === 'complete') { setTimeout(sync, 400); } else { window.addEventListener('load', function () { setTimeout(sync, 400); }); }
  }

  /* 3. Moving words: pause and play */
  var tick = document.querySelector('.kp-ticker');
  var tbtn = tick && tick.querySelector('.kp-ticker__pause');
  if (tick && tbtn) {
    tbtn.addEventListener('click', function () {
      var p = tick.classList.toggle('paused');
      tbtn.setAttribute('aria-pressed', p ? 'true' : 'false');
      tbtn.setAttribute('aria-label', p ? 'Play the moving words' : 'Pause the moving words');
    });
  }

  /* 4. Campus photos: one campus at a time, up to five photos each */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[data-campus-tab]'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('[data-campus-panel]'));
  tabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      var id = tab.getAttribute('data-campus-tab');
      tabs.forEach(function (t) { t.setAttribute('aria-pressed', t === tab ? 'true' : 'false'); });
      panels.forEach(function (p) {
        var on = p.getAttribute('data-campus-panel') === id;
        p.hidden = !on;
        p.classList.remove('is-swap');
        if (on && !reduce.matches) { void p.offsetWidth; p.classList.add('is-swap'); }
      });
    });
  });

  /* 5. Staggered reveal for cards */
  var items = Array.prototype.slice.call(document.querySelectorAll('.kp-rv'));
  if (items.length && 'IntersectionObserver' in window && !reduce.matches) {
    doc.classList.add('js-kp');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) { return; }
        var sibs = Array.prototype.slice.call(e.target.parentNode.children);
        e.target.style.transitionDelay = (Math.max(0, sibs.indexOf(e.target)) % 6) * 0.07 + 's';
        e.target.classList.add('in');
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.1 });
    items.forEach(function (x) { io.observe(x); });
  }
})();
