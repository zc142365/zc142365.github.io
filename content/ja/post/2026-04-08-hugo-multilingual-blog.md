---
title: "Hugoで8言語対応の多言語ブログを構築する"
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

## 概要

グローバルトラフィックの分析結果、多様な国からのユーザー流入が確認されたことに伴い、単一言語ベースのブログを超えた多言語（Multilingual）対応環境の構築が必要となった。本記事では、Static Site Generator (SSG) である Hugo を活用し、韓国語、英語、日本語、中国語、フランス語、スペイン語、ロシア語、アラビア語の計8言語をサポートする多言語ブログを構築した技術的なプロセスを記述する。

## 多言語コンテンツ構造の設計

Hugoにおける多言語の実装方法は、大きく分けて2つの方式がある。一つはファイル名の末尾に言語コード（Language Code）を接尾辞として付ける方式、もう一つは言語ごとにコンテンツディレクトリ（Content Directory）を分離する方式である。コンテンツ量が増加するにつれ、ファイル名ベースの方式は管理の複雑さが指数関数的に上昇するため、本プロジェクトでは `contentDir` を言語ごとに独立して運用する構造を採用した。

具体的な設定は、`hugo.toml` ファイル内の `[languages]` セクションで、各言語ごとの `contentDir` と重み（`weight`）を指定することで行う。

```toml
# hugo.toml 設定例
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

このような設定により、`content/en` や `content/ko` など、言語ごとのディレクトリを物理的に分離することで、特定の言語のコンテンツを修正・管理する際に発生する干渉を最小限に抑え、ディレクトリ構造の明確性を確保した。

## i18nを活用したUIの国際化

コンテンツ本文だけでなく、「Read More」や「Search」といったユーザーインターフェース（User Interface, UI）要素の多言語処理も不可欠である。これらをハードコーディングするとメンテナンス効率が低下するため、Hugoの国際化（Internationalization, i18n）機能を活用した。`i18n` ディレクトリ内に言語ごとの `.toml` ファイルを作成し、UIメッセージを管理する方式である。

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

テンプレートファイル内では、以下のように Hugo 関数を呼び出すことで、現在アクティブな言語に合わせた文字列を動的にレンダリングする。

```html
<!-- templates/partials/read-more.html -->
<!-- 現在の言語設定に従って自動的に翻訳された文字列を出力 -->
<a href="{{ .RelPermalink }}">{{ i18n "read_more" }}</a>

<!-- 出力例 (KO) -->
<a href="/posts/example/">더 읽기</a>

<!-- 出力例 (EN) -->
<a href="/posts/example/">Read More</a>
```

## LLMベースの自動翻訳パイプラインの構築

8言語に及ぶ膨大なコンテンツを手動で翻訳するのは非効率であるため、ローカル環境で動作する大規模言語モデル（Large Language Model, LLM）を活用した自動翻訳パイプラインを構築した。

パイプラインの動作プロセスは以下の通りである。
1. Python スクリプトを通じて既存の Markdown ファイルをロードする。
2. ロードされたテキストをローカル LLM API に送信する。この際、技術ブログの専門用語が歪められないよう、精緻に設計されたプロンプト（Prompt）を併せて送る。
3. 翻訳結果を受信し、指定された言語ごとの `contentDir` 内に新しい Markdown ファイルとして保存する。

このプロセスにより、コンテンツ生成時間を短縮し、プロンプトエンジニアリングを通じて技術用語の一貫性を維持した。

## RTL (Right-to-Left) レイアウトへの対応

アラビア語（ar）などの言語は、文字が右から左へと流れる RTL (Right-to-Left) 方式を使用する。これは単なるテキストの翻訳にとどまらず、ウェブページ全体のレイアウトを反転させる必要があることを意味する。

これを解決するために、HTML の `<html>` タグに現在の言語の方向性を示す `dir` 属性を動的に挿入するロジックを実装した。

```html
<!-- layouts/_default/baseof.html -->
<!DOCTYPE html>
<html lang="{{ .Language.Lang }}" dir="{{ if eq .Language.Lang "ar" }}rtl{{ else }}ltr{{ end }}">
<head>
    ...
</head>
<body>
    ...
</body>
</html>
```

CSSの段階では、`direction: rtl;` 属性を活用してレイアウトの整列および流れを制御することで、アラビア語ユーザーに違和感のないユーザー体験（User Experience, UX）を提供できるよう設計した。

## デプロイおよび外部サービスとの統合

GitHub Pages を通じたデプロイの過程で、言語コード（Language Code）の設定によるパスの問題が発生した。特に中国語（`zh`）設定時、環境によって `zh-cn` などの詳細なコードが要求されるケースがあったため、各デプロイ環境の要件を分析し、言語コードを一致させる作業を行った。言語コードは単なる名称ではなく、システムのパス（Path）を決定する核心的な識別子であることを再確認した。

また、グローバルユーザー間のコミュニケーションのために、GitHub Issue ベースのコメントシステムである `utterances` を導入した。`utterances` は言語ごとのパス（Path）に合わせて独立したコメント欄を生成するため、多言語環境でもユーザーフィードバックを体系的に収集できる。

## まとめ

Hugo の `contentDir` 分離方式、`i18n` 機能、そして RTL 対応によるレイアウト制御を通じて、8言語をサポートする多言語ブログを構築することに成功した。技術的な設定だけでなく、言語ごとの特性を考慮したレイアウトのディテールが、完成度の高い多言語サービスを決定づける核心要素であることを確認した。