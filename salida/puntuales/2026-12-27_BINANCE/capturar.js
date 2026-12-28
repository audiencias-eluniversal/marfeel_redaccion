// Captura una página en escritorio con Edge headless (DevTools), sin anuncios ni avisos flotantes.
// Uso: node capturar.js URL SALIDA.png [ancho alto]
const { spawn } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

const [url, salida, ancho = '1440', alto = '900'] = process.argv.slice(2);
const EDGE = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const BLOQUEAR = ['*doubleclick.net*', '*googlesyndication*', '*adservice.google*', '*onesignal*',
  '*pushengage*', '*izooto*', '*taboola*', '*amazon-adsystem*', '*adnxs*', '*marfeelcdn*push*'];
const dormir = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const perfil = fs.mkdtempSync(path.join(os.tmpdir(), 'cap-'));
  const edge = spawn(EDGE, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=0',
    `--user-data-dir=${perfil}`, '--lang=es-CO', 'about:blank'], { stdio: 'ignore' });
  let puerto;
  for (let i = 0; i < 60 && !puerto; i++) {
    await dormir(500);
    try { puerto = fs.readFileSync(path.join(perfil, 'DevToolsActivePort'), 'utf8').split('\n')[0]; } catch {}
  }
  const paginas = await (await fetch(`http://127.0.0.1:${puerto}/json/list`)).json();
  const ws = new WebSocket(paginas.find((p) => p.type === 'page').webSocketDebuggerUrl);
  await new Promise((r) => (ws.onopen = r));
  let n = 0;
  const espera = new Map();
  ws.onmessage = (e) => { const m = JSON.parse(e.data); if (espera.has(m.id)) espera.get(m.id)(m.result); };
  const cdp = (method, params = {}) => new Promise((r) => { espera.set(++n, r); ws.send(JSON.stringify({ id: n, method, params })); });

  await cdp('Network.enable');
  await cdp('Network.setBlockedURLs', { urls: BLOQUEAR });
  await cdp('Emulation.setDeviceMetricsOverride', { width: +ancho, height: +alto, deviceScaleFactor: 1, mobile: false });
  await cdp('Page.enable');
  await cdp('Page.navigate', { url });
  await dormir(12000);
  // Quita ventanas emergentes: diálogos y capas flotantes que no sean el contenido.
  await cdp('Runtime.evaluate', { expression: `
    for (const el of document.querySelectorAll('body *')) {
      const s = getComputedStyle(el), t = (el.innerText || '');
      const flotante = s.position === 'fixed' || s.position === 'sticky';
      if (flotante && /notificaciones|Permitir|cookies|Inicia sesión|Regístrate|Iniciar sesión/i.test(t)) el.remove();
      else if (s.position === 'fixed') el.remove();
    }
    for (const el of document.querySelectorAll('[role=dialog] [aria-label="Cerrar"], [role=dialog] [aria-label="Close"]')) (el.closest('[role=button]') || el).click();
    document.documentElement.style.overflow = 'auto'; document.body.style.overflow = 'auto';` });
  // El aviso de notificaciones puede ir en iframe o shadow DOM: se oculta lo que esté en ese punto.
  if (url.includes('eluniversal.com.co')) await cdp('Runtime.evaluate', { expression: `
    for (let i = 0; i < 4; i++) {
      let el = document.elementFromPoint(innerWidth / 2, 45);
      while (el && el.parentElement && el.parentElement !== document.body && el.parentElement.getBoundingClientRect().height < 250) el = el.parentElement;
      if (!el || el === document.body || el.getBoundingClientRect().height >= 250) break;
      const t = el.innerText || '';
      if (el.shadowRoot || el.tagName === 'IFRAME' || /notificaciones/i.test(t)) el.style.setProperty('display', 'none', 'important');
      else break;
    }` });
  await dormir(2500);
  const { data } = await cdp('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(salida, Buffer.from(data, 'base64'));
  await cdp('Browser.close');
  edge.kill();
  console.log('ok', salida);
  process.exit(0);
})();
