{
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const WA = '97471211903';
  const MAIL = 'connect@vishalsudhan.com';

  // Desktop mega menu
  const btn = $('.exp-btn'), mega = $('#mega');
  if (btn && mega) {
    let t, hov = 0;
    const set = (o) => { mega.hidden = !o; btn.setAttribute('aria-expanded', String(o)); };
    btn.addEventListener('focus', () => set(true));
    const enter = () => { clearTimeout(t); if (matchMedia('(hover: hover)').matches) { if (mega.hidden) hov = Date.now(); set(true); } };
    const leave = () => { t = setTimeout(() => set(false), 180); };
    [btn, mega].forEach((el) => { el.addEventListener('mouseenter', enter); el.addEventListener('mouseleave', leave); });
    document.addEventListener('click', (e) => { if (!mega.contains(e.target)) set(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !mega.hidden) { set(false); btn.focus(); } });
  }

  // Mobile menu
  const burger = $('.burger'), mm = $('#mmenu');
  if (burger && mm) {
    burger.addEventListener('click', () => {
      const o = mm.hidden;
      mm.hidden = !o;
      burger.setAttribute('aria-expanded', String(o));
      burger.setAttribute('aria-label', o ? 'Close menu' : 'Open menu');
      document.body.style.overflow = o ? 'hidden' : '';
    });
  }

  // Home quick quiz
  const quiz = $('[data-quiz]');
  if (quiz) {
    const recs = ['Tick the statements that apply.', 'Your basics look solid. A UI/UX audit or a short AI consulting session will find quick wins.', 'Your basics look solid. A UI/UX audit or a short AI consulting session will find quick wins.', 'Automate first: one AI agent or AI automation on your busiest channel.', 'Automate first: one AI agent or AI automation on your busiest channel.', 'Several areas are leaking time and leads. The 90-day Fractional AI Consultant programme is built for this.'];
    const qb = $('[data-qsend]', quiz);
    const upd = () => {
      const n = $$('input:checked', quiz).length;
      $('[data-score]', quiz).textContent = n; $('[data-rec]', quiz).textContent = recs[n];
      if (qb) {
        qb.hidden = n === 0;
        const picked = $$('input:checked', quiz).map((i) => '- ' + i.parentElement.textContent.trim()).join('\n');
        qb.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent('Hello Vishal, my AI readiness score is ' + n + '/5.\n' + picked + '\nCan we discuss where to start?');
      }
    };
    quiz.addEventListener('change', upd);
  }

  // Full readiness check
  const chk = $('[data-check]');
  if (chk) {
    const res = $('[data-result]');
    const total = $$('input', chk).length;
    const upd = () => {
      const on = $$('input:checked', chk);
      const n = on.length;
      const k = { a: 0, s: 0, d: 0, g: 0 };
      on.forEach((i) => k[i.dataset.k]++);
      $('[data-score]', res).textContent = n;
      $('[data-bar]', res).style.width = (n / total * 100) + '%';
      let title = 'Tick the statements that apply', text = 'Your recommendation appears here.';
      if (n) {
        const top = Object.entries(k).sort((a, b) => b[1] - a[1])[0][0];
        const map = {
          a: ['Start with AI Agents', 'Customer conversations are your biggest opportunity. A voice or WhatsApp AI agent on your busiest channel should show results fastest.'],
          s: ['Start with AI Automation', 'Manual hand-offs are slowing you down. Map and fix the process, then automate it.'],
          d: ['Start with Data Analytics & BI', 'Leadership needs live numbers. Connect your data into one dashboard before larger changes.'],
          g: ['Start with a UI/UX Audit and AI Search & SEO', 'Your digital presence is not converting. Fix the website experience and your visibility on Google and AI assistants first.']
        };
        [title, text] = map[top];
        if (n >= 6) text += ' With this many areas affected, the 90-day Fractional AI Consultant programme may give the best return.';
      }
      $('[data-title]', res).textContent = title;
      $('[data-text]', res).textContent = text;
      $('[data-cta]', res).dataset.msg = `My AI readiness score is ${n}/${total}. Recommendation: ${title}.`;
      res.dataset.score = n; res.dataset.title = title;
      res.dataset.ticked = on.map((i) => '- ' + i.parentElement.textContent.trim()).join('\n');
      const rc = $('[data-rc]', res);
      if (rc && $('[data-rc-done]', res).hidden) rc.hidden = !n;
    };
    chk.addEventListener('change', upd);
    const rc = $('[data-rc]', res);
    if (rc) {
      const opened = Date.now(), err = $('[data-rc-err]', res), sbtn = $('button[type=submit]', rc);
      const show = (m) => { err.textContent = m; err.hidden = !m; };
      rc.addEventListener('input', () => show(''));
      rc.addEventListener('submit', async (e) => {
        e.preventDefault();
        const f = rc.elements;
        if (!f.name.value.trim()) { show('Please add your name.'); f.name.focus(); return; }
        if (!f.email.value.trim() && !f.phone.value.trim()) { show('Please add an email or phone number.'); f.email.focus(); return; }
        if (f.email.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) { show('Please check the email address.'); f.email.focus(); return; }
        const d = Object.fromEntries(new FormData(rc));
        d.topic = `AI Readiness Check: ${res.dataset.score}/${total}, ${res.dataset.title}`;
        d.msg = `Readiness check result\nScore: ${res.dataset.score}/${total}\nRecommendation: ${res.dataset.title}\n\nStatements ticked:\n${res.dataset.ticked}`;
        d.page = location.href; d.t = opened;
        sbtn.disabled = true; sbtn.textContent = 'Sending…';
        try {
          const r = await fetch('/api/contact', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(d) });
          const j = await r.json().catch(() => ({}));
          if (!r.ok || !j.ok) throw new Error(j.error || r.status);
          rc.hidden = true; const done = $('[data-rc-done]', res); done.hidden = false; done.focus();
          document.dispatchEvent(new CustomEvent('vs:lead', { detail: { topic: 'readiness_check', method: 'readiness_form' } }));
        } catch (x) {
          show('Sorry, that did not send. Please try again, or WhatsApp me.');
          document.dispatchEvent(new CustomEvent('vs:form_error', { detail: { error: String(x.message || x).slice(0, 40) } }));
        } finally { sbtn.disabled = false; sbtn.textContent = 'Send me my result'; }
      });
    }
  }

  // Calendly inline embed (book-a-call page)
  const cal = $('[data-calendly]');
  if (cal) {
    const load = () => {
      if (cal.dataset.loaded) return; cal.dataset.loaded = 1;
      const w = document.createElement('div'); w.className = 'calendly-inline-widget'; w.dataset.url = cal.dataset.calendly; cal.prepend(w);
      const sc = document.createElement('script'); sc.src = 'https://assets.calendly.com/assets/external/widget.js'; sc.async = true; document.head.appendChild(sc);
    };
    if ('IntersectionObserver' in window) { const io = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: '400px' }); io.observe(cal); } else load();
    window.addEventListener('message', (e) => {
      if (e.origin !== 'https://calendly.com' || !e.data || typeof e.data.event !== 'string') return;
      if (e.data.event === 'calendly.event_scheduled') document.dispatchEvent(new CustomEvent('vs:lead', { detail: { topic: 'calendly', method: 'calendly_booking' } }));
    });
  }

  // Book a call
  const form = $('[data-book]');
  if (form) {
    const topic = new URLSearchParams(location.search).get('topic');
    if (topic && [...form.topic.options].some((o) => o.value === topic)) form.topic.value = topic;
    const opened = Date.now();
    const err = $('[data-err]'), btn = $('[data-send]');
    const show = (m) => { err.textContent = m; err.hidden = !m; };
    const text = () => {
      const f = form;
      return `Hello Vishal, I am ${f.elements.name.value.trim()}${f.company.value.trim() ? ' from ' + f.company.value.trim() : ''}. I would like to discuss: ${f.topic.options[f.topic.selectedIndex].text}.` +
        (f.msg.value.trim() ? '\n\n' + f.msg.value.trim() : '');
    };
    const waLink = () => 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text());
    const valid = () => {
      const f = form.elements;
      if (!f.name.value.trim()) { show('Please add your name so I know who to reply to.'); f.name.focus(); return false; }
      if (!f.email.value.trim() && !f.phone.value.trim()) { show('Please add an email or phone number so I can reply.'); f.email.focus(); return false; }
      if (f.email.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) { show('Please check the email address.'); f.email.focus(); return false; }
      show(''); return true;
    };
    form.addEventListener('input', () => show(''));
    $('[data-wa]').addEventListener('click', (e) => { if (form.elements.name.value.trim()) e.currentTarget.href = waLink(); });
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (!valid()) return;
      const data = Object.fromEntries(new FormData(form));
      data.topic = form.topic.options[form.topic.selectedIndex].text;
      data.page = location.href; data.t = opened;
      btn.disabled = true; btn.textContent = 'Sending…';
      try {
        const r = await fetch('/api/contact', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) });
        const j = await r.json().catch(() => ({}));
        if (!r.ok || !j.ok) throw new Error(j.error || r.status);
        form.hidden = true;
        document.dispatchEvent(new CustomEvent('vs:lead', { detail: { topic: form.topic.value || 'not_sure' } })); const s = $('[data-sent]'); s.hidden = false; s.focus();
      } catch (x) {
        show('Sorry, the message could not be sent. Please try again, or use WhatsApp or email ' + MAIL + '.');
        document.dispatchEvent(new CustomEvent('vs:form_error', { detail: { error: String(x.message || x).slice(0, 40) } }));
      } finally { btn.disabled = false; btn.textContent = 'Send message'; }
    });
  }

  // Insights filters (two dropdowns)
  const grid = $('[data-agrid]');
  const fTopic = $('[data-filter="topic"]'), fInd = $('[data-filter="industry"]');
  if (grid && fTopic) {
    const slug = (s) => s.toLowerCase().replace(/[^a-z]+/g, '-').replace(/^-|-$/g, '');
    const cards = $$('.acard', grid);
    const apply = () => {
      const t = fTopic.value, ind = fInd ? fInd.value : '';
      let n = 0;
      cards.forEach((c) => {
        const ok = (!t || c.dataset.topic === t) &&
          (!ind || c.dataset.ind.split('|').some((i) => i === ind || i === 'All industries'));
        c.hidden = !ok; if (ok) n++;
      });
      $('[data-count]').textContent = n + (n === 1 ? ' article' : ' articles') + (t || ind ? ' matching' + (t ? ' ' + t : '') + (t && ind ? ' in' : '') + (ind ? ' ' + ind : '') : '');
      $('[data-empty]').hidden = n > 0;
      $$('[data-reset]').forEach((b) => { if (b.classList.contains('freset')) b.hidden = !(t || ind); });
    };
    [fTopic, fInd].filter(Boolean).forEach((s) => s.addEventListener('change', apply));
    $$('[data-reset]').forEach((b) => b.addEventListener('click', () => { fTopic.value = ''; if (fInd) fInd.value = ''; apply(); }));
    const fromHash = () => {
      const h = decodeURIComponent(location.hash.slice(1));
      if (!h) return;
      [fTopic, fInd].filter(Boolean).forEach((s) => [...s.options].forEach((o) => { if (o.value && slug(o.value) === h) s.value = o.value; }));
      apply();
    };
    fromHash(); window.addEventListener('hashchange', fromHash);
  }

  // Article: table of contents scroll-spy and reading progress
  const art = $('[data-article]');
  if (art) {
    const links = $$('[data-toc] a');
    const heads = links.map((a) => document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))).filter(Boolean);
    const det = $('.toc details');
    if (det && matchMedia('(max-width: 900px)').matches) det.open = false;
    links.forEach((a) => a.addEventListener('click', (e) => {
      const t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
      if (!t) return;
      e.preventDefault();
      t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
      if (det && matchMedia('(max-width: 900px)').matches) det.open = false;
    }));
    const bar = $('[data-progress]');
    const onScroll = () => {
      const y = window.scrollY + (matchMedia('(max-width: 900px)').matches ? 190 : 120);
      let cur = heads[0];
      heads.forEach((h) => { if (h.getBoundingClientRect().top + window.scrollY <= y) cur = h; });
      links.forEach((a) => a.classList.toggle('active', cur && a.getAttribute('href') === '#' + cur.id));
      const cl = $('[data-cur]'); if (cl && cur) cl.textContent = cur.textContent;
      const r = art.getBoundingClientRect();
      const total = art.offsetHeight - window.innerHeight * 0.6;
      const p = Math.min(1, Math.max(0, (-r.top + 100) / Math.max(1, total)));
      if (bar) bar.style.width = (p * 100) + '%';
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    onScroll();
  }

  // Audio testimonials player
  const players = $$('[data-player]');
  if (players.length) {
    const fmt = (s) => isFinite(s) ? Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0') : '0:00';
    players.forEach((pl) => {
      const au = $('audio', pl), btn = $('.p-btn', pl), bar = $('.p-bar', pl), fill = $('.p-bar span', pl), tm = $('[data-time]', pl);
      const lbl = btn.getAttribute('aria-label');
      const show = () => { tm.textContent = fmt(au.currentTime) + ' / ' + fmt(au.duration); const pc = au.duration ? au.currentTime / au.duration * 100 : 0; fill.style.width = pc + '%'; bar.setAttribute('aria-valuenow', Math.round(pc)); };
      au.addEventListener('loadedmetadata', show);
      au.addEventListener('timeupdate', show);
      au.addEventListener('play', () => { pl.classList.add('playing'); btn.setAttribute('aria-label', lbl.replace('Play', 'Pause')); });
      au.addEventListener('pause', () => { pl.classList.remove('playing'); btn.setAttribute('aria-label', lbl); });
      au.addEventListener('ended', () => { au.currentTime = 0; show(); });
      btn.addEventListener('click', () => {
        if (au.paused) { $$('[data-player] audio').forEach((o) => { if (o !== au) o.pause(); }); au.play().catch(() => {}); } else au.pause();
      });
      const seek = (x) => { const r = bar.getBoundingClientRect(); if (au.duration) au.currentTime = Math.min(1, Math.max(0, (x - r.left) / r.width)) * au.duration; };
      bar.addEventListener('click', (e) => seek(e.clientX));
      bar.addEventListener('keydown', (e) => { if (!au.duration) return; if (e.key === 'ArrowRight') au.currentTime = Math.min(au.duration, au.currentTime + 5); if (e.key === 'ArrowLeft') au.currentTime = Math.max(0, au.currentTime - 5); });
    });
  }
}

// Analytics through Google Tag Manager (GTM-NDFWWGSM, loaded in <head>), plus contact click tracking.
// Events go to the dataLayer as {event: name, ...params}; GTM tags decide where they are sent.
{
  const KEY = 'vs-consent';
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const put = (v) => { try { localStorage.setItem(KEY, v); } catch (e) {} };
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  const track = (name, params) => { window.dataLayer.push(Object.assign({ event: name, page_path: location.pathname }, params || {})); };

  let banner;
  const hide = () => { if (banner) { banner.remove(); banner = null; } };
  const show = () => {
    if (banner) return;
    banner = document.createElement('div');
    banner.className = 'cookie';
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-label', 'Cookie consent');
    const priv = (document.querySelector('a[href$="privacy"]') || {}).getAttribute ? document.querySelector('a[href$="privacy"]').getAttribute('href') : '/privacy';
    banner.innerHTML = '<p>This site uses Google Analytics cookies to understand which pages help visitors most. <a href="' + priv + '">Privacy</a></p><div class="cookie-b"><button type="button" class="btn btn-w" data-c="1">Allow analytics</button><button type="button" class="btn btn-o" data-c="0">Turn off</button></div>';
    banner.addEventListener('click', (e) => {
      const b = e.target.closest('[data-c]'); if (!b) return;
      const v = b.dataset.c === '1' ? 'granted' : 'denied';
      put(v); gtag('consent', 'update', { analytics_storage: v }); track('consent_' + v);
      hide();
    });
    document.body.appendChild(banner);
  };

  // Where on the page a button sits, so reports can compare placements.
  const PLACES = [
    ['.wa-float', 'floating_whatsapp'], ['.mbar', 'mobile_bar'], ['header', 'header'], ['#mega, .mm, #mmenu', 'menu'],
    ['[data-quiz]', 'homepage_quiz'], ['[data-check], [data-result]', 'readiness_check'], ['[data-book]', 'book_form'],
    ['.art-cta', 'article_inline_cta'], ['.toc-cta', 'article_sidebar'], ['.cta-band', 'closing_cta'], ['.hook', 'inline_banner'],
    ['.hero', 'home_hero'], ['.phero', 'page_hero'], ['.panel', 'side_panel'], ['.faqs, .faq-more', 'faq'],
    ['.card', 'card'], ['.seo-band, .kw', 'keyword_band'], ['footer', 'footer'], ['.cookie', 'cookie_banner']
  ];
  const place = (el) => { for (const [sel, name] of PLACES) if (el.closest(sel)) return name; return 'content'; };
  const pageType = () => {
    const p = location.pathname;
    if (p === '/' || p.endsWith('/index.html')) return 'home';
    const m = p.match(/^\/(consulting|expertise|insights|case-studies)\//); if (m) return m[1];
    return p.replace(/^\//, '').replace(/\.html$/, '') || 'home';
  };

  document.addEventListener('click', (e) => {
    const cs = e.target.closest('[data-cookie-settings]');
    if (cs) { e.preventDefault(); show(); return; }
    const a = e.target.closest('a'); if (!a) return;
    const h = a.getAttribute('href') || '';
    let type = '';
    if (h.includes('calendly.com')) type = 'calendly';
    else if (h.includes('wa.me')) type = 'whatsapp';
    else if (h.startsWith('mailto:')) type = 'email';
    else if (h.startsWith('tel:')) type = 'phone';
    else if (/book-a-call/.test(h)) type = 'book_call_page';
    else if (/ai-readiness-check/.test(h)) type = 'readiness_check_page';
    else if (h.includes('linkedin.com')) type = 'linkedin';
    else if (h.includes('webcastle.qa')) type = 'webcastle';
    if (!type) return;
    const params = { cta_type: type, cta_location: place(a), cta_text: (a.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 60), page_type: pageType() };
    track('cta_click', params);                                  // one event to compare every button
    const named = { calendly: 'calendly_click', whatsapp: 'whatsapp_click', email: 'email_click', phone: 'phone_click',
      book_call_page: 'book_call_click', readiness_check_page: 'readiness_check_click', linkedin: 'linkedin_click', webcastle: 'webcastle_click' }[type];
    track(named, params);                                       // named events for key-event reporting
  });
  document.addEventListener('vs:lead', (e) => track('generate_lead', { method: e.detail.method || 'contact_form', topic: e.detail.topic, page_type: pageType() }));
  document.addEventListener('vs:form_error', (e) => track('form_error', e.detail));
  document.addEventListener('submit', (e) => { if (e.target.matches('[data-book]')) { const t = e.target.querySelector('[name=topic]'); track('book_form_send', { method: 'form', topic: t ? t.value || 'not_sure' : '', page_type: pageType() }); } }, true);
}

// Testimonial slider (homepage): one at a time, arrows, dots, keyboard and swipe
document.querySelectorAll('[data-ts]').forEach((ts) => {
  const slides = Array.from(ts.querySelectorAll('.ts-slide'));
  const dots = Array.from(ts.querySelectorAll('.ts-dot'));
  const count = ts.querySelector('[data-ts-count]');
  let i = 0;
  const go = (n) => {
    i = (n + slides.length) % slides.length;
    slides.forEach((s, k) => { const off = k !== i; s.classList.toggle('off', off); s.toggleAttribute('inert', off); if (off) s.setAttribute('aria-hidden', 'true'); else s.removeAttribute('aria-hidden'); });
    dots.forEach((d, k) => { d.classList.toggle('on', k === i); if (k === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    if (count) count.textContent = (i + 1) + ' / ' + slides.length;
  };
  ts.querySelector('[data-ts-prev]').addEventListener('click', () => go(i - 1));
  ts.querySelector('[data-ts-next]').addEventListener('click', () => go(i + 1));
  dots.forEach((d) => d.addEventListener('click', () => go(+d.dataset.tsGo)));
  ts.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
  let x0 = null;
  ts.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  ts.addEventListener('touchend', (e) => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); x0 = null; });
});

// Homepage V: draw once when it scrolls into view (static for reduced motion)
document.querySelectorAll('.vdraw').forEach((v) => {
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // Draw the V, hold it, fade it out, then draw it again, for as long as it is on screen.
  let on = false, t1 = 0, t2 = 0;
  const DRAW = 3100, HOLD = 2600, FADE = 600;
  const play = () => {
    v.classList.remove('go', 'vd-out'); void v.getBoundingClientRect(); v.classList.add('go');
    t1 = setTimeout(() => { v.classList.add('vd-out'); t2 = setTimeout(() => { if (on) play(); }, FADE + 150); }, DRAW + HOLD);
  };
  v.classList.add('vd-pre');
  new IntersectionObserver((es) => {
    const vis = es.some((e) => e.isIntersecting);
    if (vis && !on) { on = true; play(); }
    else if (!vis && on) { on = false; clearTimeout(t1); clearTimeout(t2); }
  }, { threshold: 0.35 }).observe(v);
});
