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
  // Remember an explicit choice so the country bar follows the visitor's choice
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
  if (PAGE_REGION === 'us' && NAMES[here] && !sessionStorage.getItem('bohr-bar-closed')) {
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

// Keep the existing WhatsApp links as a fallback for browsers without dialogs.
(() => {
  const triggers = document.querySelectorAll('a.btn[href^="https://wa.me/"]');
  if (!triggers.length || !window.HTMLDialogElement?.prototype.showModal) return;

  // Keep city time zones rather than fixed offsets, including areas without DST.
  const markets = {
    us: { name: 'United States', zones: {
      'America/New_York': 'Eastern (EST/EDT) · New York',
      'America/Chicago': 'Central (CST/CDT) · Chicago',
      'America/Denver': 'Mountain (MST/MDT) · Denver',
      'America/Phoenix': 'Arizona (MST) · Phoenix',
      'America/Los_Angeles': 'Pacific (PST/PDT) · Los Angeles',
      'America/Anchorage': 'Alaska · Anchorage',
      'America/Adak': 'Aleutian Islands · Adak',
      'Pacific/Honolulu': 'Hawaii · Honolulu'
    }},
    uk: { name: 'United Kingdom', zones: {
      'Europe/London': 'UK (GMT/BST) · London'
    }},
    ca: { name: 'Canada', zones: {
      'America/St_Johns': 'Newfoundland · St. John’s',
      'America/Halifax': 'Atlantic · Halifax',
      'America/Toronto': 'Eastern (EST/EDT) · Toronto',
      'America/Winnipeg': 'Central · Winnipeg',
      'America/Regina': 'Saskatchewan · Regina',
      'America/Edmonton': 'Mountain · Edmonton',
      'America/Vancouver': 'Pacific · Vancouver',
      'America/Whitehorse': 'Yukon · Whitehorse',
      'America/Dawson_Creek': 'Northeast BC · Dawson Creek',
      'America/Blanc-Sablon': 'Lower North Shore · Blanc-Sablon'
    }},
    au: { name: 'Australia', zones: {
      'Australia/Sydney': 'Sydney, Melbourne, Canberra',
      'Australia/Brisbane': 'Brisbane · Queensland',
      'Australia/Adelaide': 'Adelaide · South Australia',
      'Australia/Darwin': 'Darwin · Northern Territory',
      'Australia/Perth': 'Perth · Western Australia',
      'Australia/Hobart': 'Hobart · Tasmania',
      'Australia/Broken_Hill': 'Broken Hill',
      'Australia/Eucla': 'Eucla',
      'Australia/Lord_Howe': 'Lord Howe Island'
    }}
  };
  const aliases = {
    'Australia/Melbourne': 'Australia/Sydney', 'Australia/Canberra': 'Australia/Sydney',
    'Australia/Lindeman': 'Australia/Brisbane', 'America/Montreal': 'America/Toronto',
    'America/Iqaluit': 'America/Toronto', 'America/Moncton': 'America/Halifax',
    'America/Detroit': 'America/New_York', 'America/Indianapolis': 'America/New_York',
    'America/Indiana/Indianapolis': 'America/New_York', 'America/Boise': 'America/Denver'
  };
  const device = Intl.DateTimeFormat().resolvedOptions().timeZone;
  const localZone = aliases[device] || device;
  const detected = Object.keys(markets).find(key => Object.hasOwn(markets[key].zones, localZone));
  const region = document.documentElement.dataset.region;
  const initialMarket = detected || (Object.hasOwn(markets, region) ? region : 'us');

  const dialog = document.createElement('dialog');
  dialog.className = 'demo';
  dialog.id = 'demo-request';
  dialog.setAttribute('aria-labelledby', 'demo-title');
  dialog.innerHTML = `
    <form class="demo__form" autocomplete="off">
      <button class="demo__close" type="button" aria-label="Close demo request">×</button>
      <header>
        <p class="demo__tag">1:1 online lesson · 40 minutes</p>
        <h2 class="demo__title" id="demo-title">Request a <em>free demo</em></h2>
      </header>
      <div class="demo__grid">
        <label class="field"><span>Grade or year</span><select name="grade" required></select></label>
        <label class="field"><span>Course or topic <i>Optional</i></span>
          <input name="course" placeholder="e.g. AP Chemistry" maxlength="70">
        </label>
        <fieldset class="demo__subjects field--full">
          <legend>Subjects <small>Choose one or more</small></legend>
          <div class="demo__choices">
            ${['Math', 'Science', 'Physics', 'Chemistry', 'Biology'].map(subject =>
              '<label><input type="checkbox" name="subject" value="' + subject + '"><span>' + subject + '</span></label>'
            ).join('')}
          </div>
        </fieldset>
        <label class="field"><span>Country</span><select name="country" required></select></label>
        <label class="field"><span>Time zone</span><select name="zone" required></select></label>
        <p class="demo__clock field--full" aria-live="polite"></p>
        <label class="field field--full"><span>Preferred time <i>Optional</i></span>
          <input name="when" placeholder="e.g. Tue after 5 pm" maxlength="60">
        </label>
      </div>
      <div class="demo__actions">
        <button type="submit" value="whatsapp" class="btn btn--accent demo__submit">Use WhatsApp</button>
        <button type="submit" value="email" class="btn btn--ink demo__email">Use email</button>
      </div>
      <p class="demo__note">Review the draft and press Send in WhatsApp or your email app. We’ll reply to confirm a time.</p>
      <div class="demo__fallback" hidden>
        <label class="field"><span>App didn’t open? Copy this to hello@bohracademy.com</span>
          <textarea readonly rows="6"></textarea>
        </label>
      </div>
    </form>`;
  document.body.append(dialog);
  const form = dialog.querySelector('form');
  const { grade, country, zone, course, when } = form.elements;
  const subjects = Array.from(form.querySelectorAll('[name="subject"]'));
  const clock = form.querySelector('.demo__clock');
  for (const [key, market] of Object.entries(markets)) country.add(new Option(market.name, key));

  function showTime() {
    if (!zone.value) {
      clock.textContent = 'Choose the city or time zone that matches your local time.';
      return;
    }
    try {
      const now = new Intl.DateTimeFormat('en-US', {
        timeZone: zone.value, weekday: 'short', hour: 'numeric', minute: '2-digit', timeZoneName: 'short'
      }).format(new Date());
      clock.textContent = 'Local time now · ' + now;
    } catch {
      clock.textContent = zone.selectedOptions[0].text;
    }
  }

  function setMarket() {
    const key = country.value;
    const year = key === 'uk' || key === 'au';
    const level = year ? 'Year' : 'Grade';
    const previous = grade.value;
    grade.replaceChildren(new Option('Choose ' + level.toLowerCase(), ''));
    for (let n = year ? 7 : 6; n <= (key === 'uk' ? 13 : 12); n++) grade.add(new Option(level + ' ' + n, level + ' ' + n));
    if ([...grade.options].some(o => o.value === previous)) grade.value = previous;
    subjects[0].nextElementSibling.textContent = year ? 'Maths' : 'Math';

    zone.replaceChildren(new Option('Choose time zone', ''));
    for (const [id, label] of Object.entries(markets[key].zones)) zone.add(new Option(label, id));
    if (key === detected) zone.value = localZone;
    else if (zone.options.length === 2) zone.selectedIndex = 1;
    showTime();
  }

  function validateSubjects() {
    subjects[0].setCustomValidity(subjects.some(s => s.checked) ? '' : 'Please choose at least one subject.');
  }
  country.addEventListener('change', setMarket);
  zone.addEventListener('change', showTime);
  subjects.forEach(s => s.addEventListener('change', validateSubjects));
  const fallback = form.querySelector('.demo__fallback');
  const draft = fallback.querySelector('textarea');
  function clearDraft() {
    draft.value = '';
    fallback.hidden = true;
  }
  form.addEventListener('input', clearDraft);
  let destination, timer, opener;
  for (const link of triggers) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.setAttribute('aria-controls', dialog.id);
    link.addEventListener('click', event => {
      event.preventDefault();
      opener = link.closest('[data-menu]') ? document.querySelector('[data-menu-btn]') : link;
      destination = new URL(link.href);
      country.value = initialMarket;
      setMarket();
      const slug = location.pathname.split('/').filter(Boolean).pop() || '';
      const match = slug.match(/^(ap|online)-(maths?|algebra|calculus|statistics|physics|chemistry|biology|science)-tutor$/);
      if (match) {
        const topic = match[2];
        const target = /^(maths?|algebra|calculus|statistics)$/.test(topic) ? 'math' : topic;
        subjects.find(s => s.value.toLowerCase() === target).checked = true;
        if (topic === 'algebra' || topic === 'calculus') course.value = topic[0].toUpperCase() + topic.slice(1);
        if (match[1] === 'ap') course.value = 'AP ' + topic[0].toUpperCase() + topic.slice(1);
      }
      if (link.dataset.topic) {
        course.value = link.dataset.topic;
        if (slug === 'middle-school-math-science-tutor') subjects.find(s => s.value === 'Science').checked = true;
        if (slug === 'ap-tutor') subjects.find(s => s.value === 'Chemistry').checked = true;
      }
      validateSubjects();
      dialog.showModal();
      dialog.scrollTop = 0;
      document.documentElement.classList.add('has-dialog');
      timer = setInterval(showTime, 30000);
    });
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    const selected = subjects.filter(s => s.checked).map(s => s.nextElementSibling.textContent);
    const message = [
      "Hi Bohr Academy! I'd like to request a free 40-minute demo lesson.",
      'Level: ' + grade.value,
      'Subjects: ' + selected.join(', '),
      course.value.trim() && 'Course or topic: ' + course.value.trim(),
      'Country: ' + markets[country.value].name,
      'Time zone: ' + zone.selectedOptions[0].text + ' (' + zone.value + ')',
      when.value.trim() && 'Preferred local time: ' + when.value.trim(),
      'Lesson page: ' + location.pathname
    ].filter(Boolean).join('\n');
    draft.value = message;
    fallback.hidden = false;
    if (event.submitter?.value === 'email') {
      const subject = encodeURIComponent('Free 40-minute demo request');
      location.href = 'mailto:hello@bohracademy.com?subject=' + subject + '&body=' + encodeURIComponent(message);
    } else {
      destination.searchParams.set('text', message);
      window.open(destination.href, '_blank', 'noopener,noreferrer');
    }
  });
  dialog.querySelector('.demo__close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => {
    clearInterval(timer);
    document.documentElement.classList.remove('has-dialog');
    clearDraft();
    form.reset();
    destination = null;
    opener?.focus({ preventScroll: true });
  });
})();
