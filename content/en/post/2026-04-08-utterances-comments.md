---
title: "Implementing utterances: A GitHub Issues-based Blog Comment System"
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

## Implementing the utterances Comment System on a Hugo Blog

When running a blog with Hugo, there comes a point where you start feeling a certain sense of thirst. After finishing a post, you find yourself wondering, "Is this content correct?" or "What do others think?" But without a comment feature, it feels more like a private diary where you're just talking to yourself. However, I didn't want to compromise the "lightweight" nature of a Static Site Generator (SSG) by adding a heavy comment system.

I spent a lot of time weighing my options. The first thing that came to mind was Disqus. It's very famous and feature-rich, but the ads were a bit distracting, and above all, it felt too heavy. Next, I looked into giscus. It works based on GitHub Discussions, which is a pretty good alternative. However, I wanted something simpler and more intuitive.

In the end, I chose utterances. The reasons were quite clear.

First, it operates based on GitHub Issues. The idea of using the Issues in my repository as a comment storage without needing to build a separate database was very appealing.
Second, it is open-source and completely free.
Third, it is incredibly lightweight. It perfectly aligned with my blog's philosophy of being "as light and fast as possible."

The installation process was simpler than I expected. First, you need to install the GitHub App, and the key is granting it permission to access your repository. Once the App installation is complete, you just need to modify your Hugo theme's configuration file, such as `params.yml` (though the method may vary depending on the theme, it's usually in the config file).

There are a few values you need to watch carefully when configuring:

- `repo`: You must enter your GitHub username and the repository name. (e.g., `username/repo-name`)
- `issue-term`: This is the keyword used to identify the issue when creating a comment. Usually, a `-` or a specific word is used.
- `theme`: This determines the theme of the comment section.

One feature I absolutely loved is the automatic dark mode switching. If you set `theme: auto`, the comment section automatically switches between light and dark modes to match the user's browser settings or the site's theme. Implementing this manually would have been quite a chore, so having it solved with a single option was incredibly convenient.

Another concern I had was because I aim to run a multilingual blog. If I have a mix of Korean and English posts, wouldn't the comments get all mixed up? However, I found that utterances distinguishes issues based on the URL path, which means comments are cleanly separated by language or by post. This seems like a huge advantage for those running multilingual blogs.

Lastly, given the nature of a development blog, users need to log in to leave a comment. The fact that they can log in directly with their GitHub account is a big plus. Since most of my readers are likely developers, being able to communicate via GitHub without a separate sign-up process is a significant merit.

For the actual implementation, you can configure the code as shown in the official documentation:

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

After finishing the setup and rebuilding the blog, the comment section appeared perfectly. Now, I can look forward to the feedback someone might leave on my posts. Choosing the lightweight utterances over a heavy service was definitely the right decision. If you are running a Hugo blog and struggling with a comment feature, I highly recommend giving utterances a try without hesitation.