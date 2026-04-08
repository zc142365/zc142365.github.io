---
title: "Electron으로 크로스플랫폼 데스크톱 앱 만들기"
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

요즘 웹 기술로 데스크톱 앱을 만드는 게 워낙 대세라 나도 이번에 Electron이랑 Vite, React를 조합해서 프로젝트를 몇 개 진행해봤어. 예전에는 Electron 환경을 구축하려면 Webpack 설정부터 프로세스 분리까지 신경 쓸 게 한두 개가 아니었는데, `electron-vite`를 써보니까 개발 환경 구축이 정말 말도 안 되게 빨라지더라고. Vite의 강력한 HMR(Hot Module Replacement)을 Electron에서도 그대로 누릴 수 있다는 게 진짜 큰 장점인 것 같아. 설정을 만지느라 시간을 허비하는 대신 바로 코드 작성에 집중할 수 있어서 좋았어.

UI는 React랑 TypeScript를 사용해서 구현했는데, 데스크톱 앱 특유의 정교한 인터페이스를 만들려면 타입 안정성이 정말 중요하더라고. 특히 메인 프로세스와 렌더러 프로세스 사이에서 데이터를 주고받을 때 타입이 어긋나면 디버깅하기가 정말 까다롭거든. 디자인은 Chakra UI를 선택했는데, 이게 생각보다 데스크톱 앱 개발할 때 유용했어. 창 크기가 유동적으로 변하는 환경에서도 반응형 레이아웃을 잡기가 편하고, 시스템 테마에 맞춘 다크 모드 대응도 아주 깔끔하게 처리할 수 있었거든.

이번에 재미있었던 작업 중 하나는 브라우저 기반 AI 코딩 IDE인 `bolt.diy`를 Electron으로 감싸서 데스크톱 앱으로 만든 경험이야. 웹 브라우저에서 탭 하나를 차지하는 것보다, 독립된 앱 형태로 실행되니까 확실히 '도구'라는 느낌이 강하게 들더라고. 또 다른 프로젝트로는 `Open-LLM-VTuber`를 데스크톱 앱으로 빌드해봤어. AI VTuber를 화면 구석에 띄워놓고 작업하는 환경을 만들고 싶었는데, Electron을 사용하니까 웹 기술을 그대로 쓰면서도 데스크톱 앱의 독립성을 확보할 수 있어서 아주 만족스러웠어.

Electron 앱을 만들 때 가장 핵심이 되는 건 역시 메인 프로세스와 렌더러 프로세스의 구조를 이해하고 IPC(Inter-Process Communication)를 어떻게 활용하느냐인 것 같아. 메인 프로세스는 시스템의 권한을 가지고 있고, 렌더러 프로세스는 우리가 보는 UI를 담당하잖아. 이 둘 사이의 통신은 보안을 위해 `preload.js`를 거쳐서 이루어지는데, Electron 공식 문서에서 권장하는 방식대로 `contextBridge`를 사용하는 게 제일 안전하더라고.

실제로 메인 프로세스에서 특정 요청을 처리하고 렌더러에서 그 결과를 받아오는 구조를 구현할 때, Electron 공식 가이드에 나온 레퍼런스 코드를 참고해서 작업했어.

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

이렇게 `ipcMain.handle`과 `ipcRenderer.invoke`를 사용하니까 비동기적으로 데이터를 주고받는 게 아주 자연스러웠어.

프로젝트를 진행하면서 가장 도전적이었던 부분은 19개 이상의 다양한 LLM 프로바이더를 앱 안에서 자유롭게 교체할 수 있게 구현하는 거였어. 사용자가 OpenAI, Anthropic, Google Gemini 등 각기 다른 API를 선택해서 사용할 수 있어야 했거든. 이걸 구현할 때 각 프로바이더마다 API 규격이 다르니까, 공통된 인터페이스를 정의하고 이를 상속받는 구조로 설계하는 게 핵심이었어. 이렇게 추상화 계층을 만들어두니까 새로운 프로바이더가 추가되어도 기존의 UI나 로직을 건드리지 않고도 쉽게 확장할 수 있더라고.

마지막으로 모든 개발이 끝나고 나면 Windows, macOS, Linux를 아우르는 크로스 플랫폼 빌드 설정이 기다리고 있어. `electron-builder`를 사용해서 각 OS별로 실행 파일이 제대로 생성되는지 확인하는 과정이 꽤 신경 쓰였는데, 다행히 `electron-vite` 환경에서는 빌드 파이프라인이 잘 정돈되어 있어서 큰 어려움 없이 배포용 파일을 만들 수 있었어. OS마다 메뉴 바 위치나 창 제어 방식이 조금씩 다르긴 하지만, 기본적인 빌드 설정만 잘 잡아두면 크로스 플랫폼 앱을 만드는 게 생각보다 훨씬 수월하다는 걸 느꼈어.

결론적으로 Electron + Vite + React 조합은 생산성과 성능, 그리고 확장성까지 모두 잡을 수 있는 아주 매력적인 스택인 것 같아. 데스크톱 앱 개발을 고민 중이라면 이 조합을 꼭 한번 써보길 추천해.