---
title: "Building an 8-Language Multilingual Blog with Hugo"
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

## Overview

As global traffic analysis revealed influxes from various countries, the need to move beyond a single-language blog and build a multilingual support environment became apparent. In this post, I describe the technical process of building a multilingual blog supporting a total of eight languages—including Korean, English, Japanese, Chinese, French, Spanish, Russian, and Arabic—using the Static Site Generator (SSG) Hugo.

## Designing Multilingual Content Structure

There are two main ways to implement multilingualism in Hugo. The first is by appending a language code as a suffix to the filename, and the second is by separating the content directory for each language. As the volume of content increases, the filename-based approach leads to an exponential rise in management complexity. Therefore, this project adopted a structure that operates `contentDir` independently for each language.

Specific configurations are performed in the `[languages]` section of the `hugo.toml` file by specifying the `contentDir` and `weight` for each language.

```toml
# Example hugo.toml configuration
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

By physically separating directories such as `content/en` and `content/ko` through this configuration, I minimized interference when modifying or managing content for a specific language and ensured clarity in the directory structure.

## UI Internationalization using i18n

In addition to the main content, multilingual processing of User Interface (UI) elements such as 'Read More' or 'Search' is essential. Since hardcoding these reduces maintenance efficiency, I utilized Hugo's Internationalization (i18n) feature. This involves managing UI messages by creating language-specific `.toml` files within the `i18n` directory.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

Within the template files, Hugo functions are called as follows to dynamically render strings that match the currently active language.

```html
<!-- templates/partials/read-more.html -->
<!-- Outputs a string automatically translated according to the current language setting -->
<a href="{{ .RelPermalink }}">{{ i18n "read_more" }}</a>

<!-- Output example (KO) -->
<a href="/posts/example/">더 읽기</a>

<!-- Output example (EN) -->
<a href="/posts/example/">Read More</a>
```

## Building an LLM-based Automated Translation Pipeline

Manually translating vast amounts of content across eight languages is inefficient, so I built an automated translation pipeline using a Large Language Model (LLM) running in a local environment. 

The pipeline's operational process is as follows:
1. Load existing Markdown files via a Python script.
2. Send the loaded text to a local LLM API. At this stage, a carefully designed prompt is included to ensure that technical terminology in the blog is not distorted.
3. Receive the translated output and save it as a new Markdown file within the designated language-specific `contentDir`.

This process shortened content creation time and maintained the consistency of technical terms through prompt engineering.

## Handling RTL (Right-to-Left) Layouts

Languages such as Arabic (ar) use a Right-to-Left (RTL) direction where text flows from right to left. This means that beyond simple text translation, the entire layout of the web page must be flipped. 

To solve this, I implemented logic to dynamically insert a `dir` attribute into the HTML `<html>` tag, representing the directionality of the current language.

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

At the CSS level, I controlled the alignment and flow of the layout using the `direction: rtl;` property, designing it to provide a seamless User Experience (UX) for Arabic users.

## Deployment and External Service Integration

During the deployment process via GitHub Pages, path issues occurred due to Language Code settings. In particular, when setting up Chinese (`zh`), some environments required sub-codes like `zh-cn`, so I analyzed the requirements of each deployment environment to align the language codes. I confirmed that a language code is not just a simple name but a key identifier that determines the system's path.

Additionally, I introduced `utterances`, a comment system based on GitHub Issues, to facilitate communication among global users. Since `utterances` creates independent comment sections according to each language's path, user feedback can be systematically collected even in a multilingual environment.

## Conclusion

By utilizing Hugo's `contentDir` separation method, `i18n` features, and layout control through RTL support, I successfully built a multilingual blog supporting eight languages. I confirmed that layout details considering language-specific characteristics, in addition to technical configurations, are key elements that determine the quality of a multilingual service.