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

最近はウェブ技術でデスクトップアプリを作るのが主流なので、私も今回 Electron と Vite、React を組み合わせていくつかプロジェクトを進めてみました。以前は Electron 環境を構築する際、Webpack の設定からプロセスの分離まで気を配るべきことが山ほどありましたが、`electron-vite` を使ってみたら開発環境の構築が驚くほど速くなりました。Vite の強力な HMR (Hot Module Replacement) を Electron でもそのまま享受できるのが、本当に大きなメリットだと感じています。設定に時間を浪費する代わりに、すぐにコード作成に集中できるのが良かったです。

UI は React と TypeScript を使用して実装しましたが、デスクトップアプリ特有の精巧なインターフェースを作るには、型安全性（Type Safety）が非常に重要でした。特にメインプロセスとレンダラープロセスの間でデータをやり取りする際、型が食い違っているとデバッグがかなり厄介になります。デザインには Chakra UI を選択しましたが、これが意外にもデスクトップアプリ開発で役に立ちました。ウィンドウサイズが流動的に変わる環境でもレスポンシブレイアウトを組みやすく、システムテーマに合わせたダークモードへの対応も非常にスムーズに行えました。

今回楽しかった作業の一つは、ブラウザベースの AI コーディング IDE である `bolt.diy` を Electron でラップしてデスクトップアプリ化した経験です。ウェブブラウザのタブの一つとして存在するよりも、独立したアプリとして実行される方が、明らかに「ツール」としての実感が強まります。また別のプロジェクトでは、`Open-LLM-VTuber` をデスクトップアプリとしてビルドしてみました。AI VTuber を画面の隅に表示しながら作業できる環境を作りたかったのですが、Electron を使えばウェブ技術をそのまま使いつつ、デスクトップアプリとしての独立性を確保できるので、非常に満足のいく結果になりました。

Electron アプリを作る上で最も核心となるのは、やはりメインプロセスとレンダラープロセスの構造を理解し、IPC (Inter-Process Communication) をどう活用するかだと思います。メインプロセスはシステムの権限を持ち、レンダラープロセスは私たちが目にする UI を担当します。この両者の通信は、セキュリティのために `preload.js` を経由して行われますが、Electron 公式ドキュメントが推奨している通り `contextBridge` を使うのが一番安全です。

実際にメインプロセスで特定の要求を処理し、レンダラーでその結果を受け取る構造を実装する際、Electron 公式ガイドにあるリファレンスコードを参考に作業しました。

```javascript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
const version = await window.electronAPI.getVersion()
console.log(version)
```

このように `ipcMain.handle` と `ipcRenderer.invoke` を使うことで、非同期的なデータのやり取りが非常に自然に行えました。

プロジェクトを進める中で最も挑戦的だった部分は、19種類以上の多様な LLM プロバイダーをアプリ内で自由に入れ替えられるように実装することでした。ユーザーが OpenAI、Anthropic、Google Gemini など、それぞれ異なる API を選択して使用できるようにする必要があったからです。これを実装する際、プロバイダーごとに API 仕様が異なるため、共通のインターフェースを定義し、それを継承する構造で設計することが鍵となりました。このように抽象化レイヤーを作っておいたおかげで、新しいプロバイダーが追加されても、既存の UI やロジックに手を加えることなく簡単に拡張することができました。

最後に、すべての開発が終わると、Windows、macOS、Linux を網羅するクロスプラットフォームのビルド設定が待っています。`electron-builder` を使用して、各 OS ごとに実行ファイルが正しく生成されるか確認するプロセスはかなり神経を使いましたが、幸い `electron-vite` 環境ではビルドパイプラインが整っていたため、大きな困難なく配布用ファイルを作成できました。OS ごとにメニューバーの位置やウィンドウの制御方法が多少異なりますが、基本的なビルド設定さえしっかり押さえておけば、クロスプラットフォームアプリを作るのは思ったよりもずっとスムーズだと感じました。

結論として、Electron + Vite + React の組み合わせは、生産性、パフォーマンス、そして拡張性のすべてを掴み取れる、非常に魅力的なスタックだと思います。デスクトップアプリ開発を検討しているなら、ぜひこの組み合わせを試してみることをお勧めします。