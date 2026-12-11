(() => {
  'use strict';
  const endpoint = '/api/audience';
  const pref = 'bascule-mesure-refusee';
  const lang = document.documentElement.lang === 'en' ? 'en' : 'fr';
  const disabled = () => {
    if (navigator.globalPrivacyControl === true || ['1','yes'].includes(navigator.doNotTrack)) return true;
    try { return localStorage.getItem(pref) === '1'; } catch { return true; }
  };
  if (location.hostname !== 'bascule-ia.org' && location.hostname !== 'www.bascule-ia.org' &&
      !['localhost','127.0.0.1'].includes(location.hostname)) return;
  const path = location.pathname;
  let sentPage = false, activeSince = 0, visibleMs = 0, reported = false;
  function send(e, d = '', n = 0) {
    if (disabled()) return;
    fetch(endpoint, {method:'POST', body:JSON.stringify({e,p:path,d,n,lang}), keepalive:true,
      credentials:'omit', referrerPolicy:'no-referrer', headers:{'content-type':'application/json'}}).catch(() => {});
  }
  function page() {
    if (document.visibilityState !== 'visible' || disabled()) return;
    if (!sentPage) { send('page'); sentPage = true; activeSince = performance.now(); }
    else if (!activeSince && !reported) activeSince = performance.now();
  }
  function pause() {
    if (!activeSince || reported) return;
    visibleMs += performance.now() - activeSince;
    activeSince = 0;
  }
  document.addEventListener('visibilitychange', () => document.hidden ? pause() : page());
  window.addEventListener('pagehide', () => {
    pause();
    if (reported || !sentPage) return;
    reported = true;
    const seconds = Math.min(600, Math.floor(visibleMs / 5000) * 5);
    if (seconds >= 5) send('temps_visible','',seconds);
  });
  page();

  document.addEventListener('click', event => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;
    const job = target.closest('button[data-m]');
    if (job) { send('fiche_metier', job.dataset.m); return; }
    const format = target.closest('button[data-t]');
    if (format && ['1','2'].includes(format.dataset.t)) {
      send('format',format.dataset.t === '1' ? '30s' : '3min');
      return;
    }
    const link = target.closest('a[href]');
    if (link) {
      const url = new URL(link.href, location.href);
      if (['http:','https:'].includes(url.protocol)) {
        if (url.origin !== location.origin) send('clic','lien_externe');
        else if (url.pathname !== path) send('clic','navigation');
      }
    }
  }, true);

  const observed = new Set();
  let timer;
  document.addEventListener('input', event => {
    if (event.target.id !== 'cherche-m') return;
    clearTimeout(timer);
    const input = event.target;
    const query = input.value.trim().toLocaleLowerCase(lang);
    if (query.length < 2) return;
    timer = setTimeout(() => {
      if (!input.isConnected || input.value.trim().toLocaleLowerCase(lang) !== query ||
          observed.has(query) || observed.size >= 12) return;
      const results = document.querySelector('#res-m');
      if (!results || !results.textContent.trim()) return;
      observed.add(query);
      // The text typed is intentionally kept in this tab, never sent.
      const options = [...results.querySelectorAll('button[data-m]')];
      const normalize = s => s.normalize('NFD').replace(/\p{M}/gu,'').replace(/’/g,"'").toLowerCase().trim();
      const exact = options.find(b => normalize(b.dataset.m) === normalize(query));
      if (exact) send('recherche_metier',exact.dataset.m);
      else send('recherche',options.length ? 'avec_resultat' : 'sans_resultat');
    }, 750);
  });
  const control = document.querySelector('#mesure-refusee');
  if (control) {
    control.checked = disabled();
    control.addEventListener('change', () => {
      try { control.checked ? localStorage.setItem(pref,'1') : localStorage.removeItem(pref); } catch {}
      control.checked = disabled();
      if (!control.checked) page();
    });
  }
})();
