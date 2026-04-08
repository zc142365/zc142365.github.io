---
title: "Resumen de mis proyectos de GitHub: Portafolio de Open Source"
date: 2026-04-08T15:06:23+09:00
draft: false
tags:
  - GitHub
  - OpenSource
  - Portafolio
  - Python
  - TypeScript
categories:
  - Portafolio
---

# Archivo de proyectos de GitHub: Un registro de desafíos técnicos y resolución de problemas

Un repositorio de GitHub es más que un simple almacén de código; es un registro del proceso de ingeniería realizado para definir y resolver problemas técnicos específicos. En esta publicación, detallo la arquitectura técnica y los detalles de implementación de mis proyectos principales, centrados en la optimización de LLM (Large Language Model), la automatización de infraestructura y el desarrollo de utilidades de sistema.

## 1. AI y LLM: Optimización de modelos y personalización de librerías

El núcleo de mis proyectos recientes se centra en la ejecución de LLM en entornos locales y en la maximización de la eficiencia de la inferencia. Esto va más allá de simplemente llamar a una API, incluyendo procesos de control directo de los pesos del modelo y la modificación de la lógica interna de las librerías.

### Local-LLM-Finetune-Journey: Model Quantization y Fine-tuning
Este proyecto tiene como objetivo construir un pipeline de optimización para ejecutar modelos de codificación de alto rendimiento dentro de recursos de hardware limitados.

*   **Base Model**: Qwen2.5 32B Coder
*   **Optimization Process**:
    1.  **Llamafied**: Transformación de la arquitectura del modelo para que sea compatible con la estructura Llama.
    2.  **QDora (Orpo, Hermes)**: Mejora del rendimiento en dominios específicos mediante Fine-tuning basado en datasets.
    3.  **Quantization**: Aplicación del algoritmo GPTQ (Generalized Post-Training Quantization) para realizar la cuantización con precisión INT4.
*   **Resultado**: Se logró un punto de equilibrio óptimo que reduce la ocupación de VRAM (Video RAM) al disminuir el tamaño de los parámetros del modelo, minimizando al mismo tiempo la pérdida en el rendimiento de la inferencia (Perplexity).

### qwen-image-diffusers-patch: Parche de librería Open Source
Un proyecto para resolver errores de referencia de rutas y cuellos de botella en la lógica de carga que ocurren al usar la librería `diffusers`.

*   **Definición del problema**: En entornos específicos, la lógica de carga de archivos dentro de `pipeline_loading_utils.py` genera excepciones o causa un I/O ineficiente.
*   **Solución**: Se aplicó un parche (Patch) modificando la lógica tras analizar directamente el código fuente de la librería.
*   **Significado**: Se adoptó un enfoque de ingeniería que no trata las librerías externas como cajas negras, sino que resuelve errores de tiempo de ejecución modificando directamente la implementación interna (Implementation).

### yolo-ollama-flet-gui: Interfaz de control de modelos de IA
Para reducir la alta barrera de entrada del entorno CLI (Command Line Interface), implementé una GUI (Graphical User Interface) basada en Python.

*   **Stack**: Python, Flet (framework basado en Flutter)
*   **Core Logic**: Controla el modelo de detección de objetos YOLO (You Only Look Once) y el motor LLM Ollama en el backend, visualizando la ejecución del modelo y la salida de resultados según la entrada del usuario.
*   **Objetivo**: Se centró en mejorar la experiencia de usuario (UX) mediante la abstracción de la complejidad técnica.

## 2. Infrastructure & DevOps: IaC y automatización de gestión

La clave de la gestión de infraestructura es prevenir el error humano (Human Error) y asegurar la reproducibilidad gestionando toda la configuración como código.

### portainer-fork: Optimización del flujo de trabajo mediante la personalización de la UI
Un proyecto de fork para extender las funcionalidades de Portainer, una herramienta de gestión de Docker y Kubernetes.

*   **Stack tecnológico**: TypeScript, Go
*   **Propósito de implementación**: Modifiqué directamente el código fuente para reducir la sobrecarga de la UI existente e implementar un dashboard y flujos de trabajo optimizados para entornos operativos específicos.
*   **Efecto de aprendizaje**: Desarrollé la capacidad de analizar la arquitectura de proyectos Open Source y realizar contribuciones (Contribution) a bases de código a gran escala.

### IaC y optimización de contenedores (CF_Service_Infra & CM_ott_Dockerfile)
Proyectos para aumentar la automatización de la construcción de infraestructura y la eficiencia del despliegue.

*   **AWS CloudFormation**: Mantuve la consistencia de la infraestructura definiendo y construyendo la infraestructura de la nube privada de forma declarativa (Declarative).
*   **Dockerfile Optimization**: Al escribir el Dockerfile para el despliegue de aplicaciones Spring Boot, apliqué Multi-stage Build para reducir el tamaño de la imagen final y fortalecer la seguridad.

### Easy-GPU-PV-KoreanGuide: Automatización de la configuración del sistema
Automaticé el complejo proceso de configuración de GPU Paravirtualization (GPU-PV) en entornos Windows Hyper-V.

*   **Método de implementación**: Escribí scripts de PowerShell para permitir que los complejos procesos de registro y configuración se realicen con un solo comando.
*   **Valor**: Mejoré la accesibilidad de la documentación técnica y reduje el tiempo de configuración al minimizar las tareas manuales durante el proceso.

## 3. Automation & Utilities: Codificación de tareas repetitivas

Me enfoqué en aumentar la productividad automatizando las tareas repetitivas que surgen durante los procesos de desarrollo y operaciones.

| Nombre del proyecto | Stack tecnológico | Funciones principales y detalles de implementación |
| :--- | :--- | :--- |
| `product_url_crawler` | Python, Selenium | Recolección y extracción de datos de URL mediante la automatización del navegador web |
| `keyboard_mouse_listener` | Python, pynput | Implementación de un listener de sistema que detecta eventos de entrada a nivel de OS |
| `SimpleVirtualBackground` | Python, Electron, UnityCaptureFilter | Aplicación de escritorio que captura frames de webcam virtuales para procesar fondos de video en tiempo real |

## Conclusión: Un registro para una ingeniería sostenible

Gestionar repositorios de GitHub es más que simplemente subir código; implica actividades estratégicas desde tres perspectivas:

1.  **Documentation (Documentación)**: Registra las razones de las decisiones pasadas para prevenir la deuda técnica y aumentar la mantenibilidad.
2.  **Contribution (Contribución)**: Reduce los costos de resolución de problemas de la comunidad compartiendo problemas resueltos como Open Source.
3.  **Growth (Crecimiento)**: Obliga a mantener la calidad del código mediante su publicación y cultiva las habilidades de comunicación técnica a través de la redacción sistemática de README.

Este archivo servirá como base para los futuros desafíos técnicos y se expandirá mediante actualizaciones continuas.