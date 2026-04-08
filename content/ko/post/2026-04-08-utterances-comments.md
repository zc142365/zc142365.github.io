---
title: "GitHub Issues 기반 블로그 댓글 시스템 utterances 적용기"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - utterances
  - GitHub
  - Comments
  - Blog
  - Hugo
categories:
  - Web
---

## 개요

정적 사이트 생성기(Static Site Generator, SSG)를 활용한 블로그 운영 시, 독자와의 상호작용을 위한 댓글 시스템(Comment System) 도입은 중요한 과제이다. 데이터베이스(Database)를 직접 구축하거나 외부 서비스를 연동할 때, 사이트의 성능(Performance) 저하를 최소화하면서도 효율적인 데이터 관리가 가능한 솔루션을 선택해야 한다.

본 글에서는 GitHub Issues를 데이터 저장소로 활용하는 오픈소스 댓글 시스템인 **utterances**의 아키텍처와 적용 방법, 그리고 주요 설정 옵션에 대해 기술한다.

## 댓글 시스템 선정 배경 및 비교

기존의 상용 댓글 서비스와 오픈소스 대안들을 비교 분석한 결과, 다음과 같은 기술적 판단 근거를 바탕으로 utterances를 선정하였다.

1.  **Disqus**: 가장 높은 인지도를 보유하고 있으나, 광고(Advertisement) 포함 및 무거운 스크립트 로딩으로 인해 초기 로딩 속도(Initial Load Time)에 영향을 줄 수 있다.
2.  **giscus**: GitHub Discussions API를 활용하여 동작하며, utterances보다 확장성이 높으나 설정 과정이 상대적으로 복잡할 수 있다.
3.  **utterances**: GitHub Issues를 기반으로 동작하며, 별도의 서버 인프라 없이 GitHub의 인프라를 그대로 활용한다. 이는 SSG의 핵심 가치인 '경량화(Lightweight)'를 유지하는 데 최적화된 선택이다.

| 비교 항목 | Disqus | giscus | utterances |
| :--- | :--- | :--- | :--- |
| **데이터 저장소** | 자체 데이터베이스 | GitHub Discussions | GitHub Issues |
| **광고 유무** | 있음 (무료 버전 기준) | 없음 | 없음 |
| **리소스 점유** | 높음 | 중간 | 낮음 |
| **인증 방식** | 자체 계정/소셜 로그인 | GitHub 로그인 | GitHub 로그인 |

## 아키텍처 및 동작 원리

utterances는 GitHub의 REST API를 활용하여 동작하는 클라이언트 사이드 스크립트 방식이다. 

1.  **데이터 저장**: 사용자가 작성한 댓글은 지정된 GitHub Repository의 Issue로 생성 및 저장된다.
2.  **식별 메커니즘**: 각 포스트의 URL 경로(Pathname)를 기반으로 고유한 이슈(Issue)를 식별한다. 이를 통해 포스트별로 독립적인 댓글 공간이 생성된다.
3.  **인증 프로세스**: 사용자는 GitHub 계정을 통해 OAuth 인증을 거친 후 댓글을 작성한다. 이는 개발자 중심의 블로그 환경에서 별도의 회원가입 절차를 생략할 수 있는 이점을 제공한다.

## 핵심 구현 및 설정 방법

### 1. GitHub App 설치 및 권한 설정
먼저 GitHub App을 설치하여 해당 레포지토리에 대한 접근 권한(Access Permission)을 부여해야 한다. 이 과정에서 `Issues`에 대한 읽기 및 쓰기 권한이 반드시 포함되어야 한다.

### 2. 클라이언트 스크립트 삽입
Hugo 테마의 레이아웃 파일(예: `layouts/_default/single.html`) 내 댓글이 표시될 위치에 아래의 스크립트를 삽입한다.

```html
<!-- utterances 댓글 시스템 스크립트 설정 -->
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"       <!-- GitHub 사용자명/레포지토리명 -->
        issue-term="pathname"           <!-- 이슈 식별 기준 (URL 경로 사용) -->
        redirect-to="https://username.github.io" <!-- 리다이렉트 대상 URL -->
        theme="auto"                    <!-- 테마 설정 (auto: 시스템 설정 연동) -->
        mappings="pathname"             <!-- 매핑 방식 -->
        action="allow-anonymous"        <!-- 익명 작성 허용 여부 -->
        reactions-enabled="true"        <!-- 이모지 반응 활성화 -->
        emit-metadata="false"           <!-- 메타데이터 전송 여부 -->
        input-position="bottom">        <!-- 입력창 위치 (top/bottom) -->
</script>
```

### 주요 파라미터 상세 설명

*   **`issue-term` & `mappings`**: `pathname`으로 설정할 경우, 현재 페이지의 URL 경로를 기반으로 이슈를 매칭한다. 이는 다국어 블로그(Multilingual Blog) 환경에서도 언어별 경로가 다르므로 댓글 데이터가 혼선 없이 분리되는 효과를 제공한다.
*   **`theme`**: `auto` 옵션을 사용하면 브라우저의 `prefers-color-scheme` 미디어 쿼리를 감지하여 다크 모드(Dark Mode)와 라이트 모드(Light Mode)를 자동으로 전환한다.
*   **`repo`**: 댓글이 저장될 대상 레포지토리를 명시한다.

## 성능 및 결과

설정 완료 후 빌드(Build) 및 배포(Deployment)를 진행한 결과, 다음과 같은 기술적 이점이 확인되었다.

1.  **리소스 최적화**: 외부 라이브러리 로딩에 따른 성능 저하가 미미하며, Lighthouse 성능 지표에서 긍정적인 결과를 유지한다.
2.  **데이터 무결성**: URL 기반의 매핑 방식을 통해 포스트 간 댓글 데이터 간섭이 발생하지 않음을 확인하였다.
3.  **사용자 경험(UX)**: GitHub 계정을 보유한 개발자 사용자에게 별도의 인증 절차 없이 즉각적인 피드백(Feedback) 환경을 제공한다.

## 마무리

GitHub Issues 기반의 utterances는 정적 사이트의 경량성을 유지하면서도 강력한 댓글 기능을 구현할 수 있는 최적의 솔루션이다. 특히 별도의 데이터베이스 관리 비용이 발생하지 않으며, GitHub 생태계 내에서 모든 데이터가 관리된다는 점에서 운영 효율성이 매우 높다. Hugo를 포함한 SSG 기반 블로그 운영자에게 안정적이고 가벼운 상호작용 도구로 권장된다.
