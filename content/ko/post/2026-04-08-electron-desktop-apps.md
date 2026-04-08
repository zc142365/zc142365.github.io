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

## 개요

웹 기술을 활용한 데스크톱 애플리케이션(Desktop Application) 개발이 보편화됨에 따라, Electron, Vite, React, TypeScript를 조합한 개발 스택의 효율성이 강조되고 있습니다. 과거 Electron 환경 구축 시 Webpack 설정 및 프로세스 분리 과정에서 발생하는 복잡도는 개발 생산성을 저해하는 요소였습니다. 그러나 `electron-vite`를 도입함으로써 Vite의 HMR(Hot Module Replacement) 기능을 Electron 환경에서도 동일하게 활용할 수 있게 되었으며, 이를 통해 개발 환경 구축 시간을 단축하고 코드 작성에 집중할 수 있는 구조를 확보할 수 있습니다.

## 아키텍처 및 개발 환경

Electron은 멀티 프로세스 아키텍처(Multi-process Architecture)를 기반으로 동작합니다. 시스템 권한을 제어하고 OS 수준의 API에 접근하는 메인 프로세스(Main Process)와, 사용자 인터페이스(UI)를 렌더링하는 렌더러 프로세스(Renderer Process)로 명확히 구분됩니다.

본 프로젝트에서는 다음과 같은 기술 스택을 사용하여 아키텍처를 구성하였습니다.

* **Frontend Framework**: React
* **Language**: TypeScript (타입 안정성 확보를 통한 프로세스 간 데이터 정합성 유지)
* **Build Tool**: `electron-vite` (Vite 기반의 빠른 빌드 및 HMR 지원)
* **UI Library**: Chakra UI (반응형 레이아웃 및 시스템 테마 기반 다크 모드(Dark Mode) 대응)

특히 데스크톱 앱 특유의 정교한 인터페이스를 구현하기 위해 TypeScript의 엄격한 타입 체크를 적용하였습니다. 이는 메인 프로세스와 렌더러 프로세스 간에 데이터를 주고받을 때 발생할 수 있는 타입 불일치 문제를 사전에 방지하고 디버깅 비용을 절감하는 데 핵심적인 역할을 합니다.

## 핵심 구현: 프로세스 간 통신(IPC)

Electron 앱의 보안과 성능을 유지하기 위해서는 메인 프로세스와 렌더러 프로세스 간의 통신을 안전하게 설계해야 합니다. 보안을 위해 렌더러 프로세스에 직접적인 Node.js API를 노출하지 않고, `preload.js` 스크립트와 `contextBridge`를 사용하는 것이 권장됩니다.

`ipcMain.handle`과 `ipcRenderer.invoke`를 이용한 비동기 통신 구현 방식은 다음과 같습니다.

```typescript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

/**
 * 렌더러 프로세스의 요청을 수신하여 Electron 버전을 반환하는 핸들러를 등록합니다.
 */
ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

/**
 * contextBridge를 사용하여 렌더러 프로세스의 window 객체에 
 * 안전하게 격리된 API를 노출합니다.
 */
contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
/**
 * 노출된 API를 호출하여 비동기적으로 데이터를 수신합니다.
 */
const fetchVersion = async () => {
  try {
    const version = await window.electronAPI.getVersion()
    console.log(`Electron Version: ${version}`) 
    // Expected Output: "Electron Version: 25.0.0" (버전에 따라 상이)
  } catch (error) {
    console.error('Failed to fetch version:', error)
  }
}

fetchVersion()
```

이러한 구조를 통해 메인 프로세스의 시스템 권한을 렌더러 프로세스에 직접 노출하지 않으면서도, 비동기적(Asynchronous)으로 안전하게 데이터를 교환할 수 있습니다.

## 확장성 설계: 다중 LLM 프로바이더 통합

`bolt.diy` 및 `Open-LLM-VTuber`와 같은 AI 기반 애플리케이션 개발 시, 다양한 LLM(Large Language Model) 프로바이더를 지원하는 설계가 요구됩니다. OpenAI, Anthropic, Google Gemini 등 19개 이상의 서로 다른 프로바이더를 수용하기 위해 인터페이스(Interface) 기반의 추상화 계층을 설계하였습니다.

각 프로바이더는 서로 다른 API 규격(Specification)을 가지고 있으나, 공통된 인터페이스를 상속받아 구현함으로써 다음과 같은 이점을 확보하였습니다.

1. **결합도 감소(Loose Coupling)**: UI 로직과 개별 API 호출 로직을 분리하여 유지보수성을 높입니다.
2. **확장성(Scalability)**: 새로운 프로바이더가 추가되더라도 기존의 비즈니스 로직이나 UI 컴포넌트를 수정할 필요 없이 인터페이스 구현체만 추가하면 됩니다.
3. **일관성(Consistency)**: 모든 프로바이더가 동일한 메서드 시그니처를 가지므로 호출부에서의 예측 가능성이 높아집니다.

## 빌드 및 배포

애플리케이션 개발 완료 후에는 Windows, macOS, Linux를 지원하는 크로스 플랫폼(Cross-platform) 빌드 과정이 수행됩니다. `electron-builder`를 활용하여 각 운영체제별 실행 파일(Executable)을 생성하며, `electron-vite`의 정돈된 빌드 파이프라인을 통해 배포용 패키징 과정을 자동화하였습니다.

운영체제별로 상이한 메뉴 바(Menu Bar) 구성, 창 제어 방식(Window Control), 시스템 트레이(System Tray) 동작 등을 고려한 설정 최적화가 필요하며, 이를 통해 각 플랫폼에 최적화된 사용자 경험을 제공할 수 있습니다.

## 마무리

Electron, Vite, React, TypeScript 조합은 데스크톱 애플리케이션 개발에 있어 높은 생산성과 성능, 그리고 뛰어난 확장성을 제공합니다. 특히 `electron-vite`를 통한 개발 환경 최적화와 인터페이스 기반의 설계는 복잡한 기능을 가진 크로스 플랫폼 앱을 구축하는 데 있어 핵심적인 요소로 작용합니다.
