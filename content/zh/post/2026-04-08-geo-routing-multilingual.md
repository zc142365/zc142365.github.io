---
title: "在 GitHub Pages 上实现基于浏览器语言的自动路由"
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

## 概述

在运营多语言网站 (Multilingual Site) 时，为了优化用户体验 (User Experience, UX)，实现根据访问者的语言设置自动重定向 (Redirection) 到相应路径的功能至关重要。本文将介绍在无法修改服务器端逻辑的 GitHub Pages 等静态托管 (Static Hosting) 环境中，如何利用 JavaScript 和浏览器 API 实现基于客户端 (Client-side) 的自动路由技术方案。

## 静态托管环境的限制

在一般的 Web 服务器环境（如 Nginx、Node.js 等）中，可以通过分析 HTTP 请求头 (Request Header) 中的 `Accept-Language` 值，在服务器端立即执行重定向。然而，GitHub Pages 是一种使用静态网站生成 (Static Site Generation, SSG) 方式的托管服务，无法控制服务器端的行为。

因此，我们不能采用服务器端重定向，而必须采用客户端路由方式，即通过加载到浏览器中的脚本来检测客户端环境并更改路径。

## 核心实现机制

为了解决实现自动路由时可能出现的无限重定向 (Infinite Redirection) 和忽略用户意图的问题，我们采用了以下三种策略：

### 1. 浏览器语言检测
使用 `navigator.language` API 来识别用户的浏览器设置语言。该值包含 ISO 639-1 标准语言代码，通过对其进行解析，可以与支持的语言列表进行比对。

### 2. 会话状态管理
为了防止用户手动更改语言后再次触发自动重定向，我们利用了 `sessionStorage`。一旦重定向成功执行，就会在 session storage 中记录一个特定的 Flag，从而在当前会话期间控制脚本不再重复执行。

### 3. 执行范围优化
如果脚本在所有页面上都执行，会产生不必要的计算开销。因此，我们使用 Hugo 模板引擎的 `.IsHome` 变量，将脚本限制为仅在访问根路径 (`/`) 时运行。

## 详细实现

支持的语言列表共有 8 个，包括 `ko`、`en`、`ja`、`zh-cn`、`fr`、`es`、`ru`、`ar`。以下是实现该功能的 JavaScript 代码：

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. 检查 sessionStorage 中是否已执行过重定向
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. 支持的语言代码列表 (基于 ISO 639-1)
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. 通过 navigator.language 获取浏览器语言信息
    // 例如: 'ko-KR' 或 'en-US' -> 提取出 'ko' 或 'en'
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0];

    // 4. 验证是否包含支持的语言并执行重定向
    if (supportedLanguages.includes(shortLang)) {
      // 跳转至对应语言路径 (例如: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. 存储 Flag 以防止在当前会话中重复执行重定向
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

**输入输出示例 (I/O Example):**

| 项目 | 数据值 | 备注 |
| :--- | :--- | :--- |
| **Input (navigator.language)** | `"ja-JP"` | 浏览器设置语言 |
| **Input (sessionStorage)** | `null` | 无重定向记录 |
| **Action** | `window.location.pathname = '/ja/'` | 执行路径变更 |
| **Output (sessionStorage)** | `"languageRedirected": "true"` | 状态记录完成 |

## 性能与注意事项

### 性能方面
由于该脚本仅在根页面单次执行，对页面加载性能 (Page Load Performance) 的影响微乎其微。特别是通过使用 Hugo 的条件模板，避免了不必要的 DOM (Document Object Model) 元素生成。

### UX 方面
自动重定向应仅作为提升用户便利性的辅助手段。考虑到用户可能使用 VPN 或浏览器设置与实际偏好语言不一致的情况，务必在网站的 Header 或 Sidebar 中配置明确的语言切换菜单 (Language Switcher)。设计的核心在于确保自动重定向不会侵犯用户的选择权。