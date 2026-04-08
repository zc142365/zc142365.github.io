---
title: "React Native와 Expo로 모바일 앱 개발하기"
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

## 개요

웹 환경에서 구현된 AI VTuber 프로젝트를 모바일 애플리케이션으로 전환하는 과정에서 발생하는 기술적 차이점과 이를 해결하기 위한 React Native 및 Expo 기반의 개발 전략을 기술한다. 웹 환경과 달리 모바일 환경은 네트워크 레이턴시(Latency), 백그라운드 실행 제약(Background Execution Constraints), 그리고 운영체제(OS)의 전력 관리 정책에 따른 리소스 제한이 존재한다. 본 글에서는 이러한 제약 사항을 극복하기 위해 선택한 기술 스택과 구현 방식을 상세히 다룬다.

## 기술 스택 선정 및 아키텍처

모바일 애플리케이션 개발을 위한 프레임워크로 React Native와 Expo 조합이 선정되었다. Flutter와 같은 대안이 존재하나, 기존 React 생태계의 숙련도를 활용하여 개발 효율성을 극대화하는 방향으로 결정되었다.

순수 React Native CLI(Command Line Interface) 대신 Expo를 채택한 이유는 네이티브 모듈(Native Module) 설정의 복잡성을 최소화하기 위함이다. Expo는 다양한 네이티브 기능을 SDK(Software Development Kit) 형태로 제공하여, 개발자가 직접 Java/Kotlin 또는 Objective-C/Swift 코드를 작성하지 않고도 고수준의 API를 사용할 수 있는 환경을 구축한다.

또한, 애플리케이션의 규모 확장에 따른 런타임 에러(Runtime Error)를 방지하기 위해 TypeScript를 도입하였다. 모바일 앱은 화면 전환 및 네비게이션 파라미터(Navigation Parameter) 전달 과정에서 데이터 타입 불일치로 인한 크래시(Crash) 발생 가능성이 높으므로, 엄격한 타입 정의를 통한 안정성 확보가 필수적이다.

## 핵심 구현: 타입 안정성 및 라우팅

### 1. TypeScript를 이용한 컴포넌트 인터페이스 정의
컴포넌트 간 데이터 전달 시 발생할 수 있는 오류를 방지하기 위해 Interface를 활용하여 Props의 타입을 명시적으로 정의한다.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// 컴포넌트에 전달되는 Props의 타입을 엄격하게 정의
interface WelcomeProps {
  name: string;
  age?: number; // 선택적 프로퍼티(Optional Property)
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
 * <WelcomeMessage name="Alice" age={25} /> -> 정상 동작
 * <WelcomeMessage name={123} /> -> 컴파일 단계에서 타입 에러 발생
 */
export default WelcomeMessage;
```

### 2. Expo Router를 통한 파일 시스템 기반 라우팅
기존의 React Navigation 설정 방식에서 벗어나, Next.js와 유사한 파일 시스템 기반 라우팅(File-based Routing)을 지원하는 Expo Router를 적용하였다. 이는 디렉토리 구조가 곧 앱의 경로(Route)가 되는 방식으로, 경로 관리의 직관성을 높인다.

```tsx
import { Link } from 'expo-router';
import { View, Text, StyleSheet } from 'react-native';

export default function IndexPage() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>메인 페이지</Text>
      {/* 파일 경로 기반의 선언적 네비게이션 구현 */}
      <Link href="/details" style={styles.link}>
        상세 페이지로 이동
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
 * 사용자가 링크 클릭 시 app/details.tsx 경로의 컴포넌트로 즉시 전환됨
 */
```

## 기술적 과제: 실시간 통신 및 오디오 처리

AI VTuber 서비스의 핵심 기능인 실시간 음성 통신 구현 과정에서 모바일 환경 특유의 기술적 난제가 발생하였다.

### 1. WebSocket 연결 유지 및 백그라운드 제약
웹 브라우저와 달리 모바일 OS는 배터리 효율을 위해 앱이 백그라운드로 전환될 경우 네트워크 연결을 강제로 제한하거나 프로세스를 일시 정지시킨다. 이로 인해 WebSocket 연결이 예기치 않게 단절되는 현상이 발생하였다. 이를 해결하기 위해 앱의 상태(Foreground/Background)를 모니터링하고, 연결이 끊겼을 때의 재연결 로직(Reconnection Logic)과 백그라운드 태스크(Background Task) 설정을 최적화하였다.

### 2. 오디오 세션(Audio Session) 관리
웹의 `AudioContext` API는 모바일 환경의 오디오 정책과 차이가 있다. 모바일에서는 앱이 포그라운드 상태일 때만 오디오 출력을 허용하거나, 전화 수신 등 시스템 이벤트 발생 시 오디오 세션을 제어해야 하는 요구사항이 존재한다. Expo SDK에서 제공하는 오디오 관리 API를 활용하여, 앱의 상태에 따른 오디오 권한(Permission) 획득 및 출력 모드(Playback Mode)를 정밀하게 제어하였다.

## 빌드 및 배포 프로세스: EAS(Expo Application Services)

애플리케이션의 빌드 및 배포 효율성을 높이기 위해 EAS(Expo Application Services)를 도입하였다. 기존의 로컬 빌드 방식은 고사양의 하드웨어 자원을 소모하며, Android 및 iOS 각각의 빌드 환경을 구성하는 데 많은 시간이 소요된다는 단점이 있었다.

EAS Build는 클라우드 기반의 빌드 인프라를 제공하여 다음과 같은 이점을 제공한다.
- **리소스 독립성**: 로컬 컴퓨터의 사양과 관계없이 클라우드 서버에서 빌드 수행
- **환경 일관성**: 동일한 클라우드 환경에서 빌드가 진행되므로 '내 컴퓨터에서는 되는데 서버에서는 안 되는' 환경 문제를 방지
- **배포 자동화**: 빌드 완료 후 스토어 배포까지 이어지는 파이프라인 구축 용이

```bash
# EAS를 이용한 클라우드 빌드 명령어 예시
# iOS 시뮬레이터용 빌드 실행
eas build --profile development --platform ios

# Android App Bundle(AAB) 생성 및 배포 준비
eas build --profile production --platform android
```

## 마무리

React Native와 Expo의 조합은 모바일 애플리케이션 개발 시 발생하는 환경적 제약과 복잡성을 효과적으로 추상화한다. TypeScript를 통한 타입 안정성 확보, Expo Router를 이용한 효율적인 네비게이션 관리, 그리고 EAS를 통한 클라우드 빌드 체계는 개발자가 비즈니스 로직과 사용자 경험(UX) 고도화에 집중할 수 있는 환경을 제공한다. 특히 실시간 통신과 같은 네이티브 수준의 제어가 필요한 기능 구현 시, Expo SDK의 활용 능력은 개발 생산성을 결정짓는 핵심 요소가 된다.
