---
title: "Desarrollo de aplicaciones móviles con React Native y Expo"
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

Recientemente, trabajé en la migración de mi proyecto de AI VTuber, que originalmente era basado en web, a una aplicación móvil. Al principio, pensé de forma ligera: "Simplemente portaré la versión web a móvil y listo". Sin embargo, al pasar al entorno móvil, me di cuenta de que había mucho más que considerar de lo que imaginaba. Especialmente debido a la naturaleza de un personaje de IA que debe intercambiar voz en tiempo real, la latencia y las restricciones de segundo plano (background), que son completamente diferentes a las de la web, se convirtieron en obstáculos importantes.

Al comenzar el proyecto, lo primero que tuve que decidir fue el framework. Flutter era una opción muy atractiva, pero como ya estoy familiarizado con el ecosistema de React, decidí que sería más eficiente aprovechar las tecnologías que ya conozco en lugar de dedicar tiempo a aprender un nuevo lenguaje como Dart. Por otro lado, usar React Native CLI puro me preocupaba por la fatiga que conlleva la configuración del entorno y de los módulos nativos. Al final, elegí Expo, y creo que fue una decisión excelente. Expo logra eliminar la complejidad de React Native puro y, al mismo tiempo, proporciona las funciones nativas necesarias de forma muy limpia a través de su SDK.

Introducir TypeScript durante el proceso de desarrollo fue un acierto total. A diferencia de la web, en una aplicación móvil, si hay errores en la navegación o en los parámetros de transición de pantalla, el debugging se vuelve mucho más complicado cuando ocurre un error en tiempo de ejecución. Gracias a TypeScript, pude gestionar estrictamente los props y los estados que se pasan entre componentes, lo que me permitió mantener la seguridad de tipos (type safety) incluso a medida que la aplicación crecía.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// Con TypeScript, puedes definir claramente los tipos de los props.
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

La implementación de la navegación también fue impresionante. Antes, perdía mucho tiempo configurando la estructura de la pila (stack) y ajustando configuraciones complejas con React Navigation, pero desde que empecé a usar Expo Router, sentí que estaba usando algo similar a Next.js. Al ser un enrutamiento basado en el sistema de archivos, las rutas se generan automáticamente si organizas bien la estructura de carpetas, lo que permite que el flujo de desarrollo sea continuo y natural.

```tsx
import { Link } from 'expo-router';
import { View, Text } from 'react-native';

export default function Page() {
  return (
    <View>
      <Text>Esta es la página de índice.</Text>
      <Link href="/details">Ir a la página de detalles</Link>
    </View>
  );
}
```

Sin embargo, no todo fue diversión técnica. Tuve bastantes dificultades con la comunicación en tiempo real y el procesamiento de audio, que son el núcleo de una app de AI VTuber. Las conexiones WebSocket, que funcionaban perfectamente en la web, se cortaban en el móvil en el momento en que la aplicación pasaba a segundo plano, o se volvían inestables debido a las políticas de gestión de energía del sistema operativo. Lo mismo ocurría con el streaming de audio. A diferencia del `AudioContext` de la web, en el entorno móvil es necesario gestionar las sesiones de audio y controlar con precisión los permisos y la salida de audio dependiendo de si la app está en primer plano (foreground) o en segundo plano (background). En este proceso, tuve que aprovechar al máximo las API proporcionadas por el SDK de Expo y, al mismo tiempo, pensar constantemente cómo combinar módulos nativos para cubrir lo que faltaba.

La mayor ventaja de Expo es que mantiene un equilibrio excelente entre los módulos nativos y el SDK. La mayoría de las funciones necesarias ya están incluidas en el SDK de Expo, lo que permite implementar funcionalidades de alto nivel sin tener que tocar el código nativo directamente. Por supuesto, cuando falta alguna función específica, llega el momento de conectar módulos nativos por cuenta propia, pero gracias al ecosistema de Expo, la barrera de entrada se siente mucho más baja.

Por último, la parte que más me impresionó fue el proceso de build y despliegue. Antes, para compilar una app de iOS, tenía que poner al máximo la capacidad de mi MacBook, o perdía energías intentando configurar el entorno de build para Android. Pero desde que uso EAS (Expo Application Services) Build, puedo realizar los builds en la nube sin importar las especificaciones de mi computadora local. Con un solo comando comienza el build y, al terminar, la aplicación está lista para el despliegue. Fue sorprendente ver cómo el pipeline de despliegue podía simplificarse tanto.

En conclusión, lo que aprendí con este proyecto es cómo la elección de las herramientas puede cambiar drásticamente la experiencia de desarrollo. La combinación de React Native y Expo no solo aumenta la productividad, sino que constituye una base sólida que permite al desarrollador concentrarse más en la lógica de negocio y en la experiencia del usuario. Si estás considerando el desarrollo de aplicaciones móviles, creo que Expo es una opción difícil de rechazar.