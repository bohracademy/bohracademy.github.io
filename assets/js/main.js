(() => {
  const nav = document.querySelector('[data-nav]');
  const menuBtn = document.querySelector('[data-menu-btn]');

  // Sticky nav background
  const onScroll = () => nav.classList.toggle('is-stuck', window.scrollY > 40);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Mobile menu
  menuBtn.addEventListener('click', () => {
    const open = nav.classList.toggle('menu-open');
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  document.querySelectorAll('[data-menu] a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('menu-open');
    menuBtn.setAttribute('aria-expanded', 'false');
  }));

  // Reveal on scroll (staggered within a parent)
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        const siblings = [...e.target.parentElement.children].filter(c => c.classList.contains('reveal'));
        e.target.style.setProperty('--d', `${Math.min(siblings.indexOf(e.target), 5) * 0.08}s`);
        e.target.classList.add('is-in');
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(el => io.observe(el));
  } else {
    reveals.forEach(el => el.classList.add('is-in'));
  }


  // Grade-band tabs
  const tabs = [...document.querySelectorAll('[data-tab]')];
  const select = tab => {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', e => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      const next = tabs[(i + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length];
      select(next); next.focus();
    });
  });

  // Footer year
  const y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();

  // Country versions: the page says which one it is on <html data-region>
  const PAGE_REGION = document.documentElement.dataset.region; // unset on pages for every country

  // ---------- Country menu ----------
  // Remember an explicit choice so the home page stops auto-switching
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-region-link]');
    if (a) { try { localStorage.setItem('bohr-region', a.dataset.regionLink); } catch (_) { /* private mode */ } }
  });
  document.addEventListener('click', e => {
    document.querySelectorAll('[data-region-menu][open]').forEach(d => { if (!d.contains(e.target)) d.removeAttribute('open'); });
  });

  // On US-only pages, offer visitors from elsewhere their own country's page
  function detect() {
    try {
      const saved = localStorage.getItem('bohr-region');
      if (saved) return saved;
      const z = Intl.DateTimeFormat().resolvedOptions().timeZone || '';
      if (z.startsWith('Australia/')) return 'au';
      if (/^Europe\/(London|Belfast|Guernsey|Jersey|Isle_of_Man)$/.test(z)) return 'uk';
      if (/^America\/(Toronto|Montreal|Vancouver|Edmonton|Winnipeg|Regina|Halifax|Moncton|St_Johns|Whitehorse|Yellowknife|Iqaluit)/.test(z)) return 'ca';
    } catch (_) { /* ignore */ }
    return 'us';
  }
  const NAMES = { uk: 'the UK', au: 'Australia', ca: 'Canada' };
  const here = detect();
  if (PAGE_REGION === 'us' && location.pathname !== '/' && NAMES[here] && !sessionStorage.getItem('bohr-bar-closed')) {
    const bar = document.createElement('div');
    bar.className = 'region-bar';
    // Same page for their country, if there is one; otherwise their country's home page
    const alt = document.querySelector(`link[rel="alternate"][hreflang="en-${here === 'uk' ? 'GB' : here.toUpperCase()}"]`);
    const target = alt ? new URL(alt.href).pathname : `/${here}/`;
    bar.innerHTML = `<div class="wrap"><span>This page is for US students.</span><a href="${target}" data-region-link="${here}">See tutoring for students in ${NAMES[here]} →</a><button type="button" aria-label="Dismiss">&times;</button></div>`;
    bar.querySelector('button').addEventListener('click', () => { bar.remove(); try { sessionStorage.setItem('bohr-bar-closed', '1'); } catch (_) { /* ignore */ } });
    document.body.prepend(bar);
  }
})();
