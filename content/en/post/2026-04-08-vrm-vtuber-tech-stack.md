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

# Building a Web-Based VRM Avatar and VTuber Tech Stack

VTuber technology is incredibly hot right now. Beyond just using broadcasting software, I felt a desire to build a system from scratch—one that renders avatars using only web technologies and interacts with AI. So, I began building a tech stack to run VRM models on the web and combine them with AI to make them move like living characters.

The first thing I had to understand was the VRM format. VRM is a 3D avatar standard format created by Pixiv, and I believe it was a stroke of genius. In the past, using 3D models often meant being dependent on specific software, but thanks to VRM, a common standard emerged that can be used across the web and various platforms. This allowed me to freely use a single model for everything from web viewers to desktop apps.

When implementing 3D on the web, the first tool I reached for was Three.js. It is the gold standard for web 3D, offering abundant resources and a robust library ecosystem. However, simply loading a VRM model wasn't enough. The `@pixiv/three-vrm` library was essential; you need it to properly handle VRM-specific expression controls and bone structures. Following the recommended approach in the official documentation, I registered the `VRMLoaderPlugin` with the `GLTFLoader` to load the model.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// Register VRMLoaderPlugin to enable interpretation of VRM data
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    const vrm = gltf.userData.vrm;
    // Add the model to the scene once loaded
    scene.add(vrm.scene);
    console.log('VRM model loaded:', vrm);
  },
  (progress) => console.log('Loading progress:', progress),
  (error) => console.error('An error happened:', error)
);
```

After successfully displaying the model with Three.js, I wanted to try implementing a viewer with Babylon.js as well. It was fun to compare them since each engine has different rendering and physics calculation methods. Babylon.js felt closer to a game engine compared to Three.js, which provided a clear advantage when constructing complex scenes.

A model that just stands still lacks vitality. Therefore, I put a lot of effort into implementing animations. Moving beyond simply playing motions, I utilized the VRMA (VRM Animation) format. Since VRMA is a format that stores animation data separately, its biggest advantage is that it can be managed independently from the model file. To ensure natural transitions—such as the character greeting, laughing, or dancing depending on the situation—I prepared about 11 preset animations, which ended up being the most labor-intensive part of the entire project.

The crowning achievement of the project was integrating Open-LLM-VTuber. My goal was to create a "virtual character" that does more than just look pretty—it should converse with the user. I created the character's "brain" using an LLM and gave it a "voice" via TTS (Text-to-Speech). By linking this with VRM's lip-sync data, I made the avatar's mouth move in real-time to match the timing of the AI's speech. The experience of connecting the brain, voice, and body into one entity was truly thrilling.

Although I implemented everything using web technologies, I eventually concluded that a standalone program would be better than a browser tab in terms of usability. Thus, I packaged it as a desktop app using Electron. This allowed me to maintain the web tech stack while enabling users to install and run it just like typical broadcasting software.

Finally, since many people likely struggle with choosing between Live2D and VRM, I did a quick comparison. Live2D's strength lies in its unique 2D aesthetic sensibility and sophisticated expression changes, making it the best choice if you prefer an anime-style look. On the other hand, because VRM is a 3D model, it has the overwhelming advantage of free camera movement and the ability to create scenes with a sense of spatial depth. I felt that VRM is much more advantageous when considering resource optimization and scalability in a web environment.

In the end, this was a time that confirmed you can build a powerful and immersive VTuber system using only web technologies. I want to continue evolving this stack to create even smarter avatars in the future.