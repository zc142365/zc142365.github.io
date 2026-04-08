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

최근에 웹 기반으로 만들었던 AI VTuber 프로젝트를 모바일 앱으로 옮겨보는 작업을 진행했다. 처음에는 단순히 "웹 버전을 모바일로 포팅하면 되겠지"라고 가볍게 생각했는데, 막상 모바일 환경으로 넘어오니 고려해야 할 것들이 생각보다 훨씬 많았다. 특히 실시간으로 음성을 주고받아야 하는 AI 캐릭터의 특성상, 웹과는 완전히 다른 레이턴시와 백그라운드 제약 사항들이 발목을 잡았다.

프로젝트를 시작하면서 가장 먼저 고민했던 건 역시 프레임워크였다. Flutter도 아주 매력적인 선택지였지만, 이미 React 생태계에 익숙한 상태라 새로운 언어인 Dart를 배우는 데 시간을 쓰기보다는 익숙한 기술을 활용하는 게 효율적이라고 판단했다. 그렇다고 순수 React Native CLI를 쓰자니, 네이티브 모듈 설정이나 환경 구성 단계에서 오는 피로감이 걱정됐다. 결국 Expo를 선택했는데, 이건 정말 탁월한 결정이었다고 본다. Expo는 순수 React Native의 복잡함을 걷어내면서도, 필요한 네이티브 기능들을 SDK 형태로 아주 깔끔하게 제공해줬기 때문이다.

개발 과정에서 TypeScript를 도입한 건 신의 한 수였다. 모바일 앱은 웹과 달리 화면 전환이나 네비게이션 파라미터가 꼬이면 런타임 에러가 발생했을 때 디버깅하기가 훨씬 까다롭다. TypeScript 덕분에 컴포넌트 간에 주고받는 props나 상태 값들을 엄격하게 관리할 수 있었고, 덕분에 앱이 커져도 타입 안전성을 유지하며 개발할 수 있었다.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// TypeScript를 사용해 props의 타입을 명확히 정의할 수 있다.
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

네비게이션 구현도 인상적이었다. 예전에는 React Navigation을 설정하느라 스택 구조를 짜고 복잡한 설정을 만지느라 고생했는데, Expo Router를 사용하면서부터는 마치 Next.js를 쓰는 것 같은 기분이 들었다. 파일 시스템 기반의 라우팅이라 폴더 구조만 잘 잡으면 자동으로 경로가 생성되니, 개발 흐름이 끊기지 않고 자연스럽게 이어졌다.

```tsx
import { Link } from 'expo-router';
import { View, Text } from 'react-native';

export default function Page() {
  return (
    <View>
      <Text>이것은 인덱스 페이지다.</Text>
      <Link href="/details">상세 페이지로 이동</Link>
    </View>
  );
}
```

하지만 기술적인 즐거움만 있었던 건 아니다. AI VTuber 앱의 핵심인 실시간 통신과 오디오 처리 부분에서 꽤나 고생했다. 웹에서는 잘만 돌아가던 WebSocket 연결이 모바일에서는 앱이 백그라운드로 전환되는 순간 끊기거나, OS의 전력 관리 정책 때문에 연결이 불안정해지는 이슈가 발생했다. 오디오 스트리밍 역시 마찬가지였다. 웹의 `AudioContext`와는 다르게 모바일 환경에서는 오디오 세션을 관리하고, 앱이 포그라운드인지 백그라운드인지에 따라 오디오 권한과 출력을 정밀하게 제어해야 했다. 이 과정에서 Expo SDK가 제공하는 API들을 최대한 활용하면서도, 부족한 부분은 네이티브 모듈을 어떻게 조합해야 할지 끊임없이 고민해야 했다.

Expo의 가장 큰 장점은 이처럼 네이티브 모듈과 SDK 사이의 균형을 아주 잘 잡고 있다는 점이다. 웬만한 기능은 이미 검증된 Expo SDK 안에 다 들어있어서, 직접 네이티브 코드를 건드리지 않고도 수준 높은 기능을 구현할 수 있었다. 물론 특정 기능이 부족할 때는 직접 네이티브 모듈을 연결해야 하는 상황도 오지만, Expo의 생태계 덕분에 그 진입장벽이 훨씬 낮게 느껴졌다.

마지막으로 가장 감동적이었던 부분은 빌드와 배포 과정이었다. 예전에는 iOS 앱을 빌드하기 위해 맥북 성능을 풀가동하거나, Android 빌드 환경을 맞추느라 진을 다 빼곤 했다. 하지만 EAS(Expo Application Services) Build를 사용하면서부터는 로컬 컴퓨터의 사양에 구애받지 않고 클라우드에서 빌드를 진행할 수 있었다. 명령어 한 줄이면 빌드가 시작되고, 완료되면 배포 준비가 끝난다. 배포 파이프라인이 이렇게 단순해질 수 있다는 게 놀라웠다.

결국 이번 프로젝트를 통해 느낀 건, 도구의 선택이 개발 경험을 얼마나 드라마틱하게 바꿀 수 있느냐는 점이다. React Native와 Expo의 조합은 단순히 생산성을 높여주는 것을 넘어, 개발자가 비즈니스 로직과 사용자 경험에 더 집중할 수 있게 만들어주는 강력한 기반이 되어줬다. 모바일 앱 개발을 고민하고 있다면, Expo는 정말 거절하기 힘든 선택지인 것 같다.