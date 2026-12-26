(() => {
  const doc = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  doc.classList.add('js');

  /* Page-load sequence */
  const start = () => requestAnimationFrame(() => doc.classList.add('is-loaded'));
  const heroImg = document.querySelector('.hero-media img');
  if (heroImg && !heroImg.complete) {
    heroImg.addEventListener('load', start, { once: true });
    setTimeout(start, 1200); // never wait too long on slow connections
  } else {
    start();
  }

  /* Hero idle loop runs only while the hero is on screen and the tab is visible */
  document.querySelectorAll('.hero, .page-hero').forEach(hero => {
    if (reduceMotion) return;
    let onScreen = true;
    const sync = () => hero.classList.toggle('is-live', onScreen && !document.hidden);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([e]) => { onScreen = e.isIntersecting; sync(); }).observe(hero);
    }
    document.addEventListener('visibilitychange', sync);
    sync();
  });

  /* Header: solid background after scrolling */
  const header = document.querySelector('.site-header');
  const mobileSupport = document.querySelector('.mobile-support');
  // The navbar eases toward its scrolled shape: each frame it moves part of the way to the target,
  // so a big mouse-wheel jump still turns into a soft, continuous change.
  let navP = 0, navTarget = 0, navRaf = 0;
  const RANGE = 220;
  const stepNav = () => {
    navP += (navTarget - navP) * (reduceMotion ? 1 : 0.14);
    if (Math.abs(navTarget - navP) < 0.002) navP = navTarget;
    const e = navP * navP * (3 - 2 * navP);
    header.style.setProperty('--p', e.toFixed(4));
    header.classList.toggle('is-scrolled', e > .42);
    navRaf = navP === navTarget ? 0 : requestAnimationFrame(stepNav);
  };
  const paint = () => {
    const y = window.scrollY;
    if (header) {
      navTarget = Math.min(1, Math.max(0, y / RANGE));
      if (!navRaf) navRaf = requestAnimationFrame(stepNav);
    }
    mobileSupport && mobileSupport.classList.toggle('is-on', y > window.innerHeight * 0.6);
  };
  const onScroll = paint;
  paint();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* Mobile menu */
  const toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    const close = () => { doc.classList.remove('menu-open'); toggle.setAttribute('aria-expanded', 'false'); };
    toggle.addEventListener('click', () => {
      const open = doc.classList.toggle('menu-open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    document.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', close));
    document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  }

  /* Scroll reveal */
  const revealables = document.querySelectorAll('.reveal, .reveal-img');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) { entry.target.classList.add('is-visible'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });
    revealables.forEach(el => io.observe(el));
  } else {
    revealables.forEach(el => el.classList.add('is-visible'));
  }

  /* Count-up stats */
  const counters = document.querySelectorAll('[data-count]');
  const isEn = doc.lang === 'en';
  const fmt = (n, latin) => n.toLocaleString(isEn || latin ? 'en-US' : 'ar-EG');
  const runCount = el => {
    const target = Number(el.dataset.count);
    const prefix = el.dataset.prefix || '';
    const suffix = el.dataset.suffix || '';
    if (reduceMotion) { el.textContent = prefix + fmt(target, el.dataset.latin) + suffix; return; }
    const t0 = performance.now(), dur = 1600;
    const tick = now => {
      const p = Math.min(1, (now - t0) / dur);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = prefix + fmt(Math.round(target * eased), el.dataset.latin) + suffix;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  counters.forEach(el => {
    if (el.hasAttribute('data-observe') && 'IntersectionObserver' in window && !reduceMotion) {
      el.textContent = (el.dataset.prefix || '') + fmt(0, el.dataset.latin);
      const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); setTimeout(() => runCount(el), 250); } }, { threshold: .6 });
      io.observe(el);
    } else setTimeout(() => runCount(el), el.closest('.hero') ? 900 : 0);
  });

  /* Timeline line fills as you scroll */
  const timeline = document.querySelector('.timeline');
  if (timeline && !reduceMotion) {
    const fill = timeline.querySelector('.line-fill');
    const update = () => {
      const r = timeline.getBoundingClientRect();
      const vh = window.innerHeight;
      const p = Math.min(1, Math.max(0, (vh * 0.7 - r.top) / r.height));
      fill.style.setProperty('--progress', p.toFixed(3));
    };
    update();
    window.addEventListener('scroll', update, { passive: true });
  } else if (timeline) {
    timeline.querySelector('.line-fill').style.setProperty('--progress', 1);
  }

  /* Video thumbnails: fall back to a titled card if the image can't load */
  document.querySelectorAll('.video img, .top-feat-img img').forEach(img => {
    const fail = () => { const v = img.closest('.video'); if (v) v.classList.add('no-thumb'); };
    const useFallback = () => {
      if (img.dataset.fallback && img.src !== img.dataset.fallback) { img.src = img.dataset.fallback; return true; }
      return false;
    };
    // maxresdefault is missing for some videos: YouTube then sends a tiny 120px placeholder or an error
    img.addEventListener('load', () => { if (img.naturalWidth <= 120) useFallback() || fail(); });
    img.addEventListener('error', () => { useFallback() || fail(); });
    if (img.complete && img.naturalWidth === 0) useFallback() || fail();
  });

  /* Video modal (YouTube loads only after a click) */
  const modal = document.querySelector('.modal');
  let lastFocus = null;
  let ytApi = null;
  const loadYT = () => ytApi || (ytApi = new Promise(res => {
    if (window.YT && window.YT.Player) return res(window.YT);
    const prev = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = () => { prev && prev(); res(window.YT); };
    const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; document.head.appendChild(s);
  }));
  const openVideo = (id, title, list, index) => {
    if (!modal) { window.open(list ? 'https://www.youtube.com/playlist?list=' + list : 'https://www.youtube.com/watch?v=' + id, '_blank', 'noopener'); return; }
    lastFocus = document.activeElement;
    const frame = modal.querySelector('.modal-frame');
    if (list && index != null && index !== '') {
      // Start a playlist at a given item: the IFrame API takes a zero-based index
      frame.innerHTML = '<div class="yt-slot"></div>';
      loadYT().then(YT => {
        new YT.Player(frame.querySelector('.yt-slot'), {
          host: 'https://www.youtube-nocookie.com', width: '100%', height: '100%',
          playerVars: { rel: 0, playsinline: 1 },
          events: { onReady: e => e.target.loadPlaylist({ listType: 'playlist', list, index: Number(index) }) }
        });
      });
    } else {
      frame.innerHTML =
        `<iframe src="https://www.youtube-nocookie.com/embed/${list ? 'videoseries?list=' + list + '&' : id + '?'}autoplay=1&rel=0" title="${title.replace(/"/g, '&quot;')}" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
    }
    modal.querySelector('.modal-title').textContent = title;
    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    modal.querySelector('.modal-close').focus();
  };
  const closeVideo = () => {
    if (!modal || !modal.classList.contains('is-open')) return;
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    setTimeout(() => { modal.querySelector('.modal-frame').innerHTML = ''; }, 400);
    lastFocus && lastFocus.focus();
  };
  document.addEventListener('click', e => {
    const trigger = e.target.closest('[data-video]');
    if (trigger) { e.preventDefault(); openVideo(trigger.dataset.video, trigger.dataset.title || '', trigger.dataset.list, trigger.dataset.index); }
    if (e.target.closest('.modal-close, .modal-backdrop')) closeVideo();
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') closeVideo();
    if (e.key === 'Tab' && modal && modal.classList.contains('is-open')) {
      // keep focus inside the dialog
      const f = modal.querySelectorAll('button, iframe');
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* Works filters */
  const filters = document.querySelectorAll('.filter');
  const works = document.querySelectorAll('.work[data-cat]');
  const status = document.querySelector('.filter-status');
  filters.forEach(btn => btn.addEventListener('click', () => {
    const cat = btn.dataset.filter;
    filters.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
    let shown = 0;
    works.forEach(w => {
      const match = cat === 'all' || w.dataset.cat === cat;
      w.classList.toggle('is-hidden', !match);
      if (match) {
        shown++;
        if (!reduceMotion) {
          w.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }],
            { duration: 450, delay: Math.min(shown, 8) * 40, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'backwards' });
        }
      }
    });
    if (status) status.textContent = isEn ? `${shown} works` : `عدد الأعمال: ${shown}`;
  }));

  /* Copy bio (press kit) */
  const toast = document.querySelector('.toast');
  document.querySelectorAll('[data-copy]').forEach(btn => btn.addEventListener('click', async () => {
    const text = document.getElementById(btn.dataset.copy).innerText.trim();
    try { await navigator.clipboard.writeText(text); } catch (_) {
      const t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select();
      document.execCommand('copy'); t.remove();
    }
    if (toast) { toast.textContent = isEn ? 'Bio copied' : 'تم نسخ النبذة'; toast.classList.add('is-on'); setTimeout(() => toast.classList.remove('is-on'), 1800); }
  }));

  /* Contact form: open the message ready in Gmail (the mailto action stays as a fallback without JS) */
  const gform = document.querySelector('form[data-gmail]');
  if (gform) {
    gform.addEventListener('submit', e => {
      e.preventDefault();
      const v = id => (gform.querySelector('#' + id) || {}).value || '';
      const subject = `${v('f-type')} | ${v('f-name')}`;
      const body = `${v('f-msg')}\n\n${v('f-name')}\n${v('f-email')}`;
      const url = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + encodeURIComponent(gform.dataset.gmail) +
        '&su=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      const win = window.open(url, '_blank', 'noopener');
      if (!win) window.location.href = url;
    });
  }

  /* Footer year */
  const year = document.querySelector('[data-year]');
  if (year) year.textContent = new Date().getFullYear();
})();

/* Playlist sheets */
(() => {
  let current = null, opener = null;
  const focusables = el => [...el.querySelectorAll('button, a[href]')].filter(n => !n.disabled);
  const open = (sheet, from) => {
    current = sheet; opener = from;
    sheet.classList.add('is-open'); sheet.setAttribute('aria-hidden', 'false');
    document.body.classList.add('sheet-open');
    sheet.querySelector('.sheet-panel').scrollTop = 0;
    setTimeout(() => sheet.querySelector('.sheet-close').focus(), 60);
  };
  const close = () => {
    if (!current) return;
    current.classList.remove('is-open'); current.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('sheet-open');
    if (opener) opener.focus();
    current = null;
  };
  document.addEventListener('click', e => {
    const t = e.target.closest('[data-sheet]');
    if (t) { const s = document.getElementById(t.dataset.sheet); if (s) open(s, t); return; }
    if (current && e.target.closest('[data-close]')) close();
  });
  document.addEventListener('keydown', e => {
    if (!current) return;
    const vm = document.querySelector('.modal.is-open');
    if (vm) return;
    if (e.key === 'Escape') { close(); return; }
    if (e.key === 'Tab') {
      const f = focusables(current.querySelector('.sheet-panel'));
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  }, true);
})();

/* Most watched strip: slow auto-scroll, plus drag, swipe, wheel and arrow buttons */
(() => {
  const mq = document.querySelector('.marquee');
  if (!mq) return;
  const track = mq.querySelector('.marquee-track');
  const rtl = document.documentElement.dir === 'rtl';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Scroll in plain LTR coordinates; in Arabic the track is laid out right-to-left with row-reverse.
  mq.setAttribute('dir', 'ltr');
  mq.classList.add('is-js');
  if (rtl) { mq.classList.add('is-rtl'); track.setAttribute('dir', 'rtl'); }
  // The hidden duplicate set becomes reachable by scrolling, but stays out of the tab order and screen readers.
  let half = 0, max = 0, visible = false, hover = false, dragging = false, holdUntil = 0, smoothUntil = 0, last = 0;
  const measure = () => { half = track.scrollWidth / 2; max = mq.scrollWidth - mq.clientWidth; };
  const wrap = () => {
    if (half <= 0) return;
    if (mq.scrollLeft <= 1) mq.scrollLeft += half;
    else if (mq.scrollLeft >= max - 1) mq.scrollLeft -= half;
  };
  const start = () => { measure(); mq.scrollLeft = rtl ? max - 1 : 1; wrap(); };
  window.addEventListener('load', start);
  setTimeout(start, 60);
  window.addEventListener('resize', () => { const r = half ? mq.scrollLeft / (half * 2) : 0; measure(); mq.scrollLeft = r * half * 2; });
  const hold = ms => { holdUntil = performance.now() + ms; };
  mq.addEventListener('mouseenter', () => { hover = true; });
  mq.addEventListener('mouseleave', () => { hover = false; });
  mq.addEventListener('focusin', () => hold(6000));
  mq.addEventListener('wheel', () => hold(2500), { passive: true });
  mq.addEventListener('touchstart', () => hold(4000), { passive: true });
  // Mouse drag
  let downX = 0, startLeft = 0, moved = 0;
  mq.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    dragging = true; moved = 0; downX = e.clientX; startLeft = mq.scrollLeft;
  });
  window.addEventListener('pointermove', e => {
    if (!dragging) return;
    const dx = e.clientX - downX; moved = Math.max(moved, Math.abs(dx));
    if (moved > 4) mq.classList.add('is-dragging');
    mq.scrollLeft = startLeft - dx; wrap(); startLeft = mq.scrollLeft + dx;
  });
  window.addEventListener('pointerup', () => { if (!dragging) return; dragging = false; hold(2500); setTimeout(() => mq.classList.remove('is-dragging'), 0); });
  mq.addEventListener('click', e => { if (moved > 4) { e.preventDefault(); e.stopPropagation(); moved = 0; } }, true);
  // Arrow buttons
  document.querySelectorAll('[data-mq]').forEach(b => b.addEventListener('click', () => {
    const card = mq.querySelector('.work');
    const step = card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(card).marginInlineEnd || 0) : 320;
    wrap(); hold(5000); smoothUntil = performance.now() + 700;
    mq.scrollBy({ left: b.dataset.mq === 'left' ? -step : step, behavior: 'smooth' });
  }));
  if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0 }).observe(mq);
  else visible = true;
  // Auto-scroll: one full set every ~90 seconds, the same pace as before
  let acc = 0;
  const tick = t => {
    const dt = last ? Math.min(64, t - last) : 16; last = t;
    if (!reduce && visible && !hover && !dragging && t > holdUntil && half > 0) {
      acc += (half / 90000) * dt;
      const whole = Math.trunc(acc);
      if (whole) { mq.scrollLeft += rtl ? -whole : whole; acc -= whole; }
    }
    if (!dragging && t > smoothUntil) wrap();
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
})();

/* Analytics: count key clicks as GoatCounter events (they show up in the dashboard next to the pages) */
(() => {
  const lang = document.documentElement.lang === 'en' ? 'en' : 'ar';
  const send = (name, title) => {
    const gc = window.goatcounter;
    if (gc && gc.count) gc.count({ path: name + '-' + lang, title: title || name, event: true });
  };
  const rules = [
    [/youtube\.com\/channel\/[^/]+\/join/, 'click-membership'],
    [/gofundme\.com/, 'click-donate'],
    [/youtube\.com\/(@|channel)/, 'click-youtube'],
    [/youtube\.com\/playlist/, 'click-playlist-youtube'],
    [/facebook\.com/, 'click-facebook'],
    [/mail\.google\.com|^mailto:/, 'click-email'],
  ];
  document.addEventListener('click', e => {
    const video = e.target.closest('[data-video], [data-list]');
    if (video) {
      const t = video.dataset.title || '';
      // Path carries the video or playlist id so the admin page can count plays per clip
      if (video.dataset.video) send('play-' + video.dataset.video, t);
      else send('play-list-' + video.dataset.list, t);
      return;
    }
    const a = e.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href');
    const hit = rules.find(([re]) => re.test(href));
    if (hit) send(hit[1], (a.textContent || '').trim().slice(0, 60));
  }, true);
  document.addEventListener('submit', e => { if (e.target.closest('form')) send('send-message', 'Contact form'); }, true);
})();

/* Latest clips switcher: rotates every 10s, pauses on hover/focus, no auto-rotate with reduced motion */
(() => {
  document.querySelectorAll('[data-switcher]').forEach(root => {
    const slides = [...root.querySelectorAll('.nc-slide')];
    const tabs = [...root.querySelectorAll('.nc-tab')];
    const copies = [...root.querySelectorAll('.nc-copy')];
    const auto = !matchMedia('(prefers-reduced-motion: reduce)').matches;
    let i = 0, timer = null, paused = false;
    const show = n => {
      i = n;
      slides.forEach((s, k) => { const on = k === n; s.classList.toggle('is-on', on); s.toggleAttribute('inert', !on); on ? s.removeAttribute('aria-hidden') : s.setAttribute('aria-hidden', 'true'); });
      tabs.forEach((t, k) => { t.classList.toggle('is-on', k === n); t.classList.toggle('is-next', k === (n + 1) % tabs.length); t.style.order = (k - n + tabs.length) % tabs.length; const bar = t.querySelector('.nc-bar'); bar.style.animation = 'none'; void bar.offsetWidth; bar.style.animation = ''; });
      copies.forEach((c, k) => { c.hidden = k !== n; c.classList.toggle('is-on', k === n); });
      schedule();
    };
    const schedule = () => { clearTimeout(timer); if (auto && !paused) timer = setTimeout(() => show((i + 1) % slides.length), 10000); };
    const pause = v => { paused = v; root.classList.toggle('is-paused', v); if (v) clearTimeout(timer); else schedule(); };
    if (auto) root.setAttribute('data-auto', '');
    tabs.forEach((t, k) => t.addEventListener('click', () => { show(k); const next = tabs.find(x => x.classList.contains('is-next')); if (next) next.focus({ preventScroll: true }); }));
    root.addEventListener('mouseenter', () => pause(true));
    root.addEventListener('mouseleave', () => pause(false));
    root.addEventListener('focusin', () => pause(true));
    root.addEventListener('focusout', e => { if (!root.contains(e.relatedTarget)) pause(false); });
    new IntersectionObserver(([e]) => { if (e.isIntersecting) show(i); else clearTimeout(timer); }).observe(root);
  });
})();
