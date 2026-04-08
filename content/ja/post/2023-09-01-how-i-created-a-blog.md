---
title: "ブログの作り方"
date: 2023-09-01T00:00:00+09:00
draft: false
tags: ["blog", "hexo", "framework"]
categories: ["Blog"]
summary: "Hexoフレームワークの選択からテーマ設定まで"
---

## なぜフレームワークを使うのか？

素早くブログを作成するために、静的サイトを簡単に構築できるフレームワークを探しました。

## フレームワークの選定

### フレームワークの種類

Jekyll, hugo, hexo

### 選んだフレームワーク

多くのテーマが存在しており、その中から自分が求めていたテーマが含まれていたため、hexoを選択しました。

## hexoのインストールプロセス

1. node.js と npm のインストール (必須)

* インストーラーのダウンロード先 : <https://nodejs.org/>
* 私は node 18.17.1 バージョンを使用しました

2. 他のパッケージマネージャーのインストール (任意)  
   Windows環境のcmdを使用しました

* コマンドを入力

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` npm install -g pnpm ``` |

  ターミナルを再起動

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm setup ``` |

3. hexoのインストールと使用

* pnpmをインストールしたため、pnpmベースで説明します。
* hexoの公式ドキュメント : <https://hexo.io/docs/index.html>

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` pnpm install -g hexo-cli ``` |
* ターミナルを再起動し、hexoプロジェクトを作成

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo init blog ``` |
* プロジェクト内でpnpmを使用して、hexoプロジェクトに必要なパッケージをインストール

  |  |  |
  | --- | --- |
  | ``` 1 2 ``` | ``` cd blog pnpm install ``` |
* hexoプロジェクトに適用するテーマを探す  
  アドレス : <https://hexo.io/themes/index.html>

    
  いくつかのテーマの中から、viviaを選びました。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` git clone https://github.com/saicaca/hexo-theme-vivia themes/vivia cd themes pnpm install cd ../ ``` |
* テーマの設定は、プロジェクト内の \_config.yml に記述する必要があります。

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` theme: vivia ``` |
* viviaテーマには他の設定も必要なため、\_config.vivia.yml も記述しなければなりません。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 ``` | ``` # Header menu: Home: / Archives: /archives About: /about rss: /atom.xml  home: style: default           # default, detail  favicon:                   # Path to the custom favicon (e.g. "/favicon.png" if your favicon file is located at /source/favicon.png)  # Banner banner: enable: false            # Display banner url: /assets/banner.png position: center         # Specifies the alignment of the image, see the "object-position" property in CSS onAllPages: true         # Display banner on all pages  # Appearence hue: 270                   # The hue of the theme color (e.g. red: 0, orange: 60, blue: 260, purple: 300, pink: 345)  # Sidebar sidebar: widgets:                 # Plugins to be enabled (profile, category, tag, archive, recent_posts)     normal:                # Scroll along with the page     - profile     sticky:                # Stick to the top of the page     - category     - tag     - archive     - recent_posts  # Widget behavior archive_type: 'monthly' recent_posts_limits: 5  # Personal info avatar:  author: Your Name subtitle: This is the subtitle links: - name: Twitter     icon: fa-brands fa-twitter      # Find icon codes at https://fontawesome.com/search     url: https://twitter.com - name: Steam     icon: fa-brands fa-steam     url: https://store.steampowered.com - name: GitHub     icon: fa-brands fa-github     url: https://github.com  comment: valine:     enable: false     appId:      appKey:      placeholder: Just go go     pageSize: 10     highlight: true     serverURLs:      # Other supported parameters can be added here if needed     # Visit https://valine.js.org/configuration.html for more details   #Analytics gauges_analytics: false google_analytics: false #UA-xxxxxx baidu_analytics: false # ddxxxxxxxxxxxxxxxxx In the https://hm.baidu.com/hm.js? Afterwards  #Copyright copyright: #<a target="_blank" rel="noopener" href="http://creativecommons.org/licenses/by-nc-sa/4.0/" style="margin-inline:5px" title="本站采用知识共享署名-非商业性使用-相同方式共享4.0国际许可协议进行许可"><img src="https://img.shields.io/badge/Copyright-BY--NC--SA%204.0-d42328?style=flat&amp;logo=Claris"></a> ``` |
* ページを作成した後、hexoプロジェクトをデプロイします。  
  hexoのコマンドについては <https://hexo.io/docs> を参照してください。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 ``` | ``` hexo new page about hexo clean hexo gen hexo server ``` |
* 上記のコマンドを実行した後、localhost:4000 でデプロイが完了し、接続が可能になります。  
  これを行う前に、必ずGitHub上でリポジトリを作成しておく必要があります。  
  サーバーが正常にデプロイされていることを確認したら、\_config.yml を設定してGitHubへデプロイできるようにします。

  |  |  |
  | --- | --- |
  | ``` 1 2 3 4 5 6 ``` | ``` url: https://Myname.github.io  deploy:     type: 'git'     repo: https://github.com/Myname/myname.github.io     branch: main ``` |
* このコマンドはデプロイ用のhexoコマンドであり、\_config.yml の設定とGitHubアカウントの設定が完了していることを前提としています。

  |  |  |
  | --- | --- |
  | ``` 1 ``` | ``` hexo deploy ``` |
* ここまで到達していれば、配信は成功しているはずです。

この記事について不明な点があれば、[zc142365@gmail.com](mailto:zc142365@gmail.com) までメールでお問い合わせください。

## 次回の予定

次回の記事は、ブログの言語ローカライズ、またはクラウドエンジニアリングについて書く予定です。


[JavaScriptによる各国のローカライズ](/2023/09/20/Languageization%20for%20each%20country%20with%20javascript/ "JavaScriptによる各国のローカライズ")
[開発ブログを書く理由](/2023/08/31/Reasons%20for%20writing%20a%20development%20blog/ "開発ブログを書く理由")