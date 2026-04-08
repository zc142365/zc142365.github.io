---
title: "Implementing Browser Language-Based Automatic Routing on GitHub Pages"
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

## Implementing Automatic Redirection Based on Browser Language for Multilingual GitHub Pages Sites

When running a multilingual blog, there is one question that always comes up: "How can I show the user the most convenient language immediately when they access the site?"

My site is a static site built with Hugo and hosted on GitHub Pages. If a Japanese-speaking user accesses my site's root URL (`example.com/`) and is suddenly greeted by a Korean page, it can lead to a poor User Experience (UX), no matter how good the content is. Since I can't expect every user to hunt through a language selection menu, I decided to implement a feature that reads the browser settings and automatically redirects them to the appropriate language path (such as `/ja/`).

### An Environment Where Server-Side Redirection is Impossible

Normally, the standard way to handle this is to read the `Accept-Language` header in a server environment like Nginx or Node.js. However, GitHub Pages is, quite literally, a "static" hosting service. This means I don't have the freedom to manipulate server logic.

Ultimately, I had only one option: **handling it on the client side (browser) using JavaScript.** It’s essentially making the browser do the work that the server would typically handle.

### Core Strategy: `navigator.language` and `sessionStorage`

As seen in the MDN documentation, we can easily find out which language the browser uses via the `navigator.language` API. We can simply read this value and compare it against my list of supported languages.

However, there is one crucial thing to watch out for. If you simply detect the language and redirect, you might run into "infinite redirection" or "forced redirection" issues when a user manually changes their language. For example, if a Korean user wants to read English content and moves to the English page, but the page redirects them back to Korean every time it loads, it becomes quite frustrating.

To solve this, I decided to use `sessionStorage`. I leave a "mark" saying, "An language-based redirection has already been performed during this session." This ensures that the automatic redirection only triggers once per session, until the user closes their browser tab.

### Implementation Process

I support a total of 8 languages: `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, and `ar`. I created a mapping table for these languages and wrote the logic so that it only triggers when the browser language code matches one of them.

Also, this script doesn't need to run across the entire site. It should only execute when the user accesses the root page (homepage). Since I am using Hugo templates, I can handle this very cleanly using Hugo's built-in `.IsHome` variable. This also provides a performance benefit, as the unnecessary script won't run when the user is on other language pages (e.g., `/en/about/`).

The actual code I applied is as follows:

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. Check sessionStorage to see if redirection has already occurred
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. Map of supported languages
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. Detect browser language (MDN: navigator.language)
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0]; // 'ko-KR' -> 'ko'

    // 4. Check if it's a supported language and redirect
    if (supportedLanguages.includes(shortLang)) {
      // Move to the language path (e.g., /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. Record that redirection has occurred for this session
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

### Reflections After Implementation

After applying it and testing, the results were quite satisfying. When I accessed the site with my browser language set to English, I could see it immediately redirecting to `/en/`. Most importantly, thanks to `sessionStorage`, I loved that it didn't repeatedly redirect even if I navigated back to the home page from an English page.

Of course, it isn't perfect. It might still be inconvenient for users who use a VPN or whose actual language preference differs from their browser settings. Therefore, I believe that when implementing this feature, you must clearly place a **"Language Switcher"** in the sidebar or header. Automatic redirection should be a "helper," not a "requirement."

Despite the constraints of a static site, it was a rewarding experience that allowed me to think deeply about how to utilize Browser APIs and `sessionStorage`. I hope this post is helpful to other developers looking to run multilingual sites on GitHub Pages.