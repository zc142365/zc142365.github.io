---
title: "Implementing Browser Language-Based Automatic Routing on GitHub Pages"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - JavaScript
  - i18n
  - GitHub Pages
  - Geo-routing
  - Hugo
categories:
  - Web
---

## Overview

When operating a multilingual site, an automatic redirection feature that directs users to a path matching their language settings is essential for optimizing User Experience (UX). In this post, we describe a technical method for implementing client-side automatic routing using JavaScript and browser APIs in static hosting environments like GitHub Pages, where server-side logic cannot be modified.

## Constraints of Static Hosting Environments

In typical web server environments (Nginx, Node.js, etc.), you can perform immediate redirection on the server side by analyzing the `Accept-Language` value in the HTTP Request Header. However, GitHub Pages is a hosting service that uses Static Site Generation (SSG), meaning it is not an environment where you can control server-side behavior.

Therefore, instead of server-side redirection, you must adopt a client-side routing approach where a script loaded in the browser detects the client environment and changes the path.

## Core Implementation Mechanism

To resolve potential issues such as infinite redirection and ignoring user intent during automatic routing implementation, we use the following three strategies.

### 1. Browser Language Detection
We identify the user's browser language setting using the `navigator.language` API. Since this value includes ISO 639-1 standard language codes, we parse it and compare it against a list of supported languages.

### 2. Session State Management
To prevent automatic redirection from occurring again when a user manually changes the language, we utilize `sessionStorage`. Once a redirection is successfully performed, a specific flag is recorded in the session storage, ensuring the script does not re-execute as long as that session persists.

### 3. Optimization of Execution Scope
Running the script on every page causes unnecessary computation. Therefore, we use the `.IsHome` variable from the Hugo template engine to restrict the script's execution to only when accessing the root path (`/`).

## Detailed Implementation

The list of supported languages includes a total of 8: `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, and `ar`. Below is the JavaScript code to implement this.

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. 세션 스토리지 내 리디렉션 수행 여부 확인
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. 지원 가능한 언어 코드 목록 (ISO 639-1 기반)
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. navigator.language를 통한 브라우저 언어 정보 추출
    // 예: 'ko-KR' 또는 'en-US' -> 'ko' 또는 'en' 추출
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0];

    // 4. 지원 언어 포함 여부 검증 및 리디렉션 수행
    if (supportedLanguages.includes(shortLang)) {
      // 해당 언어 경로로 이동 (예: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. 현재 세션 동안 리디렉션 재실행 방지를 위한 플래그 저장
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

**I/O Example:**

| Category | Data Value | Notes |
| :--- | :--- | :--- |
| **Input (navigator.language)** | `"ja-JP"` | Browser language setting |
| **Input (sessionStorage)** | `null` | No redirection history |
| **Action** | `window.location.pathname = '/ja/'` | Path change executed |
| **Output (sessionStorage)** | `"languageRedirected": "true"` | Status recorded |

## Performance and Considerations

### Performance Aspect
Since the script runs only once on the root page, its impact on Page Load Performance is minimal. In particular, we used Hugo's conditional templates to prevent the creation of unnecessary DOM (Document Object Model) elements.

### UX Aspect
Automatic redirection is a supplementary tool for user convenience. To account for cases such as VPN usage or discrepancies between browser settings and actual preferred language, an explicit Language Switcher must be placed in the site's Header or Sidebar. The key is to design it so that automatic redirection does not infringe upon the user's choice.