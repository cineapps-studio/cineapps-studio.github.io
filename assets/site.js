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

  // video helpers: a clip loads when its picture comes into view and pauses when it leaves
  const save = navigator.connection && navigator.connection.saveData;
  const clip = src => { const v = document.createElement('video'); v.muted = v.loop = v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; if (src) v.src = matchMedia('(max-width:640px)').matches ? src.replace('.mp4', '-m.mp4') : src; return v; };
  const onView = (el, fn) => new IntersectionObserver(e => fn(e[e.length - 1].isIntersecting), { rootMargin: '80px' }).observe(el);
  const ready = v => v && v.readyState > 1 && v.videoHeight;

  // viewfinder: CineRAW's screen; four views stacked in one clip, an RGB histogram measured from the picture shown
  const vf = $('#vf');
  if (vf) {
    const H = 720, tc = $('#tc'), tcf = $('#tcf'), chip = $('#vfl'), poster = $('#vfi'), c = $('#vfc'), x = c.getContext('2d'), w = $('#vfw'), wx = w.getContext('2d');
    const row = { log: 0, '709': 1, false: 2, peak: 3 };
    const small = document.createElement('canvas'); small.width = 128; small.height = 72;
    const sx = small.getContext('2d', { willReadFrequently: true });
    let mode = '709', lut = true, v, seen = false, n = 0;
    const hist = (src, y) => {
      const q = (src.videoWidth || 960) / 960; sx.drawImage(src, 0, y * q, 960 * q, H * q, 0, 0, 128, 72);
      const d = sx.getImageData(0, 0, 128, 72).data;
      wx.clearRect(0, 0, 256, 116); wx.globalCompositeOperation = 'lighter';
      ['#b02828', '#289038', '#2850b8'].forEach((col, k) => {
        const h = new Float32Array(64); for (let i = k; i < d.length; i += 4) h[d[i] >> 2]++;
        wx.fillStyle = col; wx.beginPath(); wx.moveTo(0, 116);
        for (let i = 0; i < 64; i++) wx.lineTo(i * 256 / 63, 114 - Math.min(1, Math.pow(h[i] / 1100, .7)) * 106);
        wx.lineTo(256, 116); wx.fill();
      });
      wx.globalCompositeOperation = 'source-over';
    };
    const pad = t => String(t).padStart(2, '0');
    const paint = () => {
      if (!ready(v)) return;
      const k = v.videoWidth / 960; x.drawImage(v, 0, row[mode] * H * k, 960 * k, H * k, 0, 0, 960, H);
      if (n++ % 6 === 0) hist(v, (lut ? 1 : 0) * H);
      const s = pad(Math.floor(v.currentTime));
      tc.textContent = '00:00:' + s; tcf.textContent = 'TC 00:00:' + s + ':' + pad(Math.floor((v.currentTime % 1) * 24));
    };
    const loop = () => { paint(); if (seen && v && !v.paused) requestAnimationFrame(loop); };
    const stillHist = () => { if (poster.complete && poster.naturalWidth && !ready(v) && (mode === '709' || mode === 'log')) hist(poster, 0); };
    poster.addEventListener('load', stillHist); stillHist();
    const set = m => {
      mode = m; if (m === 'log') lut = false; if (m === '709' || m === 'peak') lut = true;
      vf.dataset.mode = mode; vf.dataset.lut = lut ? '1' : '0';
      chip.textContent = lut ? 'LUT · SLog3 · 709' : (document.documentElement.lang === 'vi' ? 'LUT tắt' : 'LUT off');
      $$('.modes button').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === mode ? 'true' : 'false'));
      if (ready(v)) { n = 0; paint(); } else poster.src = c.dataset.stills + mode + '.webp';
    };
    $$('.modes button').forEach(b => b.addEventListener('click', () => set(b.dataset.mode)));
    // the tool card works like the app: tap to turn on, tap again to turn off
    $$('[data-tool]', vf).forEach(b => b.addEventListener('click', () => { const t = b.dataset.tool; set(t === '709' ? (mode === '709' ? 'log' : '709') : (mode === t ? '709' : t)); }));
    if (!still && !save) {
      const go = () => onView(vf, s => {
        seen = s;
        if (!s) { if (v) v.pause(); return; }
        if (!v) v = clip(c.dataset.src);
        v.play().then(loop).catch(() => {});
      });
      if (document.readyState === 'complete') go(); else addEventListener('load', go);
    }
  }

  // monitor: the clip carries its zebra; the vectorscope is measured from it
  const mv = $('#monv');
  if (mv) {
    const g = $('#monvs'), gx = g.getContext('2d'), q = document.createElement('canvas'); q.width = 96; q.height = 54;
    const qx = q.getContext('2d', { willReadFrequently: true });
    const scope = src => {
      qx.drawImage(src, 0, 0, 96, 54); const d = qx.getImageData(0, 0, 96, 54).data;
      gx.clearRect(0, 0, 160, 160); gx.strokeStyle = '#ffffff40'; gx.beginPath(); gx.moveTo(80, 8); gx.lineTo(80, 152); gx.moveTo(8, 80); gx.lineTo(152, 80); gx.stroke();
      gx.strokeStyle = '#ffb06a90'; gx.beginPath(); gx.moveTo(80, 80); gx.lineTo(80 - 72 * Math.cos(57 * Math.PI / 180), 80 - 72 * Math.sin(57 * Math.PI / 180)); gx.stroke();
      gx.fillStyle = '#a8ffc060';
      for (let i = 0; i < d.length; i += 4) {
        const y = d[i] * .2126 + d[i + 1] * .7152 + d[i + 2] * .0722;
        gx.fillRect(80 + (d[i + 2] - y) / 1.8556 / 128 * 130, 80 - (d[i] - y) / 1.5748 / 128 * 130, 1.6, 1.6);
      }
    };
    const pic = new Image(); pic.onload = () => { if (!ready(mv)) scope(pic); }; pic.src = mv.poster;
    let t = 0;
    if (!still && !save) onView(mv, s => {
      clearInterval(t);
      if (!s) { mv.pause(); return; }
      if (!mv.src) mv.src = mv.dataset.src;
      mv.play().catch(() => {}); t = setInterval(() => ready(mv) && scope(mv), 160);
    });
  }

  // before / after
  const cmp = $('#cmp'), cr = $('#cmpRange');
  if (cmp && cr) {
    const cc = $('#cmpc'), cx = cc.getContext('2d'); let cv, seen = false;
    // stacked clip: Log on top, the grade below, so both sides always show the same frame
    const paint = () => {
      if (!ready(cv)) return;
      const k = Math.round(1280 * cr.value / 100);
      const z = cv.videoWidth / 1280; cx.drawImage(cv, 0, 720 * z, 1280 * z, 720 * z, 0, 0, 1280, 720); if (k) cx.drawImage(cv, 0, 0, k * z, 720 * z, 0, 0, k, 720);
    };
    const loop = () => { paint(); if (seen && cv && !cv.paused) requestAnimationFrame(loop); };
    const play = src => {
      if (still || save) return;
      if (src) { if (cv) { cv.pause(); cv.removeAttribute('src'); cv.load(); } cv = clip(src); cx.clearRect(0, 0, 1280, 720); }
      if (seen && cv) cv.play().then(loop).catch(() => {});
    };
    onView(cmp, s => { seen = s; if (!s) { if (cv) cv.pause(); } else play(cv ? '' : $('#cmpTabs button[aria-pressed=true]').dataset.clip); });
    const upd = () => { cmp.style.setProperty('--x', cr.value + '%'); paint(); };
    cr.addEventListener('input', upd);
    upd();
    $$('#cmpTabs button').forEach((b, i, all) => b.addEventListener('click', () => {
      $('#cmpLog').src = b.dataset.log;
      $('#cmpDone').src = b.dataset.done;
      play(b.dataset.clip);
      all.forEach(o => o.setAttribute('aria-pressed', o === b ? 'true' : 'false'));
    }));
  }

  // darkroom sliders
  const shot = $('.ph .shot img');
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
    $('#kLook')?.addEventListener('click', () => setAll([10, 24, 34, 20]));
    draw();
  }
}
