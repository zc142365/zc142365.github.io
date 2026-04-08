---
title: "React NativeとExpoによるモバイルアプリ開発"
date: 2026-04-08T14:41:57+09:00
draft: false
tags:
  - ReactNative
  - Expo
  - Mobile
  - TypeScript
  - CrossPlatform
categories:
  - Mobile
---

## 概要

Web環境で実装されたAI VTuberプロジェクトをモバイルアプリケーションへと移行する過程で発生する技術的な差異と、それを解決するためのReact NativeおよびExpoベースの開発戦略について記述する。Web環境とは異なり、モバイル環境にはネットワークレイテンシ（Latency）、バックグラウンド実行の制約（Background Execution Constraints）、そしてOSの電力管理ポリシーによるリソース制限が存在する。本記事では、これらの制約を克服するために選択した技術スタックと実装方法について詳細に扱う。

## 技術スタックの選定とアーキテクチャ

モバイルアプリケーション開発のためのフレームワークとして、React NativeとExpoの組み合わせを選定した。Flutterのような代替案も存在するが、既存のReactエコシステムにおける習熟度を活用し、開発効率を最大化する方向で決定した。

純粋なReact Native CLI（Command Line Interface）ではなくExpoを採用した理由は、ネイティブモジュール（Native Module）設定の複雑さを最小限に抑えるためである。Expoは多様なネイティブ機能をSDK（Software Development Kit）形式で提供しており、開発者が直接Java/KotlinやObjective-C/Swiftのコードを書かなくても、高水準なAPIを利用できる環境を構築できる。

また、アプリケーションの規模拡大に伴うランタイムエラー（Runtime Error）を防ぐためにTypeScriptを導入した。モバイルアプリは画面遷移やナビゲーションパラメータ（Navigation Parameter）の受け渡し過程で、データ型の不一致によるクラッシュ（Crash）が発生しやすいため、厳格な型定義による安定性の確保が不可欠である。

## コア実装：型の安全性とルーティング

### 1. TypeScriptを用いたコンポーネントインターフェースの定義
コンポーネント間でのデータ受け渡し時に発生しうるエラーを防ぐため、Interfaceを活用してPropsの型を明示的に定義する。

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// コンポーネントに渡されるPropsの型を厳格に定義
interface WelcomeProps {
  name: string;
  age?: number; // オプショナルプロパティ（Optional Property）
}

const WelcomeMessage = ({ name, age }: WelcomeProps) => {
  return (
    <View style={{ padding: 20 }}>
      <Text>User Name: {name}</Text>
      {age && <Text>User Age: {age}</Text>}
    </View>
  );
};

/**
 * Input Example:
 * <WelcomeMessage name="Alice" age={25} /> -> 正常に動作
 * <WelcomeMessage name={123} /> -> コンパイル段階で型エラーが発生
 */
export default WelcomeMessage;
```

### 2. Expo Routerによるファイルシステムベースのルーティング
従来のReact Navigationの設定方式から脱却し、Next.jsに似たファイルシステムベースのルーティング（File-based Routing）をサポートするExpo Routerを適用した。これはディレクトリ構造がそのままアプリのパス（Route）となる方式であり、パス管理の直感性を高める。

```tsx
import { Link } from 'expo-router';
import { View, Text, StyleSheet } from 'react-native';

export default function IndexPage() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>メインページ</Text>
      {/* ファイルパスに基づいた宣言的ナビゲーションの実装 */}
      <Link href="/details" style={styles.link}>
        詳細ページへ移動
      </Link>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 20, fontWeight: 'bold' },
  link: { marginTop: 10, color: 'blue' },
});

/**
 * Output:
 * ユーザーがリンクをクリックすると、app/details.tsxパスのコンポーネントへ即座に切り替わる
 */
```

## 技術的課題：リアルタイム通信とオーディオ処理

AI VTuberサービスの核となる機能であるリアルタイム音声通信の実装過程において、モバイル環境特有の技術的な難題が発生した。

### 1. WebSocket接続の維持とバックグラウンドの制約
Webブラウザとは異なり、モバイルOSはバッテリー効率のために、アプリがバックグラウンドに移行するとネットワーク接続を強制的に制限したり、プロセスを一時停止したりする。これにより、WebSocket接続が予期せず切断される現象が発生した。これを解決するために、アプリの状態（Foreground/Background）をモニタリングし、接続が切れた際の再接続ロジック（Reconnection Logic）とバックグラウンドタスク（Background Task）の設定を最適化した。

### 2. オーディオセッション（Audio Session）管理
Webの`AudioContext` APIは、モバイル環境のオーディオポリシーと差異がある。モバイルでは、アプリがフォアグラウンド状態の時のみオーディオ出力を許可したり、電話の着信などのシステムイベント発生時にオーディオセッションを制御したりする必要がある。Expo SDKが提供するオーディオ管理APIを活用し、アプリの状態に応じたオーディオ権限（Permission）の取得および出力モード（Playback Mode）を精密に制御した。

## ビルドおよびデプロイプロセス：EAS (Expo Application Services)

アプリケーションのビルドおよびデプロイの効率を高めるために、EAS（Expo Application Services）を導入した。従来のローカルビルド方式は、高スペックなハードウェアリソースを消費し、AndroidおよびiOSそれぞれのビルド環境を構築するのに多くの時間がかかるという欠点があった。

EAS Buildはクラウドベースのビルドインフラを提供し、以下のようなメリットをもたらす。
- **リソースの独立性**: ローカルコンピュータのスペックに関わらず、クラウドサーバー上でビルドを実行
- **環境の一貫性**: 同一のクラウド環境でビルドが進められるため、「自分の環境では動くがサーバーでは動かない」といった環境問題を防止
- **デプロイの自動化**: ビルド完了からストアへのデプロイまでをつなぐパイプラインの構築が容易

```bash
# EASを利用したクラウドビルドコマンドの例
# iOSシミュレーター用のビルド実行
eas build --profile development --platform ios

# Android App Bundle (AAB) の生成およびデプロイ準備
eas build --profile production --platform android
```

## まとめ

React NativeとExpoの組み合わせは、モバイルアプリケーション開発時に発生する環境的な制約や複雑さを効果的に抽象化してくれる。TypeScriptによる型の安全性確保、Expo Routerを利用した効率的なナビゲーション管理、そしてEASによるクラウドビルド体系は、開発者がビジネスロジックとユーザー体験（UX）の高度化に集中できる環境を提供する。特にリアルタイム通信のようなネイティブレベルの制御が必要な機能の実装において、Expo SDKの活用能力は開発生産性を決定づける鍵となる。