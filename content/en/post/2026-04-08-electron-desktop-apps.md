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

## Overview

As developing desktop applications using web technologies becomes increasingly common, the efficiency of a development stack combining Electron, Vite, React, and TypeScript is being emphasized. In the past, the complexity involved in Webpack configuration and process separation when setting up an Electron environment was a major factor hindering development productivity. However, by introducing `electron-vite`, we can utilize Vite's HMR (Hot Module Replacement) features within the Electron environment just as we would in a web environment. This allows us to shorten environment setup time and establish a structure where we can focus on writing code.

## Architecture and Development Environment

Electron operates based on a Multi-process Architecture. It is clearly divided into the Main Process, which controls system permissions and accesses OS-level APIs, and the Renderer Process, which renders the User Interface (UI).

In this project, the architecture was configured using the following tech stack:

* **Frontend Framework**: React
* **Language**: TypeScript (Ensuring data integrity between processes through type safety)
* **Build Tool**: `electron-vite` (Fast builds and HMR support based on Vite)
* **UI Library**: Chakra UI (Responsive layouts and Dark Mode support based on system themes)

In particular, we applied strict TypeScript type checking to implement the sophisticated interfaces unique to desktop apps. This plays a key role in preventing type mismatch issues that can occur when exchanging data between the Main Process and the Renderer Process, thereby reducing debugging costs.

## Core Implementation: Inter-Process Communication (IPC)

To maintain the security and performance of an Electron app, communication between the Main Process and the Renderer Process must be designed securely. For security, it is recommended to use a `preload.js` script and `contextBridge` rather than exposing Node.js APIs directly to the Renderer Process.

The following is an implementation of asynchronous communication using `ipcMain.handle` and `ipcRenderer.invoke`.

```typescript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

/**
 * Registers a handler that receives requests from the renderer process 
 * and returns the Electron version.
 */
ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

/**
 * Uses contextBridge to safely expose isolated APIs 
 * to the renderer process's window object.
 */
contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
/**
 * Calls the exposed API to receive data asynchronously.
 */
const fetchVersion = async () => {
  try {
    const version = await window.electronAPI.getVersion()
    console.log(`Electron Version: ${version}`) 
    // Expected Output: "Electron Version: 25.0.0" (Varies by version)
  } catch (error) {
    console.error('Failed to fetch version:', error)
  }
}

fetchVersion()
```

Through this structure, we can exchange data asynchronously and safely without directly exposing the Main Process's system permissions to the Renderer Process.

## Scalability Design: Integrating Multiple LLM Providers

When developing AI-based applications such as `bolt.diy` or `Open-LLM-VTuber`, a design that supports various LLM (Large Language Model) providers is required. To accommodate more than 19 different providers, including OpenAI, Anthropic, and Google Gemini, we designed an abstraction layer based on Interfaces.

Although each provider has a different API Specification, we secured the following benefits by implementing them through a common inherited interface:

1. **Loose Coupling**: Increases maintainability by separating UI logic from individual API call logic.
2. **Scalability**: Even when a new provider is added, you only need to add an interface implementation without modifying existing business logic or UI components.
3. **Consistency**: Since all providers have the same method signatures, predictability at the call site is increased.

## Build and Deployment

After completing application development, a cross-platform build process is performed to support Windows, macOS, and Linux. We use `electron-builder` to generate executables for each operating system and automated the packaging process for distribution through the streamlined build pipeline of `electron-vite`.

Optimization of settings is required to account for differences in Menu Bar configurations, Window Control methods, and System Tray behavior for each operating system, allowing us to provide an optimized user experience for each platform.

## Conclusion

The combination of Electron, Vite, React, and TypeScript provides high productivity, performance, and excellent scalability for desktop application development. In particular, optimizing the development environment via `electron-vite` and utilizing interface-based design serve as core elements in building cross-platform apps with complex features.