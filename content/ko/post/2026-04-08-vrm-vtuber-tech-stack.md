---
title: "VRM과 VTuber 기술 스택: 웹에서 3D 아바타 구현하기"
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

# 웹 기반 VRM 아바타와 VTuber 기술 스택 구축기

요즘 버튜버(VTuber) 기술이 정말 뜨겁다. 단순히 방송용 소프트웨어를 사용하는 걸 넘어, 웹 기술만으로 아바타를 렌더링하고 AI와 결합해 상호작용하는 시스템을 직접 구축해보고 싶다는 생각이 들었다. 그래서 VRM 모델을 웹에서 돌리고, AI를 결합해 마치 살아있는 캐릭터처럼 움직이게 만드는 기술 스택을 하나씩 쌓아봤다.

가장 먼저 이해해야 했던 건 VRM 포맷이었다. VRM은 Pixiv에서 만든 3D 아바타 표준 포맷인데, 이게 정말 신의 한 수라고 생각한다. 예전에는 3D 모델을 쓰려면 특정 소프트웨어에 종속되는 경우가 많았는데, VRM 덕분에 웹이나 다양한 플랫폼에서 공통적으로 사용할 수 있는 표준이 생겼다. 덕분에 모델 하나로 웹 뷰어부터 데스크톱 앱까지 자유롭게 가져다 쓸 수 있었다.

웹에서 3D를 구현할 때 가장 먼저 손에 잡힌 건 Three.js였다. 웹 3D의 정석 같은 존재라 자료도 많고 라이브러리 생태계도 탄탄하다. 하지만 VRM 모델을 단순히 불러오는 것만으로는 부족했다. `@pixiv/three-vrm`이라는 라이브러리가 필수적이었는데, 이걸 사용해야 VRM 특유의 표정 제어나 본(Bone) 구조를 제대로 다룰 수 있다. 공식 문서에서 권장하는 방식대로 `GLTFLoader`에 `VRMLoaderPlugin`을 등록해서 모델을 로드하는 과정을 거쳤다.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// VRMLoaderPlugin을 등록해서 VRM 데이터를 해석할 수 있게 만든다
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    const vrm = gltf.userData.vrm;
    // 모델이 로드되면 씬에 추가한다
    scene.add(vrm.scene);
    console.log('VRM model loaded:', vrm);
  },
  (progress) => console.log('Loading progress:', progress),
  (error) => console.error('An error happened:', error)
);
```

Three.js로 모델을 띄우는 데 성공하고 나니, 이번에는 Babylon.js로도 뷰어를 구현해보고 싶었다. 엔진마다 렌더링 방식이나 물리 연산 처리 방식이 달라서 비교해보는 재미가 있었다. Babylon.js는 Three.js에 비해 좀 더 게임 엔진에 가까운 느낌을 줘서, 복잡한 씬을 구성할 때의 장점이 확실히 느껴졌다.

모델이 가만히 서 있기만 하면 생동감이 떨어지기 마련이다. 그래서 애니메이션 구현에 공을 많이 들였다. 단순히 동작을 재생하는 걸 넘어, VRMA(VRM Animation) 포맷을 활용했다. VRMA는 애니메이션 데이터만 별도로 저장하는 포맷이라 모델 파일과 분리해서 관리할 수 있다는 게 큰 장점이다. 상황에 따라 캐릭터가 인사하거나, 웃거나, 춤을 추는 동작을 자연스럽게 전환하기 위해 11개 정도의 프리셋 애니메이션을 준비해서 구현해봤는데, 이 과정이 전체 프로젝트에서 가장 손이 많이 갔다.

프로젝트의 화룡점정은 Open-LLM-VTuber를 결합하는 작업이었다. 단순히 보는 아바타를 넘어, 사용자와 대화하는 '가상 캐릭터'를 만드는 것이 목표였다. LLM(거대언어모델)을 통해 캐릭터의 '뇌'를 만들고, TTS(Text-to-Speech)로 '목소리'를 입혔다. 여기에 VRM의 입 모양(Lip-sync) 데이터를 연동해서, AI가 말하는 타이밍에 맞춰 아바타의 입이 실시간으로 움직이게 만들었다. 뇌, 목소리, 몸이 하나로 연결되는 경험은 정말 짜릿했다.

이렇게 웹 기술로 모든 걸 구현했지만, 사용성 측면을 고민하다 보니 결국 브라우저 탭보다는 독립적인 프로그램이 낫겠다는 결론이 나왔다. 그래서 Electron을 사용해 데스크톱 앱으로 패키징했다. 웹 기술 스택을 그대로 유지하면서도, 사용자가 마치 일반적인 방송용 소프트웨어를 쓰는 것처럼 설치하고 실행할 수 있게 만들 수 있었다.

마지막으로 작업을 하며 Live2D와 VRM 사이에서 고민하는 분들이 많을 것 같아 비교도 해봤다. Live2D는 2D 특유의 미학적인 감성과 정교한 표정 변화가 강점이라 애니메이션 스타일을 선호한다면 최고의 선택이다. 반면 VRM은 3D 모델이기 때문에 카메라 워킹이 자유롭고, 공간감이 느껴지는 연출이 가능하다는 압도적인 장점이 있다. 웹 환경에서의 리소스 최적화나 확장성을 고려한다면 VRM이 훨씬 유리한 면이 많다고 느꼈다.

결과적으로 웹 기술만으로도 충분히 강력하고 몰입감 넘치는 버튜버 시스템을 구축할 수 있다는 걸 확인한 시간이었다. 앞으로 이 스택을 더 발전시켜서 더 똑똑한 아바타를 만들어보고 싶다.