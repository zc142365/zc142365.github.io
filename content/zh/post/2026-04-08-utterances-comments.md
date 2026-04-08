---
title: "基于 GitHub Issues 的博客评论系统 utterances 应用实践"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - utterances
  - GitHub
  - Comments
  - Blog
  - Hugo
categories:
  - Web
---

## 在 Hugo 博客中应用 utterances 评论系统

在使用 Hugo 搭建博客的过程中，总会在某个时刻感到一种“渴求”。每当我写完一篇文章，心里总会产生疑问：“内容写对了吗？”、“其他人是怎么想的呢？”。但因为没有评论功能，博客读起来总觉得像是一个人的日记本。然而，如果为了加入评论功能而破坏了静态网站生成器（SSG）引以为傲的“轻量化”优势，又实在让人有些纠结。

在寻找评论系统的过程中，我也陷入了深思。首先想到的是 Disqus。它名气很大，功能也丰富，但博客上出现的广告让我有些在意，而且最重要的是，它给我的感觉太重了。接着我研究了 giscus，它基于 GitHub Discussions 运行，也是一个非常不错的替代方案。但我想要的是更简单、更直观的东西。

最终，我选择了 utterances。整理一下理由，其实非常明确：

第一，它基于 GitHub Issues 运行。无需构建额外的数据库，直接将我仓库中的 Issue 作为评论存储库，这一点非常有吸引力。
第二，它是开源且完全免费的。
第三，它真的很轻量。这完美契合了我博客“尽可能轻量、快速”的理念。

安装过程比想象中要简单。首先需要安装 GitHub App，在这个过程中，授予其访问我仓库的权限是核心。完成 App 安装后，只需修改 Hugo 主题的配置文件 `params.yml`（或者根据主题不同，可能是在 config 文件中）即可。

在配置时，有几个值需要特别注意：

- `repo`: 需要填写我的 GitHub 用户名和仓库名称。（例如：`username/repo-name`）
- `issue-term`: 用于在创建评论时识别 Issue 的关键词。通常使用 `-` 或特定的单词。
- `theme`: 设置评论框的主题。

这里有一个让我非常满意的功能，那就是暗黑模式自动切换功能。如果设置为 `theme: auto`，评论框会根据用户的浏览器设置或网站主题自动切换明亮或暗黑模式。如果让我自己去实现这个功能，可能会非常麻烦，但现在只需一个选项就能搞定，非常方便。

另外，因为我经营的是多语言博客，之前一直有些担心：如果韩语文章和英语文章混在一起，评论会不会也混在一起呢？经过确认，发现 utterances 是基于 URL 路径来区分 Issue 的，因此评论可以根据语言或文章进行整洁的分离。对于经营多语言博客的人来说，这是一个巨大的优势。

最后，考虑到开发博客的特性，发表评论需要登录，而可以直接使用 GitHub 账号登录这一点非常好。我的读者大多也是开发者，无需额外的注册流程，直接通过 GitHub 进行交流，我认为这是一个很大的加分项。

实际应用时的代码示例可以参考官方文档，配置如下：

```html
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"
        issue-term="pathname"
        redirect-to="https://username.github.io"
        theme="auto"
        mappings="pathname"
        action="allow-anonymous"
        reactions-enabled="true"
        emit-metadata="false"
        input-position="bottom">
</script>
```

完成配置并重新构建博客进行确认后，评论框非常整洁地显示了出来。现在，我可以开始期待有人在我的文章下留下反馈了。比起沉重的服务，选择轻量化的 utterances 真的是一个明智的决定。如果你也在使用 Hugo 运营博客并为评论功能而苦恼，我建议不要犹豫，直接试试 utterances 吧。