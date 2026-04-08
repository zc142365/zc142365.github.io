---
title: "Cómo creé un blog"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "Desde la elección del framework Hexo hasta la configuración del tema"
---

## ¿Por qué el framework?

Para crear un blog rápidamente, busqué un framework que facilitara la creación de un blog estático.

## Frameworks encontrados y seleccionados

### Tipo de framework

Jekyll, hugo, hexo

### Framework de tu elección

Hay muchos temas y elegí hexo porque contenía el tema que yo quería.

## Proceso de instalación de hexo

1. Instalar node.js y npm (requerido)

* Dirección de descarga del instalador: <https://nodejs.org/>
* Utilicé la versión de node 18.17.1

2. Instalar otro gestor de paquetes (opcional)  
   Utilicé cmd en un entorno Windows

* Comando ingresado

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  Reiniciar la terminal

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. Instalación y uso de hexo

* Dado que instalé pnpm, explicaré basándome en pnpm.
* Dirección de instalación de hexo: <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* Reiniciar la terminal y crear el proyecto hexo

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* Instalar los paquetes requeridos para el proyecto hexo con pnpm desde el proyecto

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* Buscar un tema para aplicar a tu proyecto hexo  
  Dirección: <https://hexo.io/themes/index.html>

    
  Elegí vivia entre varios temas.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* La configuración del tema debe escribirse en \_config.yml dentro del proyecto.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* El tema vivia requiere otras configuraciones, por lo que también se debe escribir \_config.vivia.yml.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* Después de crear la página, despliega el proyecto hexo.  
  Y los comandos de hexo se pueden encontrar en <https://hexo.io/docs>

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* Tras ejecutar el comando anterior, el despliegue se completa en localhost:4000 y la conexión es posible.  
  Lo anterior debe hacerse después de crear un repositorio en github.  
  Si has confirmado que el servidor se ha desplegado correctamente, configúralo en \_config.yml para desplegar en github.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* Este comando es un comando de hexo para el despliegue y debe realizarse asumiendo que has completado la configuración de \_config.yml y has configurado una cuenta de github.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* Si has llegado hasta aquí, la distribución habrá sido exitosa.

Si hay algo que no entiendas de este artículo, por favor envía un correo electrónico a [zc142365@gmail.com](mailto:zc142365@gmail.com)

## Próximo post planeado

Mi próximo artículo será sobre localización de idiomas o ingeniería de la nube para mi blog.


[Languageization for each country with javascript](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "Languageization for each country with javascript")
[Reasons for writing a development blog](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "Reasons for writing a development blog")