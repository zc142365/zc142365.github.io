---
title: "Hugo로 8개 언어 다국어 블로그 구축하기"
date: 2026-04-08T14:38:27+09:00
draft: false
tags:
  - Hugo
  - i18n
  - Blog
  - Go
  - Multilingual
categories:
  - Web
---

## 개요

글로벌 트래픽 분석 결과, 다양한 국가의 사용자 유입이 확인됨에 따라 단일 언어 기반의 블로그를 넘어 다국어(Multilingual) 지원 환경 구축이 필요해졌다. 본 포스팅에서는 정적 사이트 생성기(Static Site Generator, SSG)인 Hugo를 활용하여 한국어, 영어, 일본어, 중국어, 프랑스어, 스페인어, 러시아어, 아랍어 등 총 8개 국어를 지원하는 다국어 블로그를 구축한 기술적 과정을 기술한다.

## 다국어 콘텐츠 구조 설계

Hugo에서 다국어를 구현하는 방식은 크게 두 가지로 나뉜다. 첫째는 파일명 뒤에 언어 코드(Language Code)를 접미사로 붙이는 방식이며, 둘째는 각 언어별로 콘텐츠 디렉토리(Content Directory)를 분리하는 방식이다. 콘텐츠의 양이 증가할수록 파일명 기반 방식은 관리 복잡도가 기하급수적으로 상승하므로, 본 프로젝트에서는 `contentDir`을 언어별로 독립적으로 운영하는 구조를 채택하였다.

구체적인 설정은 `hugo.toml` 파일 내 `[languages]` 섹션에서 각 언어별 `contentDir`과 가중치(`weight`)를 지정하여 수행한다.

```toml
# hugo.toml 설정 예시
[languages]
  [languages.en]
    languageName = 'English'
    contentDir = 'content/en'
    weight = 1
  [languages.ko]
    languageName = '한국어'
    contentDir = 'content/ko'
    weight = 2
```

이와 같은 설정을 통해 `content/en`, `content/ko` 등 언어별 디렉토리를 물리적으로 분리함으로써, 특정 언어의 콘텐츠를 수정하거나 관리할 때 발생하는 간섭을 최소화하고 디렉토리 구조의 명확성을 확보하였다.

## i18n을 활용한 UI 국제화

콘텐츠 본문 외에도 'Read More' 또는 'Search'와 같은 사용자 인터페이스(User Interface, UI) 요소의 다국어 처리가 필수적이다. 이를 하드코딩할 경우 유지보수 효율이 저하되므로, Hugo의 국제화(Internationalization, i18n) 기능을 활용하였다. `i18n` 디렉토리 내에 언어별 `.toml` 파일을 생성하여 UI 메시지를 관리하는 방식이다.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

템플릿 파일 내에서는 다음과 같이 Hugo 함수를 호출하여 현재 활성화된 언어에 맞는 문자열을 동적으로 렌더링한다.

```html
<!-- templates/partials/read-more.html -->
<!-- 현재 언어 설정에 따라 자동으로 번역된 문자열 출력 -->
<a href="{{ .RelPermalink }}">{{ i18n "read_more" }}</a>

<!-- 출력 예시 (KO) -->
<a href="/posts/example/">더 읽기</a>

<!-- 출력 예시 (EN) -->
<a href="/posts/example/">Read More</a>
```

## LLM 기반 자동 번역 파이프라인 구축

8개 국어에 달하는 방대한 콘텐츠를 수동으로 번역하는 것은 비효율적이므로, 로컬 환경에서 구동되는 대규모 언어 모델(Large Language Model, LLM)을 활용한 자동 번역 파이프라인을 구축하였다. 

파이프라인의 동작 프로세스는 다음과 같다.
1. Python 스크립트를 통해 기존 마크다운(Markdown) 파일을 로드한다.
2. 로드된 텍스트를 로컬 LLM API로 전송한다. 이때 기술 블로그의 전문 용어가 왜곡되지 않도록 정교하게 설계된 프롬프트(Prompt)를 함께 전달한다.
3. 번역된 결과물을 수신하여 지정된 언어별 `contentDir` 내에 새로운 마크다운 파일로 저장한다.

이 과정을 통해 콘텐츠 생성 시간을 단축하였으며, 프롬프트 엔지니어링을 통해 기술 용어의 일관성을 유지하였다.

## RTL(Right-to-Left) 레이아웃 대응

아랍어(ar)와 같은 언어는 글자가 오른쪽에서 왼쪽으로 흐르는 RTL(Right-to-Left) 방식을 사용한다. 이는 단순한 텍스트 번역을 넘어 웹 페이지의 레이아웃 전체를 반전시켜야 함을 의미한다. 

이를 해결하기 위해 HTML `<html>` 태그에 현재 언어의 방향성을 나타내는 `dir` 속성을 동적으로 삽입하는 로직을 구현하였다.

```html
<!-- layouts/_default/baseof.html -->
<!DOCTYPE html>
<html lang="{{ .Language.Lang }}" dir="{{ if eq .Language.Lang "ar" }}rtl{{ else }}ltr{{ end }}">
<head>
    ...
</head>
<body>
    ...
</body>
</html>
```

CSS 단계에서는 `direction: rtl;` 속성을 활용하여 레이아웃의 정렬 및 흐름을 제어함으로써, 아랍어 사용자에게 이질감 없는 사용자 경험(User Experience, UX)을 제공하도록 설계하였다.

## 배포 및 외부 서비스 통합

GitHub Pages를 통한 배포 과정에서 언어 코드(Language Code) 설정에 따른 경로 이슈가 발생하였다. 특히 중국어(`zh`) 설정 시 환경에 따라 `zh-cn` 등의 세부 코드를 요구하는 경우가 있어, 각 배포 환경의 요구사항을 분석하여 언어 코드를 일치시키는 작업을 수행하였다. 언어 코드는 단순한 명칭이 아니라 시스템의 경로(Path)를 결정하는 핵심 식별자임을 확인하였다.

또한, 글로벌 사용자 간의 소통을 위해 GitHub Issue 기반의 댓글 시스템인 `utterances`를 도입하였다. `utterances`는 각 언어별 경로(Path)에 맞춰 독립적인 댓글창을 생성하므로, 다국어 환경에서도 사용자 피드백을 체계적으로 수집할 수 있다.

## 마무리

Hugo의 `contentDir` 분리 방식, `i18n` 기능, 그리고 RTL 대응을 통한 레이아웃 제어를 통해 8개 국어를 지원하는 다국어 블로그를 성공적으로 구축하였다. 기술적 설정뿐만 아니라 언어별 특성을 고려한 레이아웃 디테일이 완성도 높은 다국어 서비스를 결정짓는 핵심 요소임을 확인하였다.
