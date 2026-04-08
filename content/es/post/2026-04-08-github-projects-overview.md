---
title: "Resumen de mis proyectos en GitHub: Mi portafolio de Open Source"
date: 2026-04-08T15:06:23+09:00
draft: false
tags:
  - GitHub
  - OpenSource
  - Portfolio
  - Python
  - TypeScript
categories:
  - Portfolio
---

# Reflexionando sobre mi historial de GitHub: Huellas de errores y desafíos

A veces, al mirar mi cuadrícula de contribuciones en GitHub, experimento una mezcla de emociones. Para algunos, puede ser solo un conjunto de puntos verdes, pero para mí es como un diario que registra con qué tecnología pasé la noche en vela y cuántas veces luché para resolver un problema específico.

Hoy quiero repasar los proyectos que tengo en mi GitHub, explicar por qué creé cada uno de ellos y documentar lo que aprendí en el proceso.

---

## 1. AI y LLM: El viaje de hacer mío un modelo

Recientemente, el 80% de mi interés se ha centrado en la IA, y específicamente en los LLM (Large Language Models). Más allá de simplemente consumir una API, he encontrado una gran satisfacción en el proceso de manipular y optimizar los modelos directamente.

### Local-LLM-Finetune-Journey
Este proyecto es la esencia de mi aprendizaje en IA. No se trató simplemente de "ejecutar un modelo", sino que nació de la pregunta: **"¿Cómo puedo ejecutar mi propio modelo de codificación de manera eficiente en mi entorno local?"**.

Basándome en el modelo Qwen2.5 32B Coder, documenté el proceso de Llamafied y la aplicación de QDora (Orpo, Hermes) para el fine-tuning. Al final, realicé incluso una cuantización GPTQ INT4, lo que me permitió experimentar ese delicado equilibrio entre el rendimiento del modelo y su tamaño de archivo. Fue un proyecto donde comprendí profundamente la importancia de la "optimización": no basta con que el modelo sea inteligente, debe funcionar en mi hardware sin trabarse.

### qwen-image-diffusers-patch
Al estudiar LLM, a veces te topas con las limitaciones de las propias librerías. Mientras usaba el paquete `diffusers`, encontré un cuello de botella en la lógica de carga y en ciertas rutas específicas; no podía simplemente sentarme a esperar una actualización de la librería. Así que decidí buscar archivos como `pipeline_loading_utils.py` y aplicar un parche directamente.

Esta experiencia me hizo darme cuenta de que "una librería no es una caja negra, sino un conjunto de código que puedo abrir y modificar cuando quiera". Subí este parche a GitHub con la esperanza de que mi solución ayude a otros que estén pasando por el mismo dolor de cabeza.

### yolo-ollama-flet-gui
Los modelos de IA son potentes, pero escribir comandos en la terminal puede ser una barrera para usuarios comunes o colegas con los que colaboro. Por ello, utilicé la librería `Flet` de Python para crear una GUI que permite controlar YOLO y Ollama. Fue una experiencia de poner en práctica la "humanización de la tecnología mediante la UX (User Experience)".

---

## 2. Infraestructura y DevOps: Automatización y personalización del manejo

Cuando trato con infraestructura, la clave es: "¿Cómo puedo gestionarlo de forma cómoda y sin errores?".

### portainer-fork: ¿Por qué hice un Fork?
Este proyecto refleja mi filosofía de gestión de infraestructura. Portainer, la interfaz para gestionar Docker y Kubernetes, es una herramienta excelente. Sin embargo, al usarla, sentí la necesidad de personalizarla para ciertos entornos específicos.

Sentí la frustración de pensar: "La interfaz actual es demasiado pesada" o "Me gustaría tener una función que me muestre mi flujo de trabajo habitual de un vistazo". En lugar de solo usarla, decidí hacer un Fork para personalizar la UI utilizando TypeScript y Go. Modificar un proyecto de Open Source para adaptarlo a mis necesidades fue de gran ayuda para comprender profundamente el ecosistema existente.

### CF_Service_Infra & CM_ott_Dockerfile
No puedo dejar de mencionar la importancia de IaC (Infrastructure as Code). Al trabajar en proyectos para construir infraestructura de nube privada mediante `AWS CloudFormation`, comprendí lo peligroso que es hacer clics manualmente en la consola.

Además, al escribir mis propios `Dockerfile` para desplegar proyectos de Spring Boot, senté las bases para la creación de imágenes de contenedor ligeras y pipelines de despliegue automatizado. Me di cuenta de que la infraestructura no es algo que se construye una vez y ya está, sino que es como un "organismo vivo" que debe gestionarse y automatizarse continuamente.

### Easy-GPU-PV-KoreanGuide
Este es un proyecto un poco inusual. Configurar GPU Paravirtualization (GPU-PV) en un entorno Windows Hyper-V es realmente complicado. Al intentar buscar información, solo encontraba documentos en inglés, así que preparé una guía junto con scripts de PowerShell para los usuarios coreanos. Sentí que, además de las soluciones técnicas, aumentar la "accesibilidad de la información" es un rol crucial para un desarrollador.

---

## 3. Automatización y Utilidades: El hábito de no tolerar la incomodidad

Al desarrollar, siempre llegan esos momentos de: "Ah, qué pereza tener que hacer esto cada vez". Yo no dejo pasar esos momentos; los convierto en código.

- **product_url_crawler**: Como me resultaba molesto entrar en cada sitio para copiar la URL, creé un crawler con Selenium. Es una automatización simple, pero la diferencia en la eficiencia de la recolección de datos es enorme.
- **keyboard_mouse_listener**: Utilicé `pynput` de Python para crear un listener que detecta eventos del sistema. Al controlar las entradas a nivel de OS, pude probar un poco el sabor de la programación de sistemas.
- **SimpleVirtualBackground**: Un proyecto que mezcla Python y Electron. Utilicé UnityCaptureFilter para crear una webcam virtual y logré implementar la función de cambiar el fondo modificando los frames de video en tiempo real. Fue un intento interesante de combinar Computer Vision con el desarrollo de aplicaciones de escritorio.

---

## ¿Por qué subo código a GitHub? (Open Source & Documentation)

Si miras mis proyectos, verás que muchos no están "terminados" o son perfectos. Hay repositorios de prueba como `bun_test_web`, creados solo para estudiar un nuevo runtime, o repositorios de registro como `V_lang_learn` para documentar el aprendizaje de un nuevo lenguaje.

A pesar de esto, subo todo a GitHub por tres razones:

1.  **Documentación (Documentation):** Para poder revisar más tarde qué problemas intentaba resolver. Muchas veces no recuerdo por qué escribí el código de cierta manera hace seis meses.
2.  **Contribución (Contribution):** Mis errores y tropiezos (como en `qwen-image-diffues-patch`) pueden ser el atajo para otra persona. Creo que el espíritu Open Source no es algo grandioso, sino que empieza por compartir pequeños consejos que resolvieron un problema.
3.  **Crecimiento (Growth):** Hacer público el código significa que alguien lo está viendo, lo que me obliga naturalmente a escribir un código más limpio y un README más estructurado.

## Conclusión

Mi GitHub sigue creciendo. Algunos días lucho con modelos de IA y otros sufro con la configuración de infraestructura, pero tengo la certeza de que todo ese proceso me convierte en un mejor desarrollador.

En el futuro, seguiré sin dejar de hacer la pregunta "¿Por qué?", resolveré las incomodidades mediante código y documentaré constantemente ese proceso. ¿Con qué proyecto llenaré mi cuadrícula la próxima vez? Ya tengo ganas de saberlo.