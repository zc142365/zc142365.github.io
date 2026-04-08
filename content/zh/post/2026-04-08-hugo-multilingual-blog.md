---
title: "使用 Hugo 构建支持 8 种语言的多语言博客"
date: 2026-04-08T14:38:27+09:00
draft: false
tags:
  - Hugo
  - i18n
  - 博客
  - Go
  - 多语言
categories:
  - Web
---

## 概述

根据全球流量分析结果，发现有来自不同国家的访客流入，因此需要构建超越单一语言基础的多语言 (Multilingual) 支持环境。本文将详细描述利用静态网站生成器 (Static Site Generator, SSG) Hugo 构建支持韩语、英语、日语、中文、法语、西班牙语、俄语、阿拉伯语共 8 种语言的多语言博客的技术过程。

## 多语言内容结构设计

在 Hugo 中实现多语言主要有两种方式。第一种是在文件名后添加语言代码 (Language Code) 作为后缀，第二种是按语言拆分内容目录 (Content Directory)。随着内容量的增加，基于文件名的管理复杂度会呈指数级上升，因此本项目采用了按语言独立运营 `contentDir` 的结构。

具体的配置通过在 `hugo.toml` 文件的 `[languages]` 部分指定各语言的 `contentDir` 和权重 (`weight`) 来完成。

```toml
# hugo.toml 配置示例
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

通过这种配置，将 `content/en`、`content/ko` 等语言目录进行物理隔离，从而在修改或管理特定语言内容时，最大限度地减少干扰并确保目录结构的清晰度。

## 利用 i18n 实现 UI 国际化

除了正文内容外，对 'Read More' 或 'Search' 等用户界面 (User Interface, UI) 元素的多语言处理也必不可少。如果将其硬编码，维护效率会降低，因此我们利用了 Hugo 的国际化 (Internationalization, i18n) 功能。其方式是在 `i18n` 目录下为每种语言创建 `.toml` 文件来管理 UI 消息。

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

在模板文件中，通过如下调用 Hugo 函数，根据当前激活的语言动态渲染相应的字符串。

```html
<!-- templates/partials/read-more.html -->
<!-- 根据当前语言设置自动输出翻译后的字符串 -->
<a href="{{ .RelPermalink }}">{{ i18n "read_more" }}</a>

<!-- 输出示例 (KO) -->
<a href="/posts/example/">더 읽기</a>

<!-- 输出示例 (EN) -->
<a href="/posts/example/">Read More</a>
```

## 构建基于 LLM 的自动翻译流水线

由于手动翻译多达 8 种语言的海量内容非常低效，因此我们构建了一个利用在本地运行的大语言模型 (Large Language Model, LLM) 的自动翻译流水线 (Pipeline)。 

流水线的工作流程如下：
1. 通过 Python 脚本加载现有的 Markdown 文件。
2. 将加载的文本发送到本地 LLM API。此时，会随之发送精心设计的提示词 (Prompt)，以确保技术博客中的专业术语不会被误译。
3. 接收翻译结果，并将其作为新的 Markdown 文件保存到指定的各语言 `contentDir` 中。

通过这一过程，缩短了内容生成时间，并通过提示词工程 (Prompt Engineering) 保持了技术术语的一致性。

## RTL (Right-to-Left) 布局应对

像阿拉伯语 (ar) 这样的语言使用从右向左 (Right-to-Left, RTL) 的书写方式。这不仅意味着文本翻译，还意味着需要反转整个网页的布局。 

为了解决这个问题，我们实现了一套逻辑，在 HTML `<html>` 标签中动态插入表示当前语言方向性的 `dir` 属性。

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

在 CSS 阶段，通过利用 `direction: rtl;` 属性来控制布局的对齐和流向，从而设计出能为阿拉伯语用户提供无违和感的用户体验 (User Experience, UX) 的方案。

## 部署与外部服务集成

在通过 GitHub Pages 进行部署的过程中，出现了由于语言代码 (Language Code) 设置导致的路径问题。特别是设置中文 (`zh`) 时，根据环境的不同，有时会要求使用 `zh-cn` 等细分代码，因此我们分析了各部署环境的要求，并进行了统一语言代码的工作。我们确认了语言代码不仅是简单的名称，更是决定系统路径 (Path) 的核心标识符。

此外，为了促进全球用户之间的交流，我们引入了基于 GitHub Issue 的评论系统 `utterances`。`utterances` 会根据各语言的路径 (Path) 生成独立的评论框，因此即使在多语言环境下，也能系统地收集用户反馈。

## 总结

通过 Hugo 的 `contentDir` 拆分方式、`i18n` 功能以及通过 RTL 支持实现的布局控制，我们成功构建了一个支持 8 种语言的多语言博客。我们发现，不仅是技术设置，考虑到各语言特性的布局细节，也是决定高质量多语言服务的核心要素。