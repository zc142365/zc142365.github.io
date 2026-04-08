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

## 在 GitHub Pages 多语言网站中实现基于浏览器语言的自动重定向

在运营多语言博客时，总会遇到一个难题：“当用户访问网站时，如何才能让他们直接看到最方便的语言版本呢？”

我搭建的网站是使用 Hugo 构建并部署在 GitHub Pages 上的静态网站。如果一位使用日语的用户访问我的网站根目录（`example.com/`），却突然看到韩语页面，会发生什么？即便内容再好，从用户体验（UX）的角度来看，也难免会让人感到遗憾。既然不能让所有用户都费力去寻找语言选择菜单，我决定实现一个功能：读取浏览器设置，并自动跳转到相应的语言路径（如 `/ja/` 等）。

### 无法进行服务端重定向的环境

通常情况下，这类功能的标准做法是在 Nginx 配置或 Node.js 等服务器环境中，通过读取请求头中的 `Accept-Language` 来进行处理。然而，GitHub Pages 本质上是一个“静态（Static）”托管服务。这意味着我们无法随心所欲地修改服务器逻辑。

最终，我只有一个选择：**在客户端（浏览器）通过 JavaScript 进行处理**。这相当于让浏览器来承担原本由服务器完成的工作。

### 核心策略：`navigator.language` 与 `sessionStorage`

正如 MDN 文档中所述，通过 `navigator.language` API 可以非常轻松地获取浏览器默认使用的语言。我们只需读取该值，并将其与我支持的语言列表进行比对即可。

但这里有一个需要注意的地方。如果只是简单地检测语言并进行重定向，可能会陷入“无限重定向”或“强制重定向”的问题——即当用户手动切换语言后，页面又会自动跳回原来的语言。例如，一个想看英文内容的韩语用户切换到了英文页面，但每次加载页面时都被重新定向回韩语，这会非常令人烦躁。

因此，我决定利用 `sessionStorage`。通过留下一个标记，告诉程序“在本次会话期间已经执行过基于语言的重定向了”。这样一来，在用户关闭浏览器标签页之前，自动重定向只会触发一次。

### 实现过程

我支持的语言共有 8 种：`ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar`。我创建了一个映射表，并编写了逻辑，使其仅在浏览器语言代码与其中之一匹配时才运行。

此外，这个脚本不需要在整个网站运行，而应该仅在访问根页面（首页）时执行。由于我使用的是 Hugo 模板，利用 Hugo 的内置变量 `.IsHome` 可以非常优雅地处理这个问题。这样，当用户访问其他语言页面（例如 `/en/about/`）时，不会执行多余的脚本，从性能角度来看也是一种优化。

实际应用的代码如下：

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. 从 sessionStorage 中确认是否已经执行过重定向
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. 支持的语言列表映射
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. 检测浏览器语言 (MDN: navigator.language)
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0]; // 'ko-KR' -> 'ko'

    // 4. 确认是否为支持的语言后进行重定向
    if (supportedLanguages.includes(shortLang)) {
      // 跳转到语言路径 (例如: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. 记录本次会话不再进行重定向
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

### 应用后的心得

实际应用并进行测试后，结果令我相当满意。当我将浏览器语言设置为英文并访问时，可以清楚地看到它立即跳转到了 `/en/`。最重要的是，得益于 `sessionStorage`，即使从英文页面返回首页，也不会发生不必要的重复重定向。

当然，这并非完美无缺。对于使用 VPN 或浏览器语言设置与实际偏好语言不符的用户来说，可能仍然会感到不便。因此我认为，在实现此功能时，务必在侧边栏或页眉处清晰地放置一个**“语言手动选择菜单 (Language Switcher)”**。自动重定向应该是“助手”，而不应该是“强制手段”。

虽然受到了静态网站的限制，但正因如此，这反而成了一次深入思考如何利用浏览器 API 和 `sessionStorage` 的宝贵经验。希望这篇文章能为其他想要在 GitHub Pages 上运营多语言网站的开发者提供一些帮助。