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

## Resumen

En este artículo, describimos el proceso de transición de un proyecto de AI VTuber implementado en un entorno web hacia una aplicación móvil, detallando las diferencias técnicas encontradas y la estrategia de desarrollo basada en React Native y Expo para resolverlas. A diferencia del entorno web, el entorno móvil presenta desafíos como la latencia de red (Latency), restricciones de ejecución en segundo plano (Background Execution Constraints) y limitaciones de recursos debido a las políticas de gestión de energía del sistema operativo (OS). Analizaremos detalladamente el stack tecnológico y los métodos de implementación elegidos para superar estas limitaciones.

## Selección del Stack Tecnológico y Arquitectura

Para el desarrollo de la aplicación móvil, se seleccionó la combinación de React Native y Expo. Aunque existen alternativas como Flutter, se decidió optar por este stack para maximizar la eficiencia del desarrollo aprovechando la experiencia previa en el ecosistema de React.

En lugar de utilizar React Native CLI (Command Line Interface) puro, adoptamos Expo para minimizar la complejidad de la configuración de los Native Modules. Expo proporciona diversas funcionalidades nativas en forma de SDK (Software Development Kit), lo que permite a los desarrolladores utilizar APIs de alto nivel sin necesidad de escribir código directamente en Java/Kotlin u Objective-C/Swift.

Además, implementamos TypeScript para prevenir Runtime Errors a medida que la aplicación escala. Dado que en las aplicaciones móviles existe una alta probabilidad de que ocurran crashes debido a la inconsistencia de tipos de datos durante la transición de pantallas y el paso de Navigation Parameters, asegurar la estabilidad mediante definiciones de tipos estrictas es fundamental.

## Implementación Core: Seguridad de Tipos y Enrutamiento

### 1. Definición de interfaces de componentes con TypeScript
Para evitar errores durante la transferencia de datos entre componentes, utilizamos Interfaces para definir explícitamente los tipos de las Props.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// Definición estricta de los tipos de las Props pasadas al componente
interface WelcomeProps {
  name: string;
  age?: number; // Propiedad opcional (Optional Property)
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
 * Ejemplo de entrada:
 * <WelcomeMessage name="Alice" age={25} /> -> Funciona correctamente
 * <WelcomeMessage name={123} /> -> Error de tipo en la etapa de compilación
 */
export default WelcomeMessage;
```

### 2. Enrutamiento basado en el sistema de archivos con Expo Router
Abandonando el método tradicional de configuración de React Navigation, implementamos Expo Router, que soporta File-based Routing de manera similar a Next.js. En este modelo, la estructura de directorios define directamente la ruta (Route) de la aplicación, lo que aumenta la intuición en la gestión de rutas.

```tsx
import { Link } from 'expo-router';
import { View, Text, StyleSheet } from 'react-native';

export default function IndexPage() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Página Principal</Text>
      {/* Implementación de navegación declarativa basada en la ruta del archivo */}
      <Link href="/details" style={styles.link}>
        Ir a la página de detalles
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
 * Resultado:
 * Al hacer clic en el enlace, el usuario es redirigido instantáneamente al componente en la ruta app/details.tsx
 */
```

## Desafíos Técnicos: Comunicación en Tiempo Real y Procesamiento de Audio

Durante la implementación de la función principal del servicio de AI VTuber, la comunicación de voz en tiempo real, surgieron dificultades técnicas propias del entorno móvil.

### 1. Mantenimiento de la conexión WebSocket y restricciones de segundo plano
A diferencia de un navegador web, los sistemas operativos móviles limitan las conexiones de red o suspenden procesos cuando la aplicación pasa a segundo plano para ahorrar batería. Esto provocaba desconexiones inesperadas en la conexión WebSocket. Para solucionar esto, monitoreamos el estado de la aplicación (Foreground/Background) y optimizamos la lógica de reconexión (Reconnection Logic) y la configuración de las Background Tasks.

### 2. Gestión de la sesión de audio (Audio Session)
La API `AudioContext` de la web difiere de las políticas de audio en entornos móviles. En móviles, existen requisitos como permitir la salida de audio solo cuando la aplicación está en primer plano o controlar la sesión de audio ante eventos del sistema, como la recepción de una llamada. Utilizando la API de gestión de audio proporcionada por el SDK de Expo, controlamos con precisión la obtención de permisos (Permission) de audio y el modo de reproducción (Playback Mode) según el estado de la aplicación.

## Proceso de Build y Despliegue: EAS (Expo Application Services)

Para mejorar la eficiencia del build y el despliegue de la aplicación, introdujimos EAS (Expo Application Services). El método de build local tradicional presentaba la desventaja de consumir grandes recursos de hardware y requerir mucho tiempo para configurar los entornos de build de Android e iOS por separado.

EAS Build proporciona una infraestructura de build basada en la nube con las siguientes ventajas:
- **Independencia de recursos**: El build se ejecuta en servidores en la nube, independientemente de las especificaciones de la computadora local.
- **Consistencia del entorno**: Al realizarse en el mismo entorno de nube, se evitan problemas de "en mi computadora funciona pero en el servidor no".
- **Automatización del despliegue**: Facilidad para construir un pipeline que conecte el build final con el despliegue en las tiendas.

```bash
# Ejemplo de comandos de build en la nube usando EAS
# Ejecutar build para el simulador de iOS
eas build --profile development --platform ios

# Generar Android App Bundle (AAB) y preparar para despliegue
eas build --profile production --platform android
```

## Conclusión

La combinación de React Native y Expo abstrae eficazmente las complejidades y limitaciones del entorno al desarrollar aplicaciones móviles. La seguridad de tipos mediante TypeScript, la gestión eficiente de la navegación con Expo Router y el sistema de build en la nube con EAS proporcionan un entorno donde los desarrolladores pueden concentrarse en la lógica de negocio y en mejorar la experiencia de usuario (UX). Especialmente al implementar funciones que requieren un control a nivel nativo, como la comunicación en tiempo real, la capacidad de utilizar el SDK de Expo se convierte en un factor clave que determina la productividad del desarrollo.