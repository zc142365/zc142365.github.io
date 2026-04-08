---
title: "Developing Mobile Apps with React Native and Expo"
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

Recently, I worked on porting my web-based AI VTuber project into a mobile app. At first, I thought lightly, "I can just port the web version to mobile," but once I moved into the mobile environment, I realized there were far more considerations than I had anticipated. In particular, due to the nature of an AI character that requires real-time voice interaction, issues like latency and background constraints—which are quite different from the web—became significant hurdles.

The first thing I agonized over when starting the project was the framework. Flutter was a very attractive option, but since I was already familiar with the React ecosystem, I decided it would be more efficient to leverage my existing skills rather than spending time learning a new language like Dart. However, I was also worried about the fatigue that comes with setting up native modules and environments if I used pure React Native CLI. Ultimately, I chose Expo, and I believe it was an excellent decision. Expo manages to strip away the complexity of pure React Native while providing essential native features in a very clean SDK format.

Introducing TypeScript during the development process was a stroke of genius. Unlike the web, if screen transitions or navigation parameters get tangled in a mobile app, debugging runtime errors becomes much more difficult. Thanks to TypeScript, I could strictly manage the props and state values passed between components, allowing me to maintain type safety even as the app grew.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// You can clearly define the types of props using TypeScript.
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

The navigation implementation was also impressive. In the past, I struggled with setting up stack structures and tweaking complex configurations for React Navigation, but since using Expo Router, it feels almost like using Next.js. Because it is file-system based routing, paths are generated automatically as long as the folder structure is set up correctly, allowing the development flow to continue naturally without interruption.

```tsx
import { Link } from 'expo-router';
import { View, Text } from 'react-native';

export default function Page() {
  return (
    <View>
      <Text>This is the index page.</Text>
      <Link href="/details">Go to details page</Link>
    </View>
  );
}
```

However, it wasn't all technical joy. I struggled quite a bit with the real-time communication and audio processing, which are the core components of the AI VTuber app. WebSocket connections that worked perfectly on the web would disconnect the moment the app moved to the background on mobile, or become unstable due to the OS's power management policies. Audio streaming was the same. Unlike the web's `AudioContext`, in a mobile environment, I had to manage audio sessions and precisely control audio permissions and output depending on whether the app was in the foreground or background. Throughout this process, I had to constantly figure out how to combine native modules where the Expo SDK fell short, while maximizing the use of the APIs it provided.

The greatest advantage of Expo is how well it strikes a balance between native modules and the SDK. Most features are already included in the verified Expo SDK, allowing me to implement high-quality features without touching native code directly. Of course, there are times when you need to connect native modules yourself if a specific feature is missing, but thanks to the Expo ecosystem, the barrier to entry felt much lower.

Finally, the most impressive part was the build and deployment process. In the past, I used to exhaust myself either running my MacBook at full capacity to build an iOS app or struggling to set up the Android build environment. But since using EAS (Expo Application Services) Build, I can run builds in the cloud regardless of my local computer's specifications. A single command starts the build, and once it's finished, it's ready for deployment. It was amazing to see a deployment pipeline become this simple.

Ultimately, what I realized through this project is how dramatically the choice of tools can change the development experience. The combination of React Native and Expo goes beyond simply increasing productivity; it provides a powerful foundation that allows developers to focus more on business logic and user experience. If you are considering mobile app development, Expo seems like an option that is truly hard to refuse.