---
title: "كيف أنشأت مدونة"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "من اختيار framework Hexo إلى إعداد القالب"
---

## لماذا الـ Framework؟

لإنشاء مدونة بسرعة، بحثت عن framework يسهل عملية إنشاء مدونة static.

## الأطر التي وجدتها واخترتها

### نوع الـ Framework

Jekyll, hugo, hexo

### الـ framework الذي اخترته

هناك العديد من القوالب (themes)، وقد اخترت hexo لأنه يحتوي على القالب الذي أريده.

## عملية تثبيت hexo

1. تثبيت node.js و npm (مطلوب)

* رابط تحميل المثبت: <https://nodejs.org/>
* استخدمت إصدار node 18.17.1

2. تثبيت مدير حزم آخر (اختياري)  
   استخدمت cmd في بيئة windows

* إدخال الأمر

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  إعادة تشغيل الـ terminal

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. تثبيت واستخدام hexo

* بما أنني قمت بتثبيت pnpm، سأقوم بالشرح بناءً على pnpm.
* رابط تثبيت hexo: <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* إعادة تشغيل الـ terminal وإنشاء مشروع hexo

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* تثبيت الحزم المطلوبة لمشروع hexo باستخدام pnpm من داخل المشروع

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* البحث عن قالب لتطبيقه على مشروع hexo الخاص بك  
  الرابط: <https://hexo.io/themes/index.html>

    
  لقد اخترت vivia من بين عدة قوالب.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* يجب كتابة إعدادات القالب في ملف \_config.yml داخل المشروع.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* يتطلب قالب vivia إعدادات أخرى، لذا يجب أيضاً كتابة ملف \_config.vivia.yml.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* بعد إنشاء الصفحة، قم بعمل deploy لمشروع hexo.  
  ويمكن العثور على أوامر hexo في <https://hexo.io/docs>

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* بعد إدخال الأمر أعلاه، ستكتمل عملية الـ deployment على localhost:4000 ويكون الاتصال ممكناً.  
  يجب القيام بذلك بعد إنشاء repository على github.  
  إذا تأكدت من أن الـ server قد تم عمل deploy له بشكل جيد، فقم بضبط الإعدادات في \_config.yml للقيام بالـ deploy إلى github.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* هذا الأمر هو أمر hexo مخصص للـ deployment، ويجب تنفيذه بافتراض أنك أكملت إعداد \_config.yml وأعددت حساب github.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* إذا وصلت إلى هذه المرحلة، فستكون عملية التوزيع قد تمت بنجاح.

إذا كان هناك أي شيء غير واضح في هذا المقال، يرجى مراسلتي عبر البريد الإلكتروني [zc142365@gmail.com](mailto:zc142365@gmail.com)

## المقال القادم المخطط له

مقالتي القادمة ستكون عن localization اللغات أو cloud engineering لمدونتي.


[Languageization for each country with javascript](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "Languageization for each country with javascript")
[Reasons for writing a development blog](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "Reasons for writing a development blog")