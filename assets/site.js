{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // menu on narrow screens
  const menu = $('#menu'), nav = $('#nav');
  if (menu && nav) {
    menu.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('a', nav).forEach(a => a.addEventListener('click', () => { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); }));
  }

  // viewfinder: monitoring modes and a 7-second timecode
  const vf = $('#vf');
  if (vf) {
    const g = $('.sg', vf), label = $('#vfmode'), tc = $('#tc');
    const modes = {
      log: ['url(#fLog)', 'DLog 10-bit · S-Log3'],
      '709': ['', 'DLog 10-bit · LUT 709'],
      false: ['url(#fFalse)', 'False color'],
      peak: ['url(#fPeak)', 'Focus peaking']
    };
    const set = m => {
      const v = modes[m] || modes['709'];
      if (v[0]) g.setAttribute('filter', v[0]); else g.removeAttribute('filter');
      vf.dataset.mode = m;
      if (label) label.textContent = v[1];
      $$('.modes button').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === m ? 'true' : 'false'));
    };
    $$('.modes button').forEach(b => b.addEventListener('click', () => set(b.dataset.mode)));
    if (tc) {
      const pad = n => String(n).padStart(2, '0');
      let start = performance.now();
      const tick = now => {
        const t = ((now - start) / 1000) % 7.5;
        const s = Math.min(7, Math.floor(t)), f = t >= 7 ? 0 : Math.floor((t % 1) * 24);
        tc.textContent = '00:00:' + pad(s) + ':' + pad(f);
        requestAnimationFrame(tick);
      };
      if (!still) requestAnimationFrame(tick); else tc.textContent = '00:00:06:18';
    }
  }

  // before / after
  const cmp = $('#cmp'), cr = $('#cmpRange');
  if (cmp && cr) {
    const upd = () => cmp.style.setProperty('--x', cr.value + '%');
    cr.addEventListener('input', upd);
    upd();
    $$('#cmpTabs button').forEach((b, i, all) => b.addEventListener('click', () => {
      $('#cmpLog').src = b.dataset.log;
      $('#cmpDone').src = b.dataset.done;
      all.forEach(o => o.setAttribute('aria-pressed', o === b ? 'true' : 'false'));
    }));
  }

  // darkroom sliders
  const shot = $('.ph .scene');
  if (shot && $('#kExp')) {
    const ids = ['kExp', 'kCon', 'kTmp', 'kSat'];
    const el = Object.fromEntries(ids.map(i => [i, $('#' + i)]));
    const draw = () => {
      const e = +el.kExp.value, c = +el.kCon.value, t = +el.kTmp.value, s = +el.kSat.value;
      const warm = t > 0 ? `sepia(${(t / 100) * 0.45}) saturate(${1 + t / 250})` : `hue-rotate(${t * 0.25}deg) saturate(${1 + t / 400})`;
      shot.style.filter = `brightness(${1 + e / 140}) contrast(${1 + c / 160}) ${warm} saturate(${1 + s / 100})`;
      ids.forEach(i => { const o = el[i].parentElement.querySelector('output'); if (o) o.textContent = (+el[i].value > 0 ? '+' : '') + el[i].value; });
    };
    ids.forEach(i => el[i].addEventListener('input', draw));
    const setAll = v => { ids.forEach((i, n) => { el[i].value = v[n]; }); draw(); };
    $('#kReset')?.addEventListener('click', () => setAll([0, 0, 0, 0]));
    $('#kLook')?.addEventListener('click', () => setAll([8, 26, -38, 18]));
    draw();
  }
}
