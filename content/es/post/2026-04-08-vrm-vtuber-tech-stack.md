---
title: "VRM y el stack tecnológico de VTuber: Implementando avatares 3D en la web"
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

# Construyendo un stack tecnológico para avatares VRM y VTuber basados en la web

Hoy en día, la tecnología VTuber está en su apogeo. Más allá de simplemente usar software de transmisión, sentí la necesidad de construir mi propio sistema que pudiera renderizar avatares utilizando únicamente tecnologías web e integrarlos con IA para permitir la interacción. Por ello, decidí construir paso a paso un stack tecnológico que permitiera ejecutar modelos VRM en la web y combinarlos con IA para que se movieran como personajes vivos.

Lo primero que tuve que entender fue el formato VRM. VRM es un formato estándar para avatares 3D creado por Pixiv, y creo que ha sido una decisión magistral. Antes, para usar modelos 3D, a menudo dependías de un software específico, pero gracias a VRM, existe un estándar que se puede utilizar de forma común en la web y en diversas plataformas. Esto me permitió llevar un mismo modelo libremente desde un visor web hasta una aplicación de escritorio.

Al implementar 3D en la web, lo primero que utilicé fue Three.js. Es el estándar de facto para el 3D en la web, por lo que cuenta con mucha documentación y un ecosistema de librerías muy sólido. Sin embargo, simplemente cargar un modelo VRM no era suficiente. La librería `@pixiv/three-vrm` resultó ser esencial, ya que es necesaria para manejar correctamente el control de expresiones y la estructura de los bones (huesos) característicos de VRM. Siguiendo la recomendación de la documentación oficial, registré el `VRMLoaderPlugin` en el `GLTFLoader` para realizar el proceso de carga del modelo.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// Registramos el VRMLoaderPlugin para que pueda interpretar los datos VRM
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    const vrm = gltf.userData.vrm;
    // Una vez cargado el modelo, se añade a la escena
    scene.add(vrm.scene);
    console.log('VRM model loaded:', vrm);
  },
  (progress) => console.log('Loading progress:', progress),
  (error) => console.error('An error happened:', error)
);
```

Tras lograr mostrar el modelo con Three.js, quise intentar implementar también un visor con Babylon.js. Fue divertido compararlos, ya que cada motor tiene diferentes métodos de renderizado y de procesamiento de físicas. Babylon.js da una sensación más cercana a un motor de videojuegos en comparación con Three.js, lo que se traduce en una ventaja clara al configurar escenas complejas.

Si un modelo se queda simplemente parado, pierde vitalidad. Por eso, dediqué mucho esfuerzo a la implementación de animaciones. Más allá de simplemente reproducir movimientos, utilicé el formato VRMA (VRM Animation). La gran ventaja de VRMA es que es un formato que almacena los datos de animación por separado, lo que permite gestionarlos independientemente del archivo del modelo. Para lograr transiciones naturales cuando el personaje saluda, sonríe o baila según la situación, preparé e implementé unos 11 presets de animación, y este proceso fue el que más trabajo requirió en todo el proyecto.

La pieza culminante del proyecto fue la integración de Open-LLM-VTuber. El objetivo era ir más allá de un avatar que solo se mira, para crear un "personaje virtual" con el que el usuario pudiera conversar. Utilicé un LLM (Large Language Model) para crear el "cerebro" del personaje y le otorgué una "voz" mediante TTS (Text-to-Speech). A esto le sumé la sincronización de los datos de movimiento de la boca (Lip-sync) de VRM, logrando que la boca del avatar se moviera en tiempo real al ritmo de lo que la IA decía. La experiencia de conectar el cerebro, la voz y el cuerpo en uno solo fue realmente emocionante.

Aunque implementé todo con tecnologías web, al pensar en la usabilidad, llegué a la conclusión de que un programa independiente era mejor que una pestaña del navegador. Por ello, utilicé Electron para empaquetarlo como una aplicación de escritorio. De este modo, pude mantener el mismo stack tecnológico web, pero permitiendo que el usuario lo instale y ejecute como si fuera un software de transmisión convencional.

Por último, al trabajar, pensé que muchos podrían estar dudando entre Live2D y VRM, así que hice una comparación. Live2D destaca por su estética 2D única y sus cambios de expresión sofisticados, por lo que es la mejor opción si prefieres un estilo de animación tradicional. Por otro lado, al ser VRM un modelo 3D, tiene la ventaja abrumadora de permitir movimientos de cámara libres y una puesta en escena con sensación de profundidad espacial. Sentí que, si se considera la optimización de recursos y la escalabilidad en entornos web, VRM ofrece muchas más ventajas.

En conclusión, este tiempo me ha servido para confirmar que, incluso solo con tecnologías web, es posible construir un sistema VTuber lo suficientemente potente y envolvente. Quiero seguir desarrollando este stack para crear avatares cada vez más inteligentes.