(() => {
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => navigator.serviceWorker.register('/sw.js').catch(() => {}));
  }
  const standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  if (standalone) {
    // No address bar in the app: open PDFs outside it so the reader keeps their page.
    document.querySelectorAll('a[href]').forEach(link => {
      if (new URL(link.href, location.href).pathname.endsWith('.pdf')) { link.target = '_blank'; link.rel = 'noopener'; }
    });
    return;
  }
  const box = document.getElementById('app-install');
  const touch = matchMedia('(pointer: coarse)').matches;
  if (!box || !touch) return;
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const button = box.querySelector('button');
  const steps = box.querySelector(ios ? '[data-steps="ios"]' : '[data-steps="android"]');
  let prompt = null;
  window.addEventListener('beforeinstallprompt', event => { event.preventDefault(); prompt = event; });
  window.addEventListener('appinstalled', () => { box.hidden = true; });
  button.addEventListener('click', async () => {
    if (prompt) {
      const current = prompt;
      prompt = null;
      current.prompt();
      await current.userChoice;
      return;
    }
    steps.hidden = false;
    button.setAttribute('aria-expanded', 'true');
  });
  box.hidden = false;
})();
