---
title: "使用 React Native 和 Expo 进行移动应用开发"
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

最近我尝试将之前基于 Web 开发的 AI VTuber 项目迁移到移动端应用。起初，我只是轻描淡写地想“把 Web 版本移植到移动端就行了”，但真正进入移动端环境后，发现需要考虑的事情比想象中多得多。特别是考虑到 AI 角色需要进行实时语音交互的特性，Web 端与移动端在延迟（Latency）和后台限制方面的差异，成为了不小的挑战。

在项目启动之初，我首先纠结的是框架的选择。Flutter 是一个非常有吸引力的选项，但由于我已经非常熟悉 React 生态系统，我认为与其花时间学习新的语言 Dart，不如利用现有的技术栈来提高效率。然而，如果直接使用纯 React Native CLI，我担心在配置 Native 模块和环境搭建阶段会感到疲劳。最终我选择了 Expo，我认为这是一个非常明智的决定。Expo 在剥离了纯 React Native 复杂性的同时，还以 SDK 的形式非常简洁地提供了所需的 Native 功能。

在开发过程中，引入 TypeScript 是神来之笔。与 Web 不同，移动应用的页面切换或 Navigation 参数如果出现混乱，一旦发生运行时错误（Runtime Error），调试起来会更加棘手。得益于 TypeScript，我可以严格管理组件之间传递的 props 和状态值，即使应用规模扩大，也能在保持类型安全的情况下进行开发。

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// 使用 TypeScript 可以明确定义 props 的类型。
interface WelcomeProps {
  name: string;
}

const WelcomeMessage = ({ name }: WelcomeProps) => {
  return (
    <View>
      <Text>Hello, {name}!</Text>
    </View>
  );
};

export default WelcomeMessage;
```

Navigation 的实现也给我留下了深刻印象。以前为了配置 React Navigation，我常常要在构建 Stack 结构和处理复杂的配置上耗费大量精力，但自从使用了 Expo Router 之后，感觉就像在用 Next.js 一样。由于它是基于文件系统的路由，只要理清文件夹结构，路径就会自动生成，开发流程可以非常自然地衔接，不会被打断。

```tsx
import { Link } from 'expo-router';
import { View, Text } from 'react-native';

export default function Page() {
  return (
    <View>
      <Text>这是索引页面。</Text>
      <Link href="/details">跳转到详情页</Link>
    </View>
  );
}
```

然而，开发过程并不全是技术上的乐趣。在 AI VTuber 应用的核心部分——实时通信和音频处理方面，我遇到了不少麻烦。在 Web 端运行良好的 WebSocket 连接，在移动端一旦应用转入后台就会断开，或者因为操作系统的电源管理策略导致连接不稳定。音频流处理也是如此。与 Web 端的 `AudioContext` 不同，在移动端环境下，必须管理音频会话（Audio Session），并根据应用处于前台还是后台，精确地控制音频权限和输出。在这个过程中，我既要尽可能利用 Expo SDK 提供的 API，又要不断思考在功能不足时该如何组合 Native 模块。

Expo 最大的优点在于它在 Native 模块和 SDK 之间取得了极佳的平衡。大部分功能都已经内置在经过验证的 Expo SDK 中，无需直接操作 Native 代码就能实现高质量的功能。当然，当某些特定功能缺失时，确实需要手动连接 Native 模块，但得益于 Expo 的生态系统，这种门槛感变得低了很多。

最后，最让我感到惊艳的是构建和部署过程。以前为了构建 iOS 应用，我不得不让 MacBook 全力运转，或者为了配置 Android 构建环境而精疲力竭。但自从使用了 EAS (Expo Application Services) Build 之后，我不再受限于本地计算机的配置，可以在云端进行构建。只需一行命令即可开始构建，完成后便准备好部署。部署流水线竟然可以变得如此简单，实在令人惊讶。

通过这次项目，我深刻体会到工具的选择能多么戏剧性地改变开发体验。React Native 与 Expo 的组合不仅仅是提高了生产力，更提供了一个强大的基础，让开发者能够更专注于业务逻辑和用户体验。如果你正在考虑移动应用开发，Expo 确实是一个很难拒绝的选择。