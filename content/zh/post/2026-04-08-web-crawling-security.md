---
title: "从 Web Crawling 到安全自动化"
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

## 概述

本文将介绍从简单的 Web Scraping 开始，经过 Browser Automation、利用匿名网络规避 IP 封禁，到基于 MCP (Model Context Protocol) 的安全漏洞扫描及 AI 分析的自动化流水线构建过程。文章将重点围绕从简单的脚本工具扩展为综合性安全自动化系统的架构展开说明。

## 静态与动态 Web 数据采集技术

根据目标网站的渲染方式，Web 数据采集可分为两种方法。

### 1. 静态页面解析 (Static Parsing)

对于数据包含在 HTML 源码中的静态页面，通过 `requests` 库发送 HTTP 请求，并使用 `BeautifulSoup` 解析 DOM (Document Object Model) 结构。这种方式的优点是资源消耗低且速度快。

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

### 2. 动态页面控制 (Dynamic Control)

对于通过 JavaScript 后期加载数据的 SPA (Single Page Application) 结构网站，仅靠常规的 HTTP 请求无法完成数据采集。为了解决这一问题，我们引入了基于 `Playwright` 的 Browser Automation。`Playwright` 通过控制真实的浏览器引擎 (Chromium, Firefox, WebKit)，可以访问反映了 JavaScript 执行结果的最终 DOM。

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

## 网络匿名性与应对 IP 封禁

为了解决在大规模数据采集过程中出现的 IP Blocking 问题，我们采用了经由 Tor (The Onion Router) 网络的方式。利用 Tor 网络可以在每次请求时进行 IP Rotation，从而分散集中在单个 IP 上的流量负载并确保匿名性。这可以绕过 Web 服务器的 Rate Limiting (请求限制) 策略，实现稳定的数据采集。

## 基于 MCP 的安全漏洞扫描与 AI 分析

在基于采集到的数据进行安全漏洞检测的阶段，我们使用 `VulnHunter`。`VulnHunter` 基于 MCP (Model Context Protocol) 设计，实现了不同安全工具之间接口的标准化。

### 1. 集成扫描架构
`VulnHunter` 通过单一协议统一管理 70 多个 Security Tools。通过这种方式，用户无需熟悉每个工具的命令，即可在集成环境中以一致的方式进行扫描。

### 2. 基于 AI 的日志分析自动化
为了高效处理扫描过程中产生的海量 Security Logs，我们结合了 LLM (Large Language Model)。当扫描器将检测到的漏洞数据作为输入传递给 AI 模型时，AI 将执行以下操作：
- 漏洞严重程度 (Severity) 分类
- 日志数据的上下文分析
- 生成处置方案 (Remediation Steps) 摘要

这种结构极大地缩短了以往由安全专家进行的初步日志分析时间，并有助于保持分析的一致性。

## 系统运行稳定性与 GUI 实现

### 1. 确保运行稳定性
为了自动化系统的稳定运行，我们遵循以下三个要素：
- **遵守 Robots.txt**：优先确认网站运营者定义的爬虫允许范围。
- **应用 Rate Limiting**：为了防止服务器负载过高，在请求之间设置适当的延迟 (Delay)。
- **审查法律法规**：在技术实现阶段考虑采集数据的版权及服务条款 (Terms of Service)。

### 2. GUI (Graphical User Interface) 实现
为了超越基于终端的界面并提高用户便利性，我们使用了 `Flet` 框架。`Flet` 允许在 Python 环境中利用 Flutter 引擎构建桌面级 UI。通过这种方式，我们可以将爬虫进度通过进度条 (Progress Bar) 进行可视化，并在 GUI 上即时查看最终的安全报告，从而构建一个集成控制环境。

## 结语

本系统已从简单的 Web 数据采集脚本，进化为涵盖浏览器控制、匿名网络利用、基于 MCP 的安全扫描、AI 分析以及基于 GUI 控制的集成自动化流水线。这种模块化架构具有结构性优势，即使未来添加新的安全工具或分析模型，也能实现灵活扩展。