---
title: "How I Created a Blog"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "From choosing the Hexo framework to theme configuration"
---

## Why the Framework?

To create a blog quickly, I looked for a framework that made it easy to create a static blog.

## Found and selected frameworks

### Framework type

Jekyll, hugo, hexo

### framework of your choice

There are many themes and I chose hexo because it contained the theme I wanted.

## hexo installation process

1. Install node.js and npm (required)

* Installer download address : <https://nodejs.org/>
* I used node 18.17.1 version

2. Install another package manager (optional)  
   I used cmd in a windows environment

* Entered command

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  Restart terminal

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. Installing and using hexo

* Since I installed pnpm, I will explain based on pnpm.
* hexo installation address : <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* Restart terminal and create hexo project

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* Install required packages for hexo project with pnpm from project

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* Find a theme to apply to your hexo project  
  address : <https://hexo.io/themes/index.html>

    
  I chose vivia among several themes.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* Theme settings need to be written in \_config.yml inside the project.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* The vivia theme requires other settings, so \_config.vivia.yml must also be written.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* After creating the page, deploy the hexo project.  
  And the hexo command can be found at <https://hexo.io/docs>

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* After entering the above command, deployment is completed at localhost:4000 and connection is possible.  
  The above must be done after creating a repository on github.  
  If you have confirmed that the server has been deployed well, set it in \_config.yml to deploy to github.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* This command is a hexo command for deployment and should be performed assuming that you have completed setting \_config.yml and set up a github account.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* If you’ve made it this far, distribution will have been successful.

If there is anything you don’t know about this article, please email [zc142365@gmail.com](mailto:zc142365@gmail.com)

## Next post planned

My next article will be about language localization or cloud engineering for my blog.


[Languageization for each country with javascript](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "Languageization for each country with javascript")
[Reasons for writing a development blog](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "Reasons for writing a development blog")