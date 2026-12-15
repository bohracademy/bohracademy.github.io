(() => {
  const nav = document.querySelector('[data-nav]');
  const menuBtn = document.querySelector('[data-menu-btn]');
  const waFloat = document.querySelector('.wa-float');
  const cta = document.getElementById('contact');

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

  // Hide floating WhatsApp button when the main CTA is on screen
  if (cta && waFloat && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => waFloat.classList.toggle('is-hidden', e.isIntersecting), { threshold: 0.3 }).observe(cta);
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

  // ---------- Book a demo lecture ----------
  const WA = '917363025254';
  const SUBJECTS = ['Math', 'Physics', 'Chemistry', 'Biology', 'General / middle-school science', 'SAT Math', 'ACT Math', 'ACT Science', 'AP course', 'IB / IGCSE / A Level'];
  const opts = list => list.map(v => `<option>${v}</option>`).join('');
  const dlg = document.createElement('dialog');
  dlg.className = 'demo';
  dlg.setAttribute('aria-labelledby', 'demo-title');
  dlg.innerHTML = `
    <form class="demo__form" method="dialog" novalidate>
      <button type="button" class="demo__close" aria-label="Close" data-demo-close>&times;</button>
      <p class="eyebrow"><span class="eyebrow__num">→</span> Demo lecture</p>
      <h2 id="demo-title" class="demo__title">Book a <em>demo lecture</em></h2>
      <p class="demo__sub">Tell us a little about your child. We’ll confirm a time with you on WhatsApp.</p>
      <div class="demo__grid">
        <label class="field field--full"><span>Your name</span><input name="name" autocomplete="name" placeholder="Parent or student name" required></label>
        <label class="field"><span>Grade</span><select name="grade" required><option value="" disabled selected>Select grade</option>${opts(['6', '7', '8', '9', '10', '11', '12'].map(g => 'Grade ' + g))}</select></label>
        <label class="field"><span>Subject</span><select name="subject" required><option value="" disabled selected>Select subject</option>${opts(SUBJECTS)}</select></label>
        <label class="field field--full"><span>Course or exam <i>(optional)</i></span><input name="course" placeholder="e.g. Algebra II, AP Chemistry, ACT Science"></label>
        <label class="field"><span>Time zone</span><select name="tz" required>${opts(['Eastern (ET)', 'Central (CT)', 'Mountain (MT)', 'Pacific (PT)', 'Alaska / Hawaii', 'Outside the US'])}</select></label>
        <label class="field"><span>Preferred time</span><select name="when">${opts(['Weekday after school', 'Weekday evening', 'Weekend', 'Flexible'])}</select></label>
      </div>
      <button type="submit" class="btn btn--accent btn--lg demo__submit">
        <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"/></svg> Send request on WhatsApp
      </button>
      <p class="demo__note">Opens WhatsApp with your details filled in. Nothing is stored on this website.</p>
    </form>`;
  document.body.appendChild(dlg);
  const form = dlg.querySelector('form');

  // Pick a sensible default time zone from the browser
  try {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || '';
    const map = { 'America/New_York': 0, 'America/Detroit': 0, 'America/Chicago': 1, 'America/Denver': 2, 'America/Phoenix': 2, 'America/Los_Angeles': 3, 'America/Anchorage': 4, 'Pacific/Honolulu': 4 };
    form.tz.selectedIndex = tz in map ? map[tz] : (tz.startsWith('America/') ? 0 : 5);
  } catch (_) { /* keep default */ }

  const openDemo = subject => {
    if (subject) {
      const i = [...form.subject.options].findIndex(o => o.text === subject);
      if (i > 0) form.subject.selectedIndex = i;
    }
    if (typeof dlg.showModal === 'function') {
      dlg.showModal();
      document.documentElement.classList.add('has-dialog');
      setTimeout(() => form.name.focus(), 50);
      return true;
    }
    return false;
  };
  const closeDemo = () => { dlg.close(); };
  dlg.addEventListener('close', () => document.documentElement.classList.remove('has-dialog'));
  dlg.addEventListener('click', e => { if (e.target === dlg) closeDemo(); });
  dlg.querySelector('[data-demo-close]').addEventListener('click', closeDemo);

  document.addEventListener('click', e => {
    const trigger = e.target.closest('[data-demo]');
    if (!trigger) return;
    if (openDemo(trigger.getAttribute('data-demo'))) {
      e.preventDefault();
      nav.classList.remove('menu-open');
      menuBtn.setAttribute('aria-expanded', 'false');
    }
  });

  form.addEventListener('submit', e => {
    e.preventDefault();
    const bad = [...form.querySelectorAll('[required]')].find(el => !el.value.trim());
    form.querySelectorAll('.field').forEach(f => f.classList.remove('is-invalid'));
    if (bad) { bad.closest('.field').classList.add('is-invalid'); bad.focus(); return; }
    const f = form.elements;
    const lines = [
      'Hi Scholar Bridge Tutor! I’d like to book a demo lecture.',
      '',
      `Name: ${f.name.value.trim()}`,
      `Grade: ${f.grade.value}`,
      `Subject: ${f.subject.value}`,
      f.course.value.trim() ? `Course / exam: ${f.course.value.trim()}` : null,
      `Time zone: ${f.tz.value}`,
      `Preferred time: ${f.when.value}`
    ].filter(l => l !== null);
    window.open(`https://wa.me/${WA}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
    closeDemo();
  });

  if (location.hash === '#book-demo') openDemo();
})();
