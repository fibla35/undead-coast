const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('ucDesktop', { quit: () => ipcRenderer.send('uc-quit'), fullscreen: () => ipcRenderer.send('uc-fullscreen'), platform: process.platform });
