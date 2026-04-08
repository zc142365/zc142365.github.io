---
title: "Building Cross-Platform Desktop Apps with Electron"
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

Since building desktop apps with web technologies has become such a major trend lately, I've been working on a few projects using a combination of Electron, Vite, and React. In the past, setting up an Electron environment meant worrying about everything from Webpack configurations to process separation, but using `electron-vite` made the development environment setup incredibly fast. Being able to enjoy Vite's powerful HMR (Hot Module Replacement) within Electron is a massive advantage. Instead of wasting time tweaking configurations, I could jump straight into writing code.

I implemented the UI using React and TypeScript, and I realized that type safety is crucial when building the sophisticated interfaces typical of desktop apps. Debugging becomes particularly tricky when types mismatch during data exchange between the main process and the renderer process. For design, I chose Chakra UI, which turned out to be more useful for desktop app development than I expected. It made it easy to manage responsive layouts even when window sizes change dynamically, and handling dark mode support aligned with system themes was very seamless.

One of the most interesting tasks this time was wrapping the browser-based AI coding IDE `bolt.diy` with Electron to turn it into a desktop app. Running it as a standalone app rather than just another tab in a web browser definitely gave it a stronger 'tool' feel. For another project, I built `Open-LLM-VTuber` as a desktop app. I wanted to create an environment where an AI VTuber could sit in the corner of the screen while working; using Electron allowed me to leverage web technologies while maintaining the independence of a desktop app, which was very satisfying.

The core of building Electron apps lies in understanding the structure of the main and renderer processes and knowing how to utilize IPC (Inter-Process Communication). The main process holds system privileges, while the renderer process is responsible for the UI we see. Communication between the two happens through `preload.js` for security, and using `contextBridge` as recommended by the official Electron documentation is the safest approach.

When implementing a structure where the main process handles a specific request and the renderer receives the result, I referred to the reference code provided in the official Electron guide.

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

Using `ipcMain.handle` and `ipcRenderer.invoke` made asynchronous data exchange feel very natural.

The most challenging part of the project was implementing a way to freely switch between more than 19 different LLM providers within the app. Users needed to be able to select and use different APIs like OpenAI, Anthropic, and Google Gemini. Since each provider has different API specifications, the key was to define a common interface and design a structure that inherits from it. By creating this abstraction layer, I could easily extend the app with new providers without touching the existing UI or logic.

Finally, once development is complete, cross-platform build configurations for Windows, macOS, and Linux await. Ensuring that executables were correctly generated for each OS using `electron-builder` required careful attention, but fortunately, the build pipeline in the `electron-vite` environment was well-organized, allowing me to create distribution files without much trouble. Although menu bar positions and window control methods vary slightly by OS, I realized that creating cross-platform apps is much easier than expected if you set up the basic build configurations correctly.

In conclusion, the Electron + Vite + React combination is a very attractive stack that captures productivity, performance, and scalability. If you are considering desktop app development, I highly recommend giving this combination a try.