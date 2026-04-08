---
title: "VRM 与 VTuber 技术栈：在 Web 端实现 3D Avatars"
date: 2026-04-08T14:39:58+09:00
draft: false
tags:
  - VRM
  - VTuber
  - Three.js
  - Babylon.js
  - WebGL
categories:
  - Web
  - 3D
---

# 构建基于 Web 的 VRM Avatar 与 VTuber 技术栈

最近 VTuber 技术非常火热。我不满足于仅仅使用现成的直播软件，而是想尝试仅利用 Web 技术，构建一个能够渲染 Avatar 并结合 AI 进行交互的系统。于是，我开始逐步搭建一套技术栈，旨在 Web 端运行 VRM 模型，并结合 AI 让角色动起来，仿佛拥有生命一般。

首先需要理解的是 VRM 格式。VRM 是由 Pixiv 开发的 3D Avatar 标准格式，我认为这是一个神来之笔。以前使用 3D 模型时，往往会受限于特定的软件，而有了 VRM，便有了可以在 Web 或各种平台上通用的标准。得益于此，我可以自由地将同一个模型应用于 Web Viewer 到桌面端 App 的各种场景。

在 Web 端实现 3D 时，我首先接触到的是 Three.js。作为 Web 3D 的标杆，它的资料非常丰富，生态系统也非常稳固。然而，仅仅加载 VRM 模型是不够的，使用 `@pixiv/three-vrm` 库是必不可少的，只有通过它才能 제대로 处理 VRM 特有的表情控制和 Bone 结构。我按照官方文档推荐的方式，通过在 `GLTFLoader` 中注册 `VRMLoaderPlugin` 来完成模型的加载过程。

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// 注册 VRMLoaderPlugin 以便解析 VRM 数据
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    const vrm = gltf.userData.vrm;
    // 模型加载完成后添加到场景中
    scene.add(vrm.scene);
    console.log('VRM model loaded:', vrm);
  },
  (progress) => console.log('Loading progress:', progress),
  (error) => console.error('An error happened:', error)
);
```

成功用 Three.js 展示模型后，我也想尝试用 Babylon.js 实现 Viewer。由于不同引擎的渲染方式和物理运算处理方式不同，对比过程非常有意思。相比 Three.js，Babylon.js 给人的感觉更接近游戏引擎，在构建复杂场景时优势非常明显。

如果模型只是呆呆地站着，会显得缺乏生动感。因此，我在动画实现上下了不少功夫。我不仅是简单地播放动作，还利用了 VRMA (VRM Animation) 格式。VRMA 是一种专门存储动画数据的格式，其最大的优点是可以将动画与模型文件分离管理。为了让角色能够根据情况自然地切换打招呼、微笑或跳舞等动作，我准备了大约 11 个预设动画进行实现，这一过程也是整个项目中工作量最大的部分。

项目的点睛之笔是结合了 Open-LLM-VTuber。我的目标是超越“仅供观看”的 Avatar，创造一个能与用户对话的“虚拟角色”。通过 LLM (大语言模型) 构建角色的“大脑”，并通过 TTS (Text-to-Speech) 赋予其“声音”。此外，我还将 VRM 的口型 (Lip-sync) 数据进行联动，使 Avatar 的嘴部动作能与 AI 说话的时机实时同步。这种大脑、声音、身体合而为一的体验真的非常令人兴奋。

虽然一切都是用 Web 技术实现的，但在考虑易用性时，我最终得出结论：比起浏览器标签页，独立的程序会更好。因此，我使用 Electron 将其打包成了桌面端 App。这样既保留了原有的 Web 技术栈，又能让用户像使用普通的直播软件一样进行安装和运行。

最后，考虑到很多人在 Live2D 和 VRM 之间犹豫不决，我也做了一些对比。Live2D 的优势在于其独特的 2D 美学感官和精细的表情变化，如果你偏好动画风格，它是最佳选择。而 VRM 作为 3D 模型，具有镜头运动自由、空间感强等压倒性优势。考虑到 Web 环境下的资源优化和扩展性，我感到 VRM 具有更多的优势。

总而言之，这次经历让我确认了仅凭 Web 技术也能构建出足够强大且具有沉浸感的 VTuber 系统。未来，我希望进一步完善这套技术栈，创造出更智能的 Avatar。