---
title: "VRM and VTuber Tech Stack: Implementing 3D Avatars on the Web"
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

## Overview

Recently, VTuber technology has expanded beyond simple broadcasting software to include interactive systems that combine web-based real-time rendering with Artificial Intelligence (AI). This post analyzes the tech stack used to implement 3D avatars in a web browser environment based on the VRM format and build intelligent virtual characters by integrating Large Language Models (LLM) and Text-to-Speech (TTS) technologies.

## Understanding the VRM Standard Format

The core of 3D avatar implementation lies in the utilization of the VRM (Virtual Reality Model) format. VRM is a 3D avatar standard format established by Pixiv, providing interoperability that is not dependent on specific software. It solves the problem of 3D model data being fragmented across different platforms and supports consistent use of the same model data across various environments, such as web viewers, desktop applications, and metaverse platforms.

## Web-Based 3D Rendering Architecture

### Three.js and @pixiv/three-vrm
To implement 3D graphics in a web environment, we use the WebGL (Web Graphics Library) based Three.js library. However, a standard GLTF (GL Transmission Format) loader alone makes it difficult to control the specialized data structures of VRM models. To control the VRM model's Bone structure, access Expression data, and perform Mesh deformation, the `@pixiv/three-vrm` library is essential.

When loading a model, you must configure a parser capable of interpreting VRM data by registering the `VRMLoaderPlugin` with the `GLTFLoader`.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// Register VRMLoaderPlugin to define the VRM data interpretation process
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    // Access the loaded VRM object via gltf.userData
    const vrm = gltf.userData.vrm;
    
    // Add the model to the scene
    scene.add(vrm.scene);
    
    /**
     * I/O Example
     * Input: 'path/to/model.vrm' (VRM file path)
     * Output: vrm object (Object capable of controlling Expression, Bone, and BlendShape)
     */
    console.log('VRM model loaded:', vrm);
  },
  (progress) => {
    console.log(`Loading progress: ${progress.loaded / progress.total * 100}%`);
  },
  (error) => {
    console.error('An error occurred during loading:', error);
  }
);
```

### Engine Comparison using Babylon.js
In addition to Three.js, implementation is possible using Babylon.js. Compared to Three.js, Babylon.js has a stronger Game Engine character and provides features optimized for Physics Engines and complex scene composition. You should choose an engine that fits your project's requirements, considering the differences in each engine's rendering pipeline and resource management methods.

## Implementing Animation and Interaction

### Animation Management with VRMA
For character movement implementation, we apply the VRMA (VRM Animation) format. VRMA is a standard that stores animation data separately from the model file, providing the flexibility to swap animation data without changing the model. In this system, we built 11 types of preset animations, such as bowing, laughing, and dancing, to implement natural motion transitions according to the situation.

### AI Integration: Open-LLM-VTuber Architecture
To implement intelligent characters that go beyond simple rendering, we combine the following tech stack:

1.  **Brain:** Interprets user questions through an LLM (Large Language Model) and generates responses that fit the character's persona.
2.  **Voice:** Converts the generated text into audio data via a TTS (Text-to-Speech) engine.
3.  **Body:** Synchronizes the TTS audio output data with the VRM lip-sync data in real-time, ensuring the avatar's mouth movements change in time with the voice output.

## Deployment and Optimization

Although it is a web-based system, we use Electron to package it as a desktop application for user convenience and an independent execution environment. This allows us to overcome browser limitations and provide a User Experience (UX) similar to standard broadcasting software.

### Tech Comparison: Live2D vs VRM
| Comparison Item | Live2D | VRM (3D) |
| :--- | :--- | :--- |
| **Dimension** | 2D (Emphasizes planar aesthetics) | 3D (Emphasizes sense of space) |
| **Camera Work** | Limited (No Z-axis movement) | Free (Multi-angle rendering possible) |
| **Scalability** | Requires sophisticated 2D drawing | Easy to reuse 3D assets and apply physics |
| **Web Optimization** | Advantageous for lightweight resources | Requires high-performance WebGL rendering |

## Conclusion

By combining a web tech stack (Three.js, VRM, LLM, Electron), it is possible to build a virtual character system with high immersion even in a browser environment. The VRM format increases development efficiency through the standardization of 3D models, and its combination with AI technology evolves the avatar from a simple visual object into an active agent of interaction.