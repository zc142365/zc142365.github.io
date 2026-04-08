---
title: "Electronでクロスプラットフォーム・デスクトップアプリを作る"
date: 2026-04-08T14:40:36+09:00
draft: false
tags:
  - Electron
  - TypeScript
  - React
  - Desktop
  - Vite
categories:
  - Desktop
---

## 概要

Web技術を活用したデスクトップアプリケーション（Desktop Application）開発が一般的になるにつれ、Electron、Vite、React、TypeScriptを組み合わせた開発スタックの効率性が注目されています。かつてElectron環境を構築する際は、Webpackの設定やプロセスの分離プロセスに伴う複雑さが開発生産性を低下させる要因となっていました。しかし、`electron-vite`を導入することで、ViteのHMR（Hot Module Replacement）機能をElectron環境でも同様に活用できるようになり、開発環境の構築時間を短縮し、コード作成に集中できる構造を確保できるようになりました。

## アーキテクチャおよび開発環境

Electronはマルチプロセス・アーキテクチャ（Multi-process Architecture）に基づいて動作します。システムの権限を制御しOSレベルのAPIにアクセスするメインプロセス（Main Process）と、ユーザーインターフェース（UI）をレンダリングするレンダラープロセス（Renderer Process）に明確に区分されます。

本プロジェクトでは、以下の技術スタックを使用してアーキテクチャを構成しました。

* **Frontend Framework**: React
* **Language**: TypeScript（型安全性の確保によるプロセス間のデータ整合性の維持）
* **Build Tool**: `electron-vite`（Viteベースの高速なビルドおよびHMRをサポート）
* **UI Library**: Chakra UI（レスポンシブレイアウトおよびシステムテーマに基づいたダークモード（Dark Mode）への対応）

特にデスクトップアプリ特有の精巧なインターフェースを実装するために、TypeScriptの厳格な型チェックを適用しました。これは、メインプロセスとレンダラープロセスの間でデータをやり取りする際に発生しうる型の不一致問題を事前に防ぎ、デバッグコストを削減する上で核心的な役割を果たします。

## コア実装：プロセス間通信（IPC）

Electronアプリのセキュリティとパフォーマンスを維持するためには、メインプロセスとレンダラープロセスの間の通信を安全に設計する必要があります。セキュリティのために、レンダラープロセスに直接的なNode.js APIを露出させず、`preload.js`スクリプトと`contextBridge`を使用することが推奨されます。

`ipcMain.handle`と`ipcRenderer.invoke`を利用した非同期通信の実装方法は以下の通りです。

```typescript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

/**
 * レンダラープロセスのリクエストを受信し、Electronのバージョンを返すハンドラーを登録します。
 */
ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

/**
 * contextBridgeを使用して、レンダラープロセスのwindowオブジェクトに
 * 安全に隔離されたAPIを露出させます。
 */
contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
/**
 * 露出されたAPIを呼び出し、非同期的にデータを受信します。
 */
const fetchVersion = async () => {
  try {
    const version = await window.electronAPI.getVersion()
    console.log(`Electron Version: ${version}`) 
    // Expected Output: "Electron Version: 25.0.0" (バージョンにより異なる)
  } catch (error) {
    console.error('Failed to fetch version:', error)
  }
}

fetchVersion()
```

このような構造により、メインプロセスのシステム権限をレンダラープロセスに直接露出させることなく、非同期（Asynchronous）に安全なデータ交換が可能になります。

## 拡張性の設計：マルチLLMプロバイダーの統合

`bolt.diy`や`Open-LLM-VTuber`のようなAIベースのアプリケーションを開発する場合、多様なLLM（Large Language Model）プロバイダーをサポートする設計が求められます。OpenAI、Anthropic、Google Geminiなど、19種類以上の異なるプロバイダーを受け入れるために、インターフェース（Interface）ベースの抽象化レイヤーを設計しました。

各プロバイダーは異なるAPI仕様（Specification）を持っていますが、共通のインターフェースを継承して実装することで、以下のような利点を得られます。

1. **結合度の低下（Loose Coupling）**: UIロジックと個別のAPI呼び出しロジックを分離し、メンテナンス性を高めます。
2. **拡張性（Scalability）**: 新しいプロバイダーが追加されても、既存のビジネスロジックやUIコンポーネントを修正することなく、インターフェースの実装体を追加するだけで済みます。
3. **一貫性（Consistency）**: すべてのプロバイダーが同一のメソッドシグネチャを持つため、呼び出し側での予測可能性が高まります。

## ビルドおよびデプロイ

アプリケーションの開発完了後は、Windows、macOS、Linuxをサポートするクロスプラットフォーム（Cross-platform）ビルドプロセスが実行されます。`electron-builder`を活用して各OSごとの実行ファイル（Executable）を生成し、`electron-vite`の整理されたビルドパイプラインを通じてデプロイ用のパッケージングプロセスを自動化しました。

OSごとに異なるメニューバー（Menu Bar）構成、ウィンドウ制御方式（Window Control）、システムトレイ（System Tray）の動作などを考慮した設定の最適化が必要であり、これにより各プラットフォームに最適化されたユーザー体験を提供できます。

## まとめ

Electron、Vite、React、TypeScriptの組み合わせは、デスクトップアプリケーション開発において高い生産性とパフォーマンス、そして優れた拡張性を提供します。特に`electron-vite`による開発環境の最適化とインターフェースベースの設計は、複雑な機能を持つクロスプラットフォームアプリを構築する上での核心的な要素となります。