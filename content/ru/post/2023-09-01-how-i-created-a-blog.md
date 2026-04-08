---
title: "Как я создал блог"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "От выбора Hexo framework до настройки темы"
---

## Почему именно этот framework?

Чтобы быстро создать блог, я искал framework, который позволил бы легко развернуть статический блог.

## Поиск и выбор framework

### Типы framework

Jekyll, hugo, hexo

### Выбранный framework

Существует множество тем, и я выбрал hexo, так как в нем была именно та тема, которую я хотел.

## Процесс установки hexo

1. Установите node.js и npm (обязательно)

* Адрес для скачивания инсталлятора: <https://nodejs.org/>
* Я использовал версию node 18.17.1

2. Установите другой менеджер пакетов (опционально)  
   Я использовал cmd в среде Windows

* Введите команду

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  Перезапустите терминал

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. Установка и использование hexo

* Поскольку я установил pnpm, я буду проводить объяснение на его основе.
* Адрес документации hexo: <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* Перезапустите терминал и создайте проект hexo

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* Установите необходимые пакеты для проекта hexo с помощью pnpm внутри проекта

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* Найдите тему для вашего проекта hexo  
  Адрес: <https://hexo.io/themes/index.html>

    
  Среди множества тем я выбрал vivia.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* Настройки темы необходимо прописать в \_config.yml внутри проекта.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* Тема vivia требует дополнительных настроек, поэтому также необходимо заполнить \_config.vivia.yml.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* После создания страницы разверните проект hexo.  
  Список команд hexo можно найти на <https://hexo.io/docs>

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* После ввода вышеуказанных команд развертывание будет доступно по адресу localhost:4000, и соединение будет установлено.  
  Все вышеперечисленное должно выполняться после создания репозитория на github.  
  Если вы убедились, что сервер развернут правильно, настройте \_config.yml для деплоя на github.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* Эта команда является командой hexo для деплоя, и ее следует выполнять при условии, что вы завершили настройку \_config.yml и создали аккаунт github.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* Если вы дошли до этого этапа, дистрибуция прошла успешно.

Если у вас возникли вопросы по этой статье, пожалуйста, напишите на [zc142365@gmail.com](mailto:zc142365@gmail.com)

## Планы на следующий пост

Моя следующая статья будет посвящена локализации языков или cloud engineering для моего блога.


[Локализация для каждой страны с помощью javascript](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "Languageization for each country with javascript")
[Причины ведения блога разработчика](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "Reasons for writing a development blog")