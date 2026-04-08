---
title: "GitHub Issuesベースのブログコメントシステム「utterances」導入記"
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

## 概要

静的サイトジェネレーター (Static Site Generator, SSG) を活用したブログ運営において、読者とのインタラクションのためのコメントシステム (Comment System) の導入は重要な課題です。データベース (Database) を直接構築したり外部サービスを連携させたりする場合、サイトのパフォーマンス (Performance) 低下を最小限に抑えつつ、効率的なデータ管理が可能なソリューションを選択する必要があります。

本記事では、GitHub Issuesをデータストレージとして活用するオープンソースのコメントシステムである **utterances** のアーキテクチャ、導入方法、および主要な設定オプションについて記述します。

## コメントシステムの選定背景および比較

既存の商用コメントサービスとオープンソースの代替案を比較分析した結果、以下の技術的な判断基準に基づき utterances を選定しました。

1.  **Disqus**: 最も認知度が高いものの、広告 (Advertisement) の表示や重いスクリプトの読み込みにより、初期ロード時間 (Initial Load Time) に影響を与える可能性があります。
2.  **giscus**: GitHub Discussions APIを活用して動作し、utterancesよりも拡張性が高いですが、設定プロセスが比較的複雑になる場合があります。
3.  **utterances**: GitHub Issuesをベースに動作し、別途サーバーインフラを用意することなくGitHubのインフラをそのまま活用します。これはSSGの核心的な価値である「軽量化 (Lightweight)」を維持する上で最適な選択です。

| 比較項目 | Disqus | giscus | utterances |
| :--- | :--- | :--- | :--- |
| **データストレージ** | 自社データベース | GitHub Discussions | GitHub Issues |
| **広告の有無** | あり (無料版基準) | なし | なし |
| **リソース占有率** | 高い | 中 | 低い |
| **認証方式** | 自社アカウント/ソーシャルログイン | GitHubログイン | GitHubログイン |

## アーキテクチャおよび動作原理

utterancesは、GitHubのREST APIを活用して動作するクライアントサイドスクリプト方式です。

1.  **データの保存**: ユーザーが作成したコメントは、指定されたGitHub RepositoryのIssueとして生成・保存されます。
2.  **識別メカニズム**: 各ポストのURLパス (Pathname) に基づいて、固有のIssueを識別します。これにより、ポストごとに独立したコメントスペースが生成されます。
3.  **認証プロセス**: ユーザーはGitHubアカウントを通じてOAuth認証を行った後、コメントを投稿します。これは開発者中心のブログ環境において、別途の会員登録手続きを省略できるというメリットを提供します。

## 核心的な実装および設定方法

### 1. GitHub Appのインストールおよび権限設定
まず、GitHub Appをインストールして、該当するリポジトリへのアクセス権限 (Access Permission) を付与する必要があります。この際、`Issues`に対する読み取りおよび書き込み権限が必ず含まれていなければなりません。

### 2. クライアントスクリプトの挿入
Hugoテーマのレイアウトファイル (例: `layouts/_default/single.html`) 内の、コメントを表示したい位置に以下のスクリプトを挿入します。

```html
<!-- utterances コメントシステム スクリプト設定 -->
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"       <!-- GitHubユーザー名/リポジトリ名 -->
        issue-term="pathname"           <!-- Issue識別基準 (URLパスを使用) -->
        redirect-to="https://username.github.io" <!-- リダイレクト先URL -->
        theme="auto"                    <!-- テーマ設定 (auto: システム設定と連動) -->
        mappings="pathname"             <!-- マッピング方式 -->
        action="allow-anonymous"        <!-- 匿名投稿の許可 -->
        reactions-enabled="true"        <!-- 絵文字リアクションの有効化 -->
        emit-metadata="false"           <!-- メタデータの送信 -->
        input-position="bottom">        <!-- 入力欄の位置 (top/bottom) -->
</script>
```

### 主要パラメータの詳細説明

* **`issue-term` & `mappings`**: `pathname` に設定した場合、現在のページのURLパスに基づいてIssueをマッチングします。これにより、多言語ブログ (Multilingual Blog) 環境でも言語ごとのパスが異なるため、コメントデータが混同されることなく分離される効果があります。
* **`theme`**: `auto` オプションを使用すると、ブラウザの `prefers-color-scheme` メディアクエリを検知して、ダークモード (Dark Mode) とライトモード (Light Mode) を自動的に切り替えます。
* **`repo`**: コメントが保存される対象のリポジトリを指定します。

## パフォーマンスおよび結果

設定完了後、ビルド (Build) およびデプロイ (Deployment) を行った結果、以下の技術的な利点が確認されました。

1.  **リソースの最適化**: 外部ライブラリの読み込みによるパフォーマンス低下は軽微であり、Lighthouseのパフォーマンス指標において良好な結果を維持しています。
2.  **データの整合性**: URLベースのマッピング方式により、ポスト間でのコメントデータの干渉が発生しないことを確認しました。
3.  **ユーザーエクスペリエンス (UX)**: GitHubアカウントを保有している開発者ユーザーに対し、別途の認証手続きなしで即座にフィードバック (Feedback) が可能な環境を提供できます。

## まとめ

GitHub Issuesベースの utterances は、静的サイトの軽量性を維持しながら、強力なコメント機能を実装できる最適なソリューションです。特に、別途のデータベース管理コストが発生せず、GitHubのエコシステム内で全てのデータが管理されるという点で、運用効率が非常に高いです。Hugoを含むSSGベースのブログ運営者にとって、安定した軽量なインタラクションツールとして推奨されます。