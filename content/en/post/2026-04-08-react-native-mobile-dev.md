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

## Overview

This post describes the technical differences encountered when transitioning an AI VTuber project implemented in a web environment to a mobile application, and the development strategies based on React Native and Expo used to resolve them. Unlike web environments, mobile environments involve network latency, background execution constraints, and resource limitations due to OS power management policies. This article details the technology stack and implementation methods chosen to overcome these constraints.

## Technology Stack Selection and Architecture

The combination of React Native and Expo was selected as the framework for mobile application development. While alternatives like Flutter exist, the decision was made to maximize development efficiency by leveraging existing proficiency in the React ecosystem.

The reason for adopting Expo instead of pure React Native CLI (Command Line Interface) was to minimize the complexity of Native Module configuration. Expo provides various native features in the form of an SDK (Software Development Kit), creating an environment where developers can use high-level APIs without having to write Java/Kotlin or Objective-C/Swift code directly.

Additionally, TypeScript was introduced to prevent runtime errors as the application scales. Since mobile apps are highly susceptible to crashes caused by data type mismatches during screen transitions and navigation parameter passing, securing stability through strict type definitions is essential.

## Core Implementation: Type Safety and Routing

### 1. Defining Component Interfaces with TypeScript
To prevent errors that may occur when passing data between components, we use Interfaces to explicitly define the types of Props.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// Strictly define the types of Props passed to the component
interface WelcomeProps {
  name: string;
  age?: number; // Optional Property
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
 * <WelcomeMessage name="Alice" age={25} /> -> Works correctly
 * <WelcomeMessage name={123} /> -> Type error occurs at compile time
 */
export default WelcomeMessage;
```

### 2. File-based Routing via Expo Router
Moving away from traditional React Navigation configuration methods, we applied Expo Router, which supports file-based routing similar to Next.js. This approach makes the directory structure correspond directly to the app's routes, increasing the intuitiveness of route management.

```tsx
import { Link } from 'expo-router';
import { View, Text, StyleSheet } from 'react-native';

export default function IndexPage() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Main Page</Text>
      {/* Declarative navigation based on file path */}
      <Link href="/details" style={styles.link}>
        Go to Details Page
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
 * When the user clicks the link, they are immediately transitioned to the component at the app/details.tsx path.
 */
```

## Technical Challenges: Real-time Communication and Audio Processing

During the implementation of real-time voice communication—the core feature of the AI VTuber service—technical difficulties unique to the mobile environment arose.

### 1. Maintaining WebSocket Connections and Background Constraints
Unlike web browsers, mobile OSs may forcibly limit network connections or suspend processes when an app moves to the background to improve battery efficiency. This caused WebSocket connections to disconnect unexpectedly. To resolve this, we monitored the app state (Foreground/Background) and optimized the reconnection logic and background task settings for when connections are lost.

### 2. Audio Session Management
The web's `AudioContext` API differs from mobile audio policies. On mobile, there are requirements to allow audio output only when the app is in the foreground or to control audio sessions during system events, such as receiving a phone call. By utilizing the audio management APIs provided by the Expo SDK, we precisely controlled audio permission acquisition and playback mode according to the app's state.

## Build and Deployment Process: EAS (Expo Application Services)

To increase the efficiency of application builds and deployments, we introduced EAS (Expo Application Services). The traditional local build method had drawbacks, such as consuming high-spec hardware resources and requiring significant time to configure separate build environments for Android and iOS.

EAS Build provides a cloud-based build infrastructure, offering the following advantages:
- **Resource Independence**: Builds are performed on cloud servers regardless of the local computer's specifications.
- **Environment Consistency**: Since builds proceed in the same cloud environment, it prevents "it works on my machine but not on the server" environment issues.
- **Deployment Automation**: It is easy to build a pipeline that leads from build completion to store deployment.

```bash
# Example EAS cloud build commands
# Run build for iOS simulator
eas build --profile development --platform ios

# Generate Android App Bundle (AAB) and prepare for deployment
eas build --profile production --platform android
```

## Conclusion

The combination of React Native and Expo effectively abstracts the environmental constraints and complexities encountered during mobile application development. Securing type safety through TypeScript, efficient navigation management using Expo Router, and a cloud build system via EAS provide an environment where developers can focus on business logic and enhancing the User Experience (UX). In particular, when implementing features that require native-level control, such as real-time communication, the ability to utilize the Expo SDK becomes a key factor in determining development productivity.