---
title: "GitHub Pages에서 브라우저 언어 기반 자동 라우팅 구현하기"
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

## 개요

다국어 사이트(Multilingual Site) 운영 시 사용자 경험(User Experience, UX)을 최적화하기 위해서는 접속자의 언어 설정에 부합하는 경로로 자동 리디렉션(Redirection)하는 기능이 필수적이다. 본 글에서는 서버 측 로직을 수정할 수 없는 GitHub Pages와 같은 정적 호스팅(Static Hosting) 환경에서, JavaScript와 브라우저 API를 활용하여 클라이언트 사이드(Client-side) 기반의 자동 라우팅을 구현하는 기술적 방법을 기술한다.

## 정적 호스팅 환경의 제약 사항

일반적인 웹 서버 환경(Nginx, Node.js 등)에서는 HTTP 요청 헤더(Request Header)의 `Accept-Language` 값을 분석하여 서버 단에서 즉시 리디렉션을 수행할 수 있다. 그러나 GitHub Pages는 정적 사이트 생성(Static Site Generation, SSG) 방식을 사용하는 호스팅 서비스로, 서버 측의 동작을 제어할 수 있는 환경이 아니다.

따라서 서버 사이드 리디렉션 대신, 브라우저에 로드된 스크립트가 클라이언트 환경을 감지하여 경로를 변경하는 클라이언트 사이드 라우팅 방식을 채택해야 한다.

## 핵심 구현 메커니즘

자동 라우팅 구현 시 발생할 수 있는 무한 리디렉션(Infinite Redirection)과 사용자 의도 무시 문제를 해결하기 위해 다음과 같은 세 가지 전략을 사용한다.

### 1. 브라우저 언어 감지
`navigator.language` API를 사용하여 사용자의 브라우저 설정 언어를 식별한다. 이 값은 ISO 639-1 표준 언어 코드를 포함하므로, 이를 파싱하여 지원 가능한 언어 목록과 대조한다.

### 2. 세션 상태 관리
사용자가 수동으로 언어를 변경했을 때 다시 자동 리디렉션이 발생하는 현상을 방지하기 위해 `sessionStorage`를 활용한다. 리디렉션이 성공적으로 수행되면 세션 스토리지에 특정 플래그를 기록하며, 해당 세션이 유지되는 동안에는 스크립트가 재실행되지 않도록 제어한다.

### 3. 실행 범위의 최적화
모든 페이지에서 스크립트가 실행될 경우 불필요한 연산이 발생하므로, Hugo 템플릿 엔진의 `.IsHome` 변수를 사용하여 오직 루트 경로(`/`) 접속 시에만 스크립트가 동작하도록 제한한다.

## 상세 구현

지원하는 언어 목록은 `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar` 총 8개이다. 아래는 이를 구현한 JavaScript 코드이다.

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

**입출력 예시(I/O Example):**

| 구분 | 데이터 값 | 비고 |
| :--- | :--- | :--- |
| **Input (navigator.language)** | `"ja-JP"` | 브라우저 설정 언어 |
| **Input (sessionStorage)** | `null` | 리디렉션 이력 없음 |
| **Action** | `window.location.pathname = '/ja/'` | 경로 변경 실행 |
| **Output (sessionStorage)** | `"languageRedirected": "true"` | 상태 기록 완료 |

## 성능 및 고려 사항

### 성능 측면
해당 스크립트는 루트 페이지에서만 단발성으로 실행되므로 페이지 로드 성능(Page Load Performance)에 미치는 영향은 미미하다. 특히 Hugo의 조건부 템플릿을 사용하여 불필요한 DOM(Document Object Model) 요소 생성을 방지하였다.

### UX 측면
자동 리디렉션은 사용자 편의를 위한 보조 수단이다. VPN 사용이나 브라우저 설정과 실제 선호 언어가 일치하지 않는 경우를 대비하여, 사이트 내 헤더(Header) 또는 사이드바(Sidebar)에 명시적인 언어 선택 메뉴(Language Switcher)를 반드시 배치해야 한다. 자동 리디렉션이 사용자의 선택권을 침해하지 않도록 설계하는 것이 핵심이다.
