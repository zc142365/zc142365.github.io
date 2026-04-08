---
title: "使用 Electron 构建跨平台桌面应用"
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

最近利用 Web 技术开发桌面应用非常流行，我也尝试结合 Electron、Vite 和 React 完成了几个项目。以前搭建 Electron 环境时，从 Webpack 配置到进程分离，需要操心的事情非常多，但使用 `electron-vite` 后，开发环境的搭建速度快得惊人。能在 Electron 中直接享受 Vite 强大的 HMR (Hot Module Replacement)，这真的是一个巨大的优势。我可以不再把时间浪费在配置上，而是直接专注于编写代码。

UI 部分我使用了 React 和 TypeScript 来实现。为了构建桌面应用特有的精细界面，类型安全（Type Safety）至关重要。特别是在主进程（Main Process）和渲染进程（Renderer Process）之间传递数据时，如果类型不匹配，调试起来会非常棘手。设计方面我选择了 Chakra UI，它在开发桌面应用时比我想象中还要好用。即使在窗口大小动态变化的场景下，也能轻松实现响应式布局，并且对系统主题的暗黑模式（Dark Mode）支持也非常完美。

这次有趣的工作之一，是将基于浏览器的 AI 编程 IDE `bolt.diy` 通过 Electron 封装成桌面应用。与其在浏览器中占用一个标签页，以独立应用的形式运行确实更有“工具”的感觉。另一个项目是将 `Open-LLM-VTuber` 构建为桌面应用。我想创造一个可以在屏幕角落运行 AI VTuber 并进行工作的环境，使用 Electron 既能沿用 Web 技术，又能确保桌面应用的独立性，让我非常满意。

开发 Electron 应用的核心在于理解主进程与渲染进程的结构，以及如何利用 IPC (Inter-Process Communication)。主进程拥有系统权限，而渲染进程负责我们看到的 UI。为了安全起见，两者之间的通信需要通过 `preload.js` 进行，而按照 Electron 官方文档的建议使用 `contextBridge` 是最安全的做法。

在实际实现“由主进程处理特定请求并在渲染进程获取结果”的结构时，我参考了 Electron 官方指南中的示例代码。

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

通过使用 `ipcMain.handle` 和 `ipcRenderer.invoke`，异步数据的收发变得非常自然。

在项目进行过程中，最具挑战性的部分是实现可以在应用内自由切换 19 种以上不同 LLM Provider 的功能。用户需要能够根据需求选择使用 OpenAI、Anthropic 或 Google Gemini 等不同的 API。由于每个 Provider 的 API 规范都不同，核心在于定义一个通用的接口并采用继承结构进行设计。通过建立这样的抽象层，即使添加新的 Provider，也不需要改动现有的 UI 或逻辑，从而实现轻松扩展。

最后，所有的开发完成后，还有覆盖 Windows、macOS 和 Linux 的跨平台构建设置等着我。使用 `electron-builder` 检查每个 OS 是否都能正确生成执行文件是一个比较费心的过程，但幸运的是，在 `electron-vite` 环境下，构建流水线非常整洁，因此可以毫无压力地生成发布文件。虽然每个 OS 的菜单栏位置或窗口控制方式略有不同，但只要把基础的构建设置做好，开发跨平台应用会比想象中容易得多。

总之，Electron + Vite + React 的组合是一个兼顾生产力、性能和扩展性的极具吸引力的技术栈。如果你正在考虑开发桌面应用，我强烈推荐尝试一下这个组合。