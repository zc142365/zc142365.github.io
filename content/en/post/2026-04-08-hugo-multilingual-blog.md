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

While analyzing my blog traffic recently, I noticed unexpected visitors from all over the world. It occurred to me that instead of just posting content in Korean, I should build a structure that allows me to communicate with people globally. So, I decided to take the plunge and build a multilingual blog supporting a whopping 8 languages using Hugo. It was quite a massive project, including Korean, English, Japanese, Chinese, French, Spanish, Russian, and even Arabic.

When I first started the Hugo configuration, my biggest dilemma was how to implement the multilingual aspect. Hugo offers two main ways: appending a language code to the filename or separating the `contentDir` for each language. As the volume of posts grows, I felt the filename method would become a management nightmare, so I chose the `contentDir` approach, which divides directories by language. This makes the structure feel much cleaner since the content folders for each language are completely isolated.

Following the Hugo official documentation, I configured the `contentDir` for each language in the `hugo.toml` file.

```toml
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

With this setup, I could manage folders like `content/en` and `content/ko` separately. Since the folder structure was clear, it was easy to modify or manage posts for a specific language without getting confused.

However, translating the posts was only half the battle. I also had to translate UI strings like "Read More" or "Search." I knew that hardcoding these would lead to a maintenance hell later, so I utilized Hugo's `i18n` feature. This method involves creating `.toml` files for each language inside the `i18n` folder to manage UI messages.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

By doing this, I can call them in templates using `{{ i18n "read_more" }}`, and Hugo will automatically fetch the string that matches the current language. For UI translation, this definitely seems like the right way to go.

The biggest hurdle, of course, was the translation work itself. It was nearly impossible for a human to manually translate posts into eight different languages. To solve this, I built an automated translation pipeline using a local LLM. I wrote a Python script that reads the existing Markdown files, sends them to a local LLM API, and saves the translated results back into the designated language folders. At first, the translation quality was inconsistent, but by refining the prompts, I managed to ensure that technical blog terminology was preserved accurately. Thanks to this pipeline, the time required to populate content for eight languages was drastically reduced.

Among all the languages, Arabic (ar) was particularly tricky. Since Arabic is a Right-to-Left (RTL) language, simply translating the text wasn't enough; the entire layout had to be flipped. I had to properly utilize the `direction: rtl;` property in CSS and ensure that the `dir` attribute was dynamically applied to the `html` tag for each language. I let out a sigh when I first saw the broken layout on the Arabic page, but fortunately, I was able to resolve it cleanly by controlling the HTML attributes.

I also encountered unexpected obstacles during the deployment stage. I struggled quite a bit with language code issues while deploying to GitHub Pages, especially with the Chinese setting. I intended to use `zh`, but some environments required `zh-cn`, which caused pathing issues. Ultimately, I had to cross-reference the official documentation with the deployment environment's requirements to match each language code one by one. This process made me realize that a language code isn't just a name—it's a critical key that determines the paths for the entire system.

Lastly, the most important thing in a multilingual blog is communication. Without a comment feature, a blog becomes a one-way bulletin board. I implemented a comment system using `utterances`. Since `utterances` operates based on GitHub Issues, I confirmed that the comment section generates correctly according to the path of each language. This has created an environment where users from all over the world can freely leave their thoughts in their own languages.

Building an 8-language blog taught me that the flow of content and the details of the layout are just as important as the technical configuration. It wasn't just about increasing the number of languages; the process of ensuring that users from each linguistic background felt a sense of familiarity was quite enjoyable. Now, I feel my blog is ready to be read anywhere in the world.