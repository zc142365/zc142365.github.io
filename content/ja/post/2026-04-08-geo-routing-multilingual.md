---
title: "GitHub Pagesでブラウザ言語に基づいた自動ルーティングを実装する"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - JavaScript
  - i18n
  - GitHub Pages
  - Geo-routing
  - Hugo
categories:
  - Web
---

## 概要

多言語サイト（Multilingual Site）の運用において、ユーザーエクスペリエンス（User Experience, UX）を最適化するためには、アクセス者の言語設定に合わせたパスへ自動的にリダイレクト（Redirection）する機能が不可欠です。本記事では、サーバー側のロジックを変更できないGitHub Pagesのような静的ホスティング（Static Hosting）環境において、JavaScriptとブラウザAPIを活用し、クライアントサイド（Client-side）ベースの自動ルーティングを実装する技術的な手法について解説します。

## 静的ホスティング環境の制約事項

一般的なWebサーバー環境（Nginx、Node.jsなど）では、HTTPリクエストヘッダー（Request Header）の`Accept-Language`の値を分析し、サーバー側で即座にリダイレクトを実行できます。しかし、GitHub Pagesは静的サイト生成（Static Site Generation, SSG）方式を採用しているホスティングサービスであり、サーバー側の動作を制御できる環境ではありません。

そのため、サーバーサイドのリダイレクトの代わりに、ブラウザにロードされたスクリプトがクライアント環境を検知してパスを変更する、クライアントサイドルーティング方式を採用する必要があります。

## コアとなる実装メカニズム

自動ルーティングの実装時に発生しうる無限リダイレクト（Infinite Redirection）や、ユーザーの意図を無視してしまう問題を解決するために、以下の3つの戦略を用います。

### 1. ブラウザ言語の検知
`navigator.language` APIを使用して、ユーザーのブラウザ設定言語を識別します。この値はISO 639-1標準の言語コードを含んでいるため、これをパースしてサポート可能な言語リストと照合します。

### 2. セッション状態の管理
ユーザーが手動で言語を変更した際に、再び自動リダイレクトが発生する現象を防ぐために`sessionStorage`を活用します。リダイレクトが正常に実行されると、セッションストレージに特定のフラグを記録し、そのセッションが維持されている間はスクリプトが再実行されないように制御します。

### 3. 実行範囲の最適化
すべてのページでスクリプトが実行されると不要な演算が発生するため、Hugoテンプレートエンジンの`.IsHome`変数を使用し、ルートパス（`/`）へのアクセス時のみスクリプトが動作するように制限します。

## 詳細な実装

サポートする言語リストは、`ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar`の計8個です。以下はこれを実装したJavaScriptコードです。

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. セッションストレージ内のリダイレクト実行有無を確認
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. サポート可能な言語コードリスト (ISO 639-1ベース)
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. navigator.languageを通じたブラウザ言語情報の抽出
    // 例: 'ko-KR' または 'en-US' -> 'ko' または 'en' を抽出
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0];

    // 4. サポート言語の含有検証およびリダイレクトの実行
    if (supportedLanguages.includes(shortLang)) {
      // 当該言語のパスへ移動 (例: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. 現在のセッション中のリダイレクト再実行防止のためのフラグ保存
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

**入出力例 (I/O Example):**

| 区分 | データ値 | 備考 |
| :--- | :--- | :--- |
| **Input (navigator.language)** | `"ja-JP"` | ブラウザ設定言語 |
| **Input (sessionStorage)** | `null` | リダイレクト履歴なし |
| **Action** | `window.location.pathname = '/ja/'` | パス変更の実行 |
| **Output (sessionStorage)** | `"languageRedirected": "true"` | 状態の記録完了 |

## パフォーマンスおよび考慮事項

### パフォーマンス面
該当スクリプトはルートページでのみ単発的に実行されるため、ページロードパフォーマンス（Page Load Performance）への影響は軽微です。特にHugoの条件付きテンプレートを使用することで、不要なDOM（Document Object Model）要素の生成を防いでいます。

### UX面
自動リダイレクトはユーザーの利便性を高めるための補助手段です。VPNの使用や、ブラウザの設定と実際の好みの言語が一致しない場合を考慮し、サイト内のヘッダー（Header）またはサイドバー（Sidebar）に明示的な言語選択メニュー（Language Switcher）を必ず配置する必要があります。自動リダイレクトがユーザーの選択権を侵害しないように設計することが重要です。