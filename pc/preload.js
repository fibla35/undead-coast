const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('ucDesktop', { quit: () => ipcRenderer.send('uc-quit'), fullscreen: () => ipcRenderer.send('uc-fullscreen'), platform: process.platform,
  layoutLoad: () => ipcRenderer.invoke('uc-layout-load'), layoutSave: t => ipcRenderer.invoke('uc-layout-save', t), layoutShow: () => ipcRenderer.send('uc-layout-show') }); // editor: disposicion.json
