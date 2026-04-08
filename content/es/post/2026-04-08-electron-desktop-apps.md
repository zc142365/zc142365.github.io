---
title: "Creación de aplicaciones de escritorio multiplataforma con Electron"
date: 2026-04-08T14:40:36+09:00
draft: false
tags:
  - Electron
  - TypeScript
  - React
  - Desktop
  - Vite
categories:
  - Desktop
---

## Resumen

A medida que el desarrollo de aplicaciones de escritorio (Desktop Application) utilizando tecnologías web se vuelve más común, la eficiencia de un stack de desarrollo que combina Electron, Vite, React y TypeScript está cobrando mayor relevancia. En el pasado, la complejidad derivada de la configuración de Webpack y el proceso de separación de procesos al establecer un entorno de Electron era un factor que obstaculizaba la productividad. Sin embargo, con la introducción de `electron-vite`, es posible aprovechar las funciones de HMR (Hot Module Replacement) de Vite de la misma manera en un entorno de Electron, lo que permite reducir el tiempo de configuración del entorno de desarrollo y asegurar una estructura que permita concentrarse en la escritura de código.

## Arquitectura y entorno de desarrollo

Electron funciona basado en una arquitectura de procesos múltiples (Multi-process Architecture). Se divide claramente en un proceso principal (Main Process), que controla los permisos del sistema y accede a las API a nivel de OS, y un proceso de renderizado (Renderer Process), que se encarga de renderizar la interfaz de usuario (UI).

En este proyecto, la arquitectura se ha configurado utilizando el siguiente stack tecnológico:

* **Frontend Framework**: React
* **Language**: TypeScript (para mantener la integridad de los datos entre procesos mediante la seguridad de tipos)
* **Build Tool**: `electron-vite` (soporte para compilación rápida y HMR basado en Vite)
* **UI Library**: Chakra UI (soporte para layouts responsivos y Dark Mode basado en temas del sistema)

Especialmente para implementar una interfaz sofisticada, típica de las aplicaciones de escritorio, hemos aplicado el estricto chequeo de tipos de TypeScript. Esto juega un papel fundamental para prevenir problemas de inconsistencia de tipos que pueden ocurrir al intercambiar datos entre el proceso principal y el proceso de renderizado, reduciendo así los costes de depuración.

## Implementación clave: Comunicación entre procesos (IPC)

Para mantener la seguridad y el rendimiento de una aplicación Electron, la comunicación entre el proceso principal y el proceso de renderizado debe diseñarse de forma segura. Por seguridad, se recomienda no exponer directamente las API de Node.js al proceso de renderizado, sino utilizar un script `preload.js` y `contextBridge`.

La implementación de la comunicación asíncrona utilizando `ipcMain.handle` e `ipcRenderer.invoke` es la siguiente:

```typescript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

/**
 * Registra un manejador que recibe solicitudes del proceso de renderizado y devuelve la versión de Electron.
 */
ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

/**
 * Utiliza contextBridge para exponer de forma segura una API aislada 
 * en el objeto window del proceso de renderizado.
 */
contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
/**
 * Llama a la API expuesta para recibir datos de forma asíncrona.
 */
const fetchVersion = async () => {
  try {
    const version = await window.electronAPI.getVersion()
    console.log(`Electron Version: ${version}`) 
    // Expected Output: "Electron Version: 25.0.0" (Varía según la versión)
  } catch (error) {
    console.error('Failed to fetch version:', error)
  }
}

fetchVersion()
```

A través de esta estructura, es posible intercambiar datos de forma segura y asíncrona (Asynchronous) sin exponer directamente los permisos del sistema del proceso principal al proceso de renderizado.

## Diseño de escalabilidad: Integración de múltiples proveedores de LLM

Al desarrollar aplicaciones basadas en IA como `bolt.diy` y `Open-LLM-VTuber`, se requiere un diseño que soporte diversos proveedores de LLM (Large Language Model). Para dar cabida a más de 19 proveedores diferentes, como OpenAI, Anthropic y Google Gemini, hemos diseñado una capa de abstracción basada en interfaces (Interface).

Aunque cada proveedor tiene una especificación (Specification) de API diferente, al implementarlos heredando una interfaz común, hemos obtenido las siguientes ventajas:

1. **Desacoplamiento (Loose Coupling)**: Se separa la lógica de la UI de la lógica de llamada a cada API individual, aumentando la mantenibilidad.
2. **Escalabilidad (Scalability)**: Incluso si se añade un nuevo proveedor, solo es necesario añadir la implementación de la interfaz sin necesidad de modificar la lógica de negocio o los componentes de la UI existentes.
3. **Consistencia (Consistency)**: Dado que todos los proveedores tienen la misma firma de método, la predictibilidad en el punto de llamada aumenta.

## Compilación y despliegue

Una vez completado el desarrollo de la aplicación, se lleva a cabo un proceso de compilación multiplataforma (Cross-platform) que soporta Windows, macOS y Linux. Utilizamos `electron-builder` para generar archivos ejecutables (Executable) para cada sistema operativo, y hemos automatizado el proceso de empaquetado para despliegue mediante el pipeline de compilación organizado de `electron-vite`.

Es necesario optimizar la configuración considerando las diferencias entre sistemas operativos, como la configuración de la barra de menús (Menu Bar), el método de control de ventanas (Window Control) y el comportamiento del área de notificación (System Tray), permitiendo así ofrecer una experiencia de usuario optimizada para cada plataforma.

## Conclusión

La combinación de Electron, Vite, React y TypeScript ofrece una alta productividad, rendimiento y una excelente escalabilidad para el desarrollo de aplicaciones de escritorio. En particular, la optimización del entorno de desarrollo mediante `electron-vite` y el diseño basado en interfaces actúan como elementos clave para construir aplicaciones multiplataforma con funcionalidades complejas.