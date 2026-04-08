---
title: "我是如何创建博客的"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "从选择 Hexo 框架到配置主题"
---

## 为什么选择这个框架？

为了快速创建一个博客，我寻找了一个能够轻松创建静态博客的框架。

## 寻找并选择框架

### 框架类型

Jekyll, hugo, hexo

### 你选择的框架

有很多主题可选，我选择了 hexo，因为它包含了我想用的主题。

## hexo 安装过程

1. 安装 node.js 和 npm (必选)

* 安装程序下载地址 : <https://nodejs.org/>
* 我使用的是 node 18.17.1 版本

2. 安装另一个包管理器 (可选)  
   我在 Windows 环境下使用了 cmd

* 输入命令

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  重启终端

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. 安装并使用 hexo

* 由于我安装了 pnpm，我将基于 pnpm 进行说明。
* hexo 安装地址 : <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* 重启终端并创建 hexo 项目

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* 在项目中使用 pnpm 安装 hexo 项目所需的包

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* 寻找适用于你 hexo 项目的主题  
  地址 : <https://hexo.io/themes/index.html>

    
  在众多主题中，我选择了 vivia。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* 主题设置需要写在项目内的 \_config.yml 中。

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* vivia 主题还需要其他设置，因此必须编写 \_config.vivia.yml。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* 创建页面后，部署 hexo 项目。  
  hexo 命令可以在 <https://hexo.io/docs> 中找到。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* 输入上述命令后，部署将在 localhost:4000 完成并可以进行连接。  
  上述步骤必须在 github 上创建仓库之后进行。  
  如果你确认服务器已成功部署，请在 \_config.yml 中进行设置以部署到 github。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* 该命令是用于部署的 hexo 命令，应在完成 \_config.yml 设置并配置好 github 账号的前提下执行。

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* 如果你已经走到了这一步，那么发布应该已经成功了。

如果对本文有任何疑问，请发送邮件至 [zc142365@gmail.com](mailto:zc142365@gmail.com)

## 下篇预告

我的下一篇文章将关于博客的语言本地化或云工程。


[使用 javascript 实现各国语言本地化](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "使用 javascript 实现各国语言本地化")
[写开发博客的原因](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "写开发博客的原因")