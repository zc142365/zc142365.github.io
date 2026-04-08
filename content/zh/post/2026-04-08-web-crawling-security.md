---
title: "从 Web Crawling 到安全自动化"
date: 2026-04-08T14:41:13+09:00
draft: false
tags:
  - 爬虫
  - Playwright
  - 安全
  - Python
  - Tor
categories:
  - 安全
---

最近我沉迷于自动化，一直在尝试做各种东西。起初只是做一些简单的爬虫，比如从网站抓取商品信息或提取特定页面的 URL，但随着规模不断扩大，现在已经涉足到了安全测试自动化的领域。

最初开始做爬虫时，我以为 BeautifulSoup 和 requests 的组合就是最完美的了。按照官方文档的操作，发送基础请求并解析 HTML 似乎比想象中要简单得多。

```python
import requests
from bs4 import BeautifulSoup

response = requests.get('https://example.com')
soup = BeautifulSoup(response.text, 'html.parser')
print(soup.title.text)
```

但随着 Web 变得越来越复杂，我发现仅仅获取 HTML 是有局限性的。现在的网站很多都是通过 JavaScript 异步加载数据的，使用普通的 HTTP 请求往往只能看到一个空白页面。于是我开始学习 Playwright。Playwright 可以控制真实的浏览器，在处理动态页面方面非常强大。跟着官方文档的示例亲自运行浏览器后，我发现它不仅能进行简单的爬虫操作，还能自动化浏览器内的各种动作，这一点非常有吸引力。

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")
    print(page.title())
    browser.close()
```

利用 Playwright 的过程中，我的目光转向了安全测试自动化。既然可以直接通过浏览器操作网页，那么编写测试场景——比如在特定的输入框中填入值或点击按钮来测试是否存在安全漏洞——就变得可行了。

特别是在做爬虫时，经常会遇到 IP 被封禁的问题。为了解决这个问题，我尝试通过 Tor 网络来实现匿名爬虫。使用 Tor 可以不断轮换 IP，从而在规避封禁的同时更自由地收集数据。在保持匿名性的前提下抓取大量数据，这似乎是最好的方法。

在此基础上，我更进一步，从单纯的数据收集转向了扫描安全漏洞本身。这时我用到了一个叫 VulnHunter 的家伙，它是一个基于 MCP (Model Context Protocol) 设计的安全漏洞扫描器。这东西真的很厉害，它能将 70 多个安全工具整合在一起进行管理。无需逐一安装工具或输入命令，直接在集成环境中运行扫描，这是一个巨大的优势。

我并没有止步于仅仅输出扫描结果，而是构建了一个结合 AI 实现自动化分析的结构。我将扫描器发现的大量安全日志交给 AI 模型，让它总结这些日志实际存在哪些风险以及应该如何采取措施。以前安全专家可能需要盯着看好几个小时的日志，现在 AI 瞬间就能完成初步分析，这让工作流程发生了翻天覆地的变化。

当然，爬虫和自动化并非一帆风顺。如果盲目地快速发送请求，很容易给服务器造成负担或被封禁。因此，我养成了先检查 `robots.txt` 的习惯，因为在网站管理员允许的范围内活动是基本原则。此外，考虑到 `rate limiting`，在请求之间加入适当的延迟也是必不可少的。最后，收集数据的版权或使用条款等法律方面的考量也不容忽视。我深刻体会到，技术上完美并不意味着可以随意使用。

仅仅在终端里看着黑底白字的自动化工具，总觉得有点遗憾。于是我尝试使用 Flet 框架来构建 GUI。Flet 非常方便，只需使用 Python 就能做出具有 Flutter 风格的简洁 UI。通过添加“开始爬取”按钮、通过进度条查看进度以及直接在屏幕上显示结果报告等功能，它确实更有“工具”的感觉了。

最终，从一个简单的脚本开始，演变成了一个涵盖浏览器控制、匿名网络利用、安全扫描、AI 分析以及 GUI 的完整系统。起初只是想抓点数据，但随着研究的深入，我感到自动化的魅力无穷无尽。我很期待未来还能结合哪些工具来构建更高效的系统。