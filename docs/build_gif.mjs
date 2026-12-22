// Renders docs/how-it-works.html to docs/how-it-works.gif. Needs Node 22+, Google Chrome and ffmpeg.
// Usage: node docs/build_gif.mjs
import { spawn, execFileSync } from 'node:child_process';
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const FPS = 15, HOLD_SECONDS = 10, WORKERS = 4;
const docs = dirname(fileURLToPath(import.meta.url));
const tmp = mkdtempSync(join(tmpdir(), 'gif-'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

// Each worker is its own Chrome, capturing every WORKERS-th frame.
async function capture(worker) {
  const chrome = spawn(process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    ['--headless', '--remote-debugging-port=0', `--user-data-dir=${join(tmp, 'profile' + worker)}`, '--hide-scrollbars', 'about:blank'],
    { stdio: ['ignore', 'ignore', 'pipe'] });
  try {
    const port = await new Promise((ok, no) => {
      let s = ''; setTimeout(() => no(new Error('Chrome did not start')), 20000).unref();
      chrome.stderr.on('data', d => { s += d; const m = s.match(/127\.0\.0\.1:(\d+)/); if (m) ok(m[1]); });
    });
    const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(p => p.type === 'page');
    const ws = new WebSocket(page.webSocketDebuggerUrl);
    await new Promise(r => { ws.onopen = r; });
    let id = 0; const waiting = new Map();
    ws.onmessage = e => { const m = JSON.parse(e.data); waiting.get(m.id)?.(m); waiting.delete(m.id); };
    const send = (method, params = {}) => new Promise((ok, no) => {
      waiting.set(++id, m => m.error ? no(new Error(m.error.message)) : ok(m.result));
      ws.send(JSON.stringify({ id, method, params }));
    });
    const run = async expression => (await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true })).result.value;

    await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1350, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: pathToFileURL(join(docs, 'how-it-works.html')).href + '#frames' });
    for (let i = 0; i < 100 && !(await run('typeof render === "function" && document.readyState === "complete"')); i++) await sleep(100);
    const fonts = await run('document.fonts.ready.then(() => [...document.fonts].filter(f => f.status === "loaded").length)');
    if (!fonts) throw new Error('Web fonts did not load; check the internet connection');

    const last = Math.round(await run('DURATION') * FPS);
    for (let i = worker; i <= last; i += WORKERS) {
      await run(`render(${i / FPS})`);
      const { data } = await send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true });
      writeFileSync(join(tmp, `f${String(i).padStart(4, '0')}.png`), Buffer.from(data, 'base64'));
    }
    ws.close();
    return last + 1;
  } finally {
    chrome.kill();
    chrome.stderr.destroy();
  }
}

try {
  const [frames] = await Promise.all(Array.from({ length: WORKERS }, (_, w) => capture(w)));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', join(tmp, 'f%04d.png'),
    '-vf', 'split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle',
    '-loop', '0', '-final_delay', String(HOLD_SECONDS * 100), join(docs, 'how-it-works.gif')]);
  console.log('frames:', frames);
} finally {
  await sleep(800);
  rmSync(tmp, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
}
process.exit(0); // Chrome's debugging sockets can otherwise keep Node alive
