---
title: "Stack tecnológico de VRM y VTuber: Implementación de avatares 3D en la web"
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

## Resumen

Recientemente, la tecnología VTuber ha ido más allá del simple uso de software de transmisión, expandiéndose hacia sistemas interactivos que combinan el renderizado en tiempo real basado en tecnologías web con inteligencia artificial (AI). En este artículo, analizamos el stack tecnológico para implementar avatares 3D en entornos de navegadores web basados en el formato VRM, integrando modelos de lenguaje de gran tamaño (LLM) y tecnología de síntesis de voz (TTS) para construir personajes virtuales inteligentes.

## Entendiendo el formato estándar VRM

La clave de la implementación de avatares 3D reside en el uso del formato VRM (Virtual Reality Model). VRM es un formato estándar para avatares 3D establecido por Pixiv, que ofrece interoperabilidad sin depender de un software específico. Resuelve el problema de la fragmentación de los datos de modelos 3D existentes por plataforma y permite utilizar los mismos datos de modelo de manera consistente en diversos entornos, como visores web, aplicaciones de escritorio y plataformas de metaverso.

## Arquitectura de renderizado 3D basada en la web

### Three.js y @pixiv/three-vrm
Para implementar gráficos 3D en entornos web, utilizamos la biblioteca Three.js basada en WebGL (Web Graphics Library). Sin embargo, es difícil controlar la estructura de datos especial de los modelos VRM utilizando solo un cargador GLTF (GL Transmission Format) convencional. Para controlar la estructura de huesos (Bone), acceder a los datos de expresiones (Expression) y realizar deformaciones de malla (Mesh) en modelos VRM, la biblioteca `@pixiv/three-vrm` es esencial.

Al cargar el modelo, se debe configurar un parser capaz de interpretar los datos VRM registrando el `VRMLoaderPlugin` en el `GLTFLoader`.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// Registra VRMLoaderPlugin para definir el proceso de interpretación de datos VRM
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    // Accede al objeto VRM cargado a través de gltf.userData
    const vrm = gltf.userData.vrm;
    
    // Añadir el modelo a la escena (Scene)
    scene.add(vrm.scene);
    
    /**
     * Ejemplo de entrada/salida
     * Input: 'path/to/model.vrm' (Ruta del archivo VRM)
     * Output: vrm object (Objeto que permite controlar Expression, Bone, BlendShape)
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

### Comparación de motores utilizando Babylon.js
Además de Three.js, es posible realizar la implementación utilizando Babylon.js. Babylon.js tiene un carácter más cercano a un motor de juegos (Game Engine) en comparación con Three.js, y ofrece funciones optimizadas para cálculos físicos (Physics Engine) y configuraciones de escenas complejas. Se debe elegir el motor que se ajuste a los requisitos del proyecto, considerando las diferencias en el pipeline de renderizado y los métodos de gestión de recursos de cada motor.

## Implementación de animación e interacción

### Gestión de animaciones con VRMA
Para la implementación de los movimientos del personaje, se aplica el formato VRMA (VRM Animation). VRMA es un estándar que almacena los datos de animación separados del archivo del modelo, lo que proporciona la flexibilidad de reemplazar solo los datos de animación sin cambiar el modelo. En este sistema, hemos construido 11 tipos de animaciones preestablecidas (presets), como saludos, risas y bailes, para lograr transiciones (Transition) de movimiento naturales según la situación.

### Integración de AI: Arquitectura Open-LLM-VTuber
Para implementar un personaje inteligente que vaya más allá del simple renderizado, combinamos el siguiente stack tecnológico:

1.  **Cerebro (Brain):** Interpreta las preguntas del usuario a través de un LLM (Large Language Model) y genera respuestas acordes a la personalidad del personaje.
2.  **Voz (Voice):** Convierte el texto generado en datos de voz mediante un motor de TTS (Text-to-Speech).
3.  **Cuerpo (Body):** Sincroniza en tiempo real los datos de salida de audio del TTS con los datos de movimiento de labios (Lip-sync) de VRM, de modo que la boca del avatar cambie al ritmo de la salida de voz.

## Despliegue y optimización

Aunque es un sistema basado en tecnologías web, se empaqueta como una aplicación de escritorio utilizando Electron para mejorar la comodidad del usuario y proporcionar un entorno de ejecución independiente. Esto permite superar las limitaciones del navegador y ofrecer una experiencia de usuario (UX) similar a la del software de transmisión convencional.

### Comparación técnica: Live2D vs VRM
| Elemento de comparación | Live2D | VRM (3D) |
| :--- | :--- | :--- |
| **Dimensión** | 2D (Énfasis en estética plana) | 3D (Énfasis en sensación espacial) |
| **Movimiento de cámara** | Limitado (Sin movimiento en el eje Z) | Libre (Renderizado desde múltiples ángulos) |
| **Escalabilidad** | Requiere dibujos 2D sofisticados | Facilidad para reutilizar assets 3D y aplicar efectos físicos |
| **Optimización web** | Ventajoso para la ligereza de recursos | Requiere renderizado de alto rendimiento basado en WebGL |

## Conclusión

Al combinar el stack tecnológico web (Three.js, VRM, LLM, Electron), es posible construir sistemas de personajes virtuales con un alto nivel de inmersión incluso en entornos de navegador. El formato VRM aumenta la eficiencia del desarrollo mediante la estandarización de los modelos 3D, y su combinación con la tecnología de AI hace evolucionar al avatar de un simple objeto visual a un agente de interacción activo.