---
title: "Creando aplicaciones de escritorio multiplataforma con Electron"
date: 2026-04-08T14:40:36+09:00
draft: false
tags:
  - Electron
  - TypeScript
  - React
  - Desktop
  - Vite
categories:
  - Desktop
---

Últimamente, crear aplicaciones de escritorio con tecnologías web es una gran tendencia, así que he estado realizando algunos proyectos combinando Electron, Vite y React. Antes, configurar un entorno de Electron implicaba preocuparse por muchas cosas, desde la configuración de Webpack hasta la separación de procesos, pero al usar `electron-vite`, la configuración del entorno de desarrollo se volvió increíblemente rápida. Creo que una de las mayores ventajas es poder disfrutar del potente HMR (Hot Module Replacement) de Vite también en Electron. En lugar de perder tiempo ajustando configuraciones, pude concentrarme directamente en escribir código.

Para la UI, utilicé React y TypeScript; para crear la interfaz sofisticada típica de una aplicación de escritorio, la seguridad de tipos es realmente crucial. Especialmente cuando se intercambian datos entre el main process y el renderer process, si los tipos no coinciden, la depuración puede ser muy complicada. Elegí Chakra UI para el diseño, y resultó ser más útil de lo que esperaba para el desarrollo de aplicaciones de escritorio. Es fácil crear layouts responsivos incluso cuando el tamaño de la ventana cambia dinámicamente, y el soporte para modo oscuro adaptado al tema del sistema se gestiona de forma muy limpia.

Uno de los trabajos más divertidos de esta vez fue envolver `bolt.diy`, un IDE de codificación con IA basado en el navegador, con Electron para convertirlo en una aplicación de escritorio. En lugar de ocupar una pestaña más en el navegador, al ejecutarse como una aplicación independiente, se siente mucho más como una "herramienta" real. Otro proyecto fue compilar `Open-LLM-VTuber` como una aplicación de escritorio. Quería crear un entorno donde un AI VTuber pudiera estar en una esquina de la pantalla mientras trabajaba, y gracias a Electron, pude aprovechar las tecnologías web manteniendo la independencia de una aplicación de escritorio, lo cual me dejó muy satisfecho.

Al crear aplicaciones con Electron, creo que lo más fundamental es entender la estructura del main process y del renderer process, y saber cómo utilizar IPC (Inter-Process Communication). El main process tiene los permisos del sistema, mientras que el renderer process se encarga de la UI que vemos. La comunicación entre ambos se realiza a través de `preload.js` por seguridad, y lo más seguro es utilizar `contextBridge`, tal como recomienda la documentación oficial de Electron.

De hecho, al implementar la estructura para procesar una solicitud específica en el main process y recibir el resultado en el renderer, utilicé el código de referencia de la guía oficial de Electron.

```javascript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
const version = await window.electronAPI.getVersion()
console.log(version)
```

Al usar `ipcMain.handle` e `ipcRenderer.invoke` de esta manera, el intercambio de datos de forma asíncrona se sintió muy natural.

La parte más desafiante durante el proyecto fue implementar la capacidad de cambiar libremente entre más de 19 proveedores de LLM dentro de la aplicación. Los usuarios debían poder elegir y utilizar diferentes API como OpenAI, Anthropic o Google Gemini. Como los estándares de cada API varían según el proveedor, la clave fue definir una interfaz común y diseñar una estructura basada en la herencia. Al crear esta capa de abstracción, pude expandir la aplicación fácilmente añadiendo nuevos proveedores sin tocar la UI o la lógica existente.

Finalmente, una vez terminada toda la fase de desarrollo, me esperaba la configuración de la compilación multiplataforma para Windows, macOS y Linux. Me preocupaba bastante el proceso de verificar que los archivos ejecutables se generaran correctamente para cada OS usando `electron-builder`, pero afortunadamente, en el entorno de `electron-vite`, el pipeline de compilación está bien organizado, por lo que pude crear los archivos de distribución sin mayores dificultades. Aunque la posición de la barra de menú o la forma de controlar las ventanas varía ligeramente según el OS, sentí que crear aplicaciones multiplataforma es mucho más sencillo de lo que parece si configuras bien la compilación básica.

En conclusión, la combinación de Electron + Vite + React es un stack muy atractivo que permite capturar productividad, rendimiento y escalabilidad. Si estás considerando desarrollar una aplicación de escritorio, te recomiendo mucho probar esta combinación.