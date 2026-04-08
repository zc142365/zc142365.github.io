---
title: "웹 크롤링부터 보안 자동화까지"
date: 2026-04-08T14:41:13+09:00
draft: false
tags:
  - Crawler
  - Playwright
  - Security
  - Python
  - Tor
categories:
  - Security
---

## 개요

본 글에서는 단순한 웹 데이터 수집(Web Scraping)에서 시작하여, 브라우저 자동화(Browser Automation), 익명 네트워크를 활용한 IP 차단 회피, 그리고 MCP(Model Context Protocol) 기반의 보안 취약점 스캐닝 및 AI 분석으로 이어지는 자동화 파이프라인의 구축 과정을 기술한다. 단순 스크립트 형태의 도구가 통합적인 보안 자동화 시스템으로 확장되는 아키텍처를 중심으로 설명한다.

## 정적 및 동적 웹 데이터 수집 기술

웹 데이터 수집은 대상 웹사이트의 렌더링 방식에 따라 두 가지 접근법으로 구분된다.

### 1. 정적 페이지 파싱(Static Parsing)

HTML 소스 내에 데이터가 포함된 정적 페이지의 경우, `requests` 라이브러리를 통해 HTTP 요청을 보내고 `BeautifulSoup`을 사용하여 DOM(Document Object Model) 구조를 파싱한다. 이 방식은 리소스 소모가 적고 속도가 빠르다는 장점이 있다.

```python
import requests
from bs4 import BeautifulSoup

# 대상 URL 설정
url = 'https://example.com'

# HTTP GET 요청 수행
response = requests.get(url)

# 응답 코드 확인 (200 OK)
if response.status_code == 200:
    # HTML 파싱
    soup = BeautifulSoup(response.text, 'html.parser')
    # 페이지 제목 추출
    print(f"Page Title: {soup.title.text}")
else:
    print(f"Error: {response.status_code}")

# [Input Example] URL: https://example.com
# [Output Example] Page Title: Example Domain
```

### 2. 동적 페이지 제어(Dynamic Control)

자바스크립트(JavaScript)를 통해 데이터가 사후 로드되는 SPA(Single Page Application) 구조의 웹사이트는 일반적인 HTTP 요청만으로는 데이터 수집이 불가능하다. 이를 해결하기 위해 `Playwright`를 활용한 브라우저 자동화를 도입한다. Playwright는 실제 브라우저 엔진(Chromium, Firefox, WebKit)을 제어하여 자바스크립트 실행 결과가 반영된 최종 DOM에 접근할 수 있게 한다.

```python
from playwright.sync_api import sync_playwright

def run_browser_automation(url):
    with sync_playwright() as p:
        # 브라우저 인스턴스 실행 (headless=False 설정 시 브라우저 시각화 가능)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # 페이지 이동 및 네트워크 대기
        page.goto(url)
        
        # 페이지 타이틀 출력 (JS 실행 완료 후의 결과값)
        print(f"Dynamic Page Title: {page.title()}")
        
        browser.close()

# 실행 예시
run_browser_automation("https://example.com")

# [Input Example] URL: https://example.com
# [Output Example] Dynamic Page Title: Example Domain
```

## 네트워크 익명성 및 IP 차단 대응

대량의 데이터를 수집하는 과정에서 발생하는 IP 차단(IP Blocking) 문제를 해결하기 위해 Tor(The Onion Router) 네트워크를 경유하는 방식을 채택한다. Tor 네트워크를 활용하면 요청 시마다 IP 주소를 순환(IP Rotation)시킬 수 있어, 단일 IP에 집중되는 트래픽 부하를 분산하고 익명성을 확보할 수 있다. 이는 웹 서버의 Rate Limiting(요청 제한) 정책을 우회하여 안정적인 데이터 수집을 가능하게 한다.

## MCP 기반 보안 취약점 스캐닝 및 AI 분석

수집된 데이터를 바탕으로 보안 취약점을 탐지하는 단계에서는 `VulnHunter`를 활용한다. VulnHunter는 MCP(Model Context Protocol)를 기반으로 설계되어, 서로 다른 보안 도구 간의 인터페이스를 표준화한다.

### 1. 통합 스캐닝 아키텍처
VulnHunter는 70개 이상의 보안 도구(Security Tools)를 하나의 프로토콜로 통합 관리한다. 이를 통해 사용자는 개별 도구의 명령어를 숙지할 필요 없이, 통합된 환경에서 일관된 방식으로 스캔을 수행할 수 있다.

### 2. AI 기반 로그 분석 자동화
스캐닝 과정에서 생성되는 방대한 양의 보안 로그(Security Logs)를 효율적으로 처리하기 위해 LLM(Large Language Model)을 결합한다. 스캐너가 탐지한 취약점 데이터를 AI 모델에 입력값으로 전달하면, AI는 다음과 같은 작업을 수행한다.
- 취약점의 위험도(Severity) 분류
- 로그 데이터의 문맥적 분석
- 조치 방안(Remediation Steps) 요약 생성

이러한 구조는 보안 전문가가 수행하던 1차 로그 분석 시간을 획기적으로 단축하며, 분석의 일관성을 유지하는 데 기여한다.

## 시스템 운영 안정성 및 GUI 구현

### 1. 운영 안정성 확보
자동화 시스템의 안정적인 운영을 위해 다음 세 가지 요소를 준수한다.
- **Robots.txt 준수**: 웹사이트 운영자가 정의한 크롤링 허용 범위를 우선적으로 확인한다.
- **Rate Limiting 적용**: 서버 부하를 방지하기 위해 요청 간 적절한 지연 시간(Delay)을 설정한다.
- **법적 규제 검토**: 수집 데이터의 저작권 및 이용 약관(Terms of Service)을 기술적 구현 단계에서 고려한다.

### 2. GUI(Graphical User Interface) 구현
터미널 기반의 인터페이스를 넘어 사용자 편의성을 높이기 위해 `Flet` 프레임워크를 사용한다. Flet은 Python 환경에서 Flutter 엔진을 활용하여 데스크톱 애플리케이션 수준의 UI를 구축할 수 있게 한다. 이를 통해 크롤링 진행 상태를 프로그레스 바(Progress Bar)로 시각화하고, 최종 보안 리포트를 GUI 상에서 즉시 확인할 수 있는 통합 제어 환경을 구축한다.

## 마무리

본 시스템은 단순 데이터 수집 스크립트에서 시작하여 브라우저 제어, 익명 네트워크 활용, MCP 기반 보안 스캔, AI 분석, 그리고 GUI 기반 제어까지 아우르는 통합 자동화 파이프라인으로 진화하였다. 이러한 모듈형 아키텍처는 향후 새로운 보안 도구나 분석 모델이 추가되더라도 유연하게 확장될 수 있는 구조적 이점을 가진다.
