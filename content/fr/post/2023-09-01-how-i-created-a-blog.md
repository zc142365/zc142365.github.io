---
title: "Comment j'ai créé un blog"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "Du choix du framework Hexo à la configuration du thème"
---

## Pourquoi ce framework ?

Pour créer un blog rapidement, j'ai cherché un framework qui facilite la création d'un blog statique.

## Frameworks trouvés et sélectionnés

### Type de framework

Jekyll, hugo, hexo

### Framework de votre choix

Il existe de nombreux thèmes et j'ai choisi hexo car il contenait le thème que je souhaitais.

## Processus d'installation de hexo

1. Installer node.js et npm (requis)

* Adresse de téléchargement de l'installateur : <https://nodejs.org/>
* J'ai utilisé la version 18.17.1 de node

2. Installer un autre gestionnaire de paquets (optionnel)  
   J'ai utilisé cmd dans un environnement windows

* Commande entrée

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  Redémarrer le terminal

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. Installation et utilisation de hexo

* Puisque j'ai installé pnpm, je vais expliquer la suite en me basant sur pnpm.
* Adresse d'installation de hexo : <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* Redémarrer le terminal et créer un projet hexo

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* Installer les paquets requis pour le projet hexo avec pnpm depuis le projet

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* Trouver un thème à appliquer à votre projet hexo  
  adresse : <https://hexo.io/themes/index.html>

    
  J'ai choisi vivia parmi plusieurs thèmes.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* Les paramètres du thème doivent être écrits dans le fichier \_config.yml à l'intérieur du projet.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* Le thème vivia nécessite d'autres réglages, il faut donc également remplir le fichier \_config.vivia.yml.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* Après avoir créé la page, déployez le projet hexo.  
  Les commandes hexo sont disponibles sur <https://hexo.io/docs>

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* Après avoir exécuté la commande ci-dessus, le déploiement est terminé sur localhost:4000 et la connexion est possible.  
  Ceci doit impérativement être fait après avoir créé un repository sur github.  
  Si vous avez confirmé que le serveur est bien déployé, configurez le fichier \_config.yml pour déployer sur github.

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* Cette commande est une commande hexo pour le déploiement et doit être effectuée en supposant que vous avez terminé la configuration de \_config.yml et configuré un compte github.

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* Si vous en êtes arrivé là, la distribution a été un succès.

Si vous avez des questions sur cet article, n'hésitez pas à envoyer un e-mail à [zc142365@gmail.com](mailto:zc142365@gmail.com)

## Prochain article prévu

Mon prochain article portera sur la localisation linguistique ou l'ingénierie cloud pour mon blog.


[Languageization for each country with javascript](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "Languageization for each country with javascript")
[Reasons for writing a development blog](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "Reasons for writing a development blog")