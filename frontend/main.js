const { app, BrowserWindow, globalShortcut, screen, ipcMain } = require('electron');

let win;
let isCollapsed = false;

function createWindow() {
  win = new BrowserWindow({
    width: 600,
    height: 150,
    alwaysOnTop: true,
    frame: false,
    transparent: true,
    useContentSize: true, 
    resizable: false,
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false
    }
  });

  win.loadFile('index.html');
  const { width } = screen.getPrimaryDisplay().workAreaSize;
  win.setPosition(Math.floor(width / 2 - 300), 50); 
}

function handleToggle() {
  const { width: sw, height: sh } = screen.getPrimaryDisplay().workAreaSize;
  if (!isCollapsed) {
    win.setSize(100, 100);
    win.setPosition(sw - 110, sh - 110);
    win.webContents.send('change-view', 'icon');
  } else {
    win.setSize(600, 150); 
    win.setPosition(Math.floor(sw / 2 - 300), 50); 
    win.webContents.send('change-view', 'bar');
  }
  isCollapsed = !isCollapsed;
}

app.whenReady().then(() => {
  createWindow();
  globalShortcut.register('CommandOrControl+Shift+Space', handleToggle);
  ipcMain.on('toggle-request', handleToggle);
  ipcMain.on('close-app', () => app.quit());
  ipcMain.on('resize-window', (e, height) => { if (win && !isCollapsed) win.setSize(600, height + 40); });
});