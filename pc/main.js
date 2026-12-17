// Undead Coast PC: abre el juego (carpeta www) en una ventana de escritorio
const { app, BrowserWindow, protocol, net, ipcMain, Menu, shell, session } = require('electron');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');

// el juego se sirve desde app://juego/ para que funcionen los módulos, fetch y el guardado (localStorage)
protocol.registerSchemesAsPrivileged([{ scheme: 'app', privileges: { standard: true, secure: true, supportFetchAPI: true, corsEnabled: true, stream: true } }]);
const WWW = app.isPackaged ? path.join(process.resourcesPath, 'www') : path.join(__dirname, '..', 'www');

app.commandLine.appendSwitch('ignore-gpu-blocklist');   // usar la tarjeta gráfica aunque el driver esté en la lista negra
app.commandLine.appendSwitch('force_high_performance_gpu'); // portátiles con dos gráficas: la potente

function createWindow() {
  const win = new BrowserWindow({ width: 1600, height: 900, minWidth: 960, minHeight: 540, backgroundColor: '#0d1218', title: 'Undead Coast', autoHideMenuBar: true,
    icon: path.join(__dirname, 'icon.png'), webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, backgroundThrottling: false } });
  Menu.setApplicationMenu(null);
  win.loadURL('app://juego/index.html');
  win.once('ready-to-show', () => win.show());
  win.webContents.on('before-input-event', (e, i) => { // F11 o Alt+Enter: pantalla completa
    if (i.type === 'keyDown' && (i.key === 'F11' || (i.key === 'Enter' && i.alt))) { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); }
    if (i.type === 'keyDown' && i.key === 'F12' && i.control && i.shift) win.webContents.openDevTools({ mode: 'detach' }); });
}
app.whenReady().then(() => {
  protocol.handle('app', req => { const u = new URL(req.url); let p = decodeURIComponent(u.pathname); if (p === '/' || !p) p = '/index.html';
    const f = path.normalize(path.join(WWW, p)); if (!f.startsWith(WWW)) return new Response('', { status: 403 }); return net.fetch(pathToFileURL(f).toString()).then(r => { const h = new Headers(r.headers); h.set('Cache-Control', 'no-store'); h.delete('ETag'); h.delete('Last-Modified'); return new Response(r.body, { status: r.status, headers: h }); }); });
  session.defaultSession.clearCache().catch(() => {}); // que nunca se quede una versión vieja del juego en la caché
  // editor dentro del juego: la disposición se guarda en Documentos\Undead Coast\disposicion.json (la anterior queda como disposicion.bak.json)
  const LAY = () => path.join(app.getPath('documents'), 'Undead Coast', 'disposicion.json');
  ipcMain.handle('uc-layout-load', () => { try { return fs.readFileSync(LAY(), 'utf8'); } catch (e) { return null; } });
  ipcMain.handle('uc-layout-save', (e, t) => { const f = LAY(); fs.mkdirSync(path.dirname(f), { recursive: true }); try { if (fs.existsSync(f)) fs.copyFileSync(f, f.replace(/\.json$/, '.bak.json')); } catch (er) {} fs.writeFileSync(f, t, 'utf8'); return f; });
  ipcMain.on('uc-layout-show', () => { const f = LAY(); if (fs.existsSync(f)) shell.showItemInFolder(f); else shell.openPath(path.dirname(f)); });
  ipcMain.on('uc-quit', () => app.quit());
  ipcMain.on('uc-fullscreen', e => { const w = BrowserWindow.fromWebContents(e.sender); if (w) w.setFullScreen(!w.isFullScreen()); });
  createWindow();
});
app.on('window-all-closed', () => app.quit());
