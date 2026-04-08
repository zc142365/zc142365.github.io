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

## Overview

This post describes the process of building an automation pipeline that starts from simple Web Scraping and evolves into Browser Automation, IP blocking evasion using anonymous networks, and MCP (Model Context Protocol)-based security vulnerability scanning and AI analysis. We focus on an architecture where simple script-based tools expand into an integrated security automation system.

## Static and Dynamic Web Data Collection Techniques

Web data collection is divided into two approaches depending on how the target website renders its content.

### 1. Static Page Parsing

For static pages where data is included within the HTML source, we send HTTP requests via the `requests` library and parse the DOM (Document Object Model) structure using `BeautifulSoup`. This method is advantageous due to its low resource consumption and high speed.

```python
import requests
from bs4 import BeautifulSoup

# Set target URL
url = 'https://example.com'

# Perform HTTP GET request
response = requests.get(url)

# Check response code (200 OK)
if response.status_code == 200:
    # Parse HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    # Extract page title
    print(f"Page Title: {soup.title.text}")
else:
    print(f"Error: {response.status_code}")

# [Input Example] URL: https://example.com
# [Output Example] Page Title: Example Domain
```

### 2. Dynamic Page Control

Websites with SPA (Single Page Application) structures, where data is loaded post-render via JavaScript, cannot be scraped using standard HTTP requests alone. To solve this, we implement browser automation using `Playwright`. Playwright controls actual browser engines (Chromium, Firefox, WebKit), allowing access to the final DOM after JavaScript execution is complete.

```python
from playwright.sync_api import sync_playwright

def run_browser_automation(url):
    with sync_playwright() as p:
        # Launch browser instance (set headless=False to visualize the browser)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Navigate to page and wait for network
        page.goto(url)
        
        # Print page title (result after JS execution)
        print(f"Dynamic Page Title: {page.title()}")
        
        browser.close()

# Execution example
run_browser_automation("https://example.com")

# [Input Example] URL: https://example.com
# [Output Example] Dynamic Page Title: Example Domain
```

## Network Anonymity and IP Blocking Mitigation

To resolve IP Blocking issues that occur during large-scale data collection, we adopt a method that routes traffic through the Tor (The Onion Router) network. By utilizing the Tor network, we can perform IP Rotation for every request, allowing us to distribute traffic load that would otherwise concentrate on a single IP and ensure anonymity. This enables stable data collection by bypassing web server Rate Limiting policies.

## MCP-based Security Vulnerability Scanning and AI Analysis

In the stage of detecting security vulnerabilities based on the collected data, we utilize `VulnHunter`. VulnHunter is designed based on MCP (Model Context Protocol), standardizing the interface between different security tools.

### 1. Integrated Scanning Architecture
VulnHunter manages over 70 security tools through a single protocol. This allows users to perform scans in a consistent manner within an integrated environment without needing to master the individual commands of every tool.

### 2. AI-based Automated Log Analysis
To efficiently process the vast amount of Security Logs generated during the scanning process, we integrate LLM (Large Language Model) capabilities. When vulnerability data detected by the scanner is passed as input to the AI model, the AI performs the following tasks:
- Classification of vulnerability Severity
- Contextual analysis of log data
- Generation of summarized Remediation Steps

This structure drastically reduces the time security experts spend on primary log analysis and contributes to maintaining consistency in analysis.

## System Operational Stability and GUI Implementation

### 1. Ensuring Operational Stability
To ensure the stable operation of the automation system, we adhere to the following three elements:
- **Compliance with Robots.txt**: Prioritize checking the crawling permissions defined by the website owner.
- **Applying Rate Limiting**: Set appropriate delays between requests to prevent server overload.
- **Legal Regulatory Review**: Consider data copyrights and Terms of Service during the technical implementation stage.

### 2. GUI (Graphical User Interface) Implementation
To go beyond a terminal-based interface and increase user convenience, we use the `Flet` framework. Flet allows for the construction of desktop-application-level UIs in a Python environment by utilizing the Flutter engine. This enables an integrated control environment where crawling progress can be visualized via a Progress Bar and final security reports can be reviewed immediately on the GUI.

## Conclusion

This system has evolved from a simple data collection script into an integrated automation pipeline encompassing browser control, anonymous network utilization, MCP-based security scanning, AI analysis, and GUI-based control. This modular architecture provides a structural advantage, allowing for flexible expansion even when new security tools or analysis models are added in the future.