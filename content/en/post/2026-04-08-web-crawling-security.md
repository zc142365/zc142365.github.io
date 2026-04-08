---
title: "From Web Crawling to Security Automation"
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

Lately, I've been deeply immersed in automation, building all sorts of things. It started simply with making basic crawlers to scrape product information from websites or extract URLs from specific pages, but it has gradually grown into the realm of security testing automation.

When I first started crawling, I thought the combination of BeautifulSoup and requests was the gold standard. As the official documentation suggests, sending basic requests and parsing HTML was simpler than I expected.

```python
import requests
from bs4 import BeautifulSoup

response = requests.get('https://example.com')
soup = BeautifulSoup(response.text, 'html.parser')
print(soup.title.text)
```

However, as the web became increasingly complex, I felt the limitations of simply fetching HTML. Many modern sites load data later using JavaScript, so a standard HTTP request often results in seeing nothing but a blank screen. That's when I started studying Playwright. Since Playwright can control an actual browser, it was incredibly powerful for handling dynamic pages. Following the examples in the official documentation and launching a browser myself, I found it fascinating that I could automate various actions occurring within the browser, going far beyond simple crawling.

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")
    print(page.title())
    browser.close()
```

While utilizing Playwright, my focus shifted toward security testing automation. Since I could manipulate web pages directly through a browser, it became possible to design scenarios where I could input values into specific fields or click buttons to test for security vulnerabilities.

In particular, when crawling, you often run into IP blocking issues. To solve this, I implemented anonymous crawling by routing through the Tor network. Using Tor allows you to constantly rotate IPs, enabling much freer data collection while avoiding blocks. It seems like there's no better way to scrape large amounts of data while maintaining anonymity.

Taking it a step further, I moved beyond simple data collection to the stage of scanning for actual security vulnerabilities. For this, I used a tool called VulnHunter, a security vulnerability scanner designed based on MCP (Model Context Protocol). This thing is truly impressive; it allowed me to manage and integrate over 70 different security tools in one place. The massive advantage was being able to run scans in an integrated environment without having to manually install each tool and type out individual commands.

It doesn't just dump scan results; I built a structure that automates analysis by integrating AI. I feed the vast amount of security logs found by the scanner into an AI model and have it summarize what the actual risks are and how to remediate them. In the past, a security expert would have had to pore over these logs for hours, but now the AI performs the primary analysis in an instant, completely transforming the workflow.

Of course, crawling and automation aren't always easy. If you blindly send requests too quickly, you're likely to overload the server or get blocked. Because of this, I've made it a habit to always check `robots.txt` first. Moving within the scope permitted by the site owner is fundamental. It is also essential to incorporate appropriate delays between requests, considering `rate limiting`. Finally, legal considerations such as copyright and terms of use for the collected data cannot be overlooked. I learned the hard way that just because something is technically perfect doesn't mean you can use it freely.

I felt it was a bit of a waste to only view these automation tools I built as black text in a terminal. So, I used a framework called Flet to create a GUI. Flet was incredibly convenient because it allows you to create clean, Flutter-like UIs using only Python. Adding features like a "Start Crawling" button, a progress bar to monitor status, and a function to display the result report directly on the screen made it feel like a real "tool."

Ultimately, what started as a simple script evolved into a complete system involving browser control, anonymous networking, security scanning, AI analysis, and a GUI. What began as a simple attempt to scrape some data has shown me that the charm of automation is truly endless. I'm excited to see what other tools I can weave together to build even more efficient systems in the future.