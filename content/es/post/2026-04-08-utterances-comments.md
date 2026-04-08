---
title: "Implementación de utterances: un sistema de comentarios para blogs basado en GitHub Issues"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - utterances
  - GitHub
  - Comments
  - Blog
  - Hugo
categories:
  - Web
---

## Introducción

Al gestionar un blog utilizando un Static Site Generator (SSG), la implementación de un Comment System para la interacción con los lectores es un desafío importante. Al construir una Database propia o integrar servicios externos, se debe elegir una solución que permita una gestión de datos eficiente minimizando la degradación del Performance del sitio.

En este artículo, describiremos la arquitectura, el método de implementación y las principales opciones de configuración de **utterances**, un sistema de comentarios de código abierto que utiliza GitHub Issues como repositorio de datos.

## Antecedentes y comparación de la selección del sistema de comentarios

Tras analizar y comparar los servicios de comentarios comerciales existentes con las alternativas de código abierto, seleccionamos utterances basándonos en los siguientes criterios técnicos:

1.  **Disqus**: Es el más conocido, pero puede afectar el Initial Load Time debido a la inclusión de Advertisement y la carga de scripts pesados.
2.  **giscus**: Funciona utilizando la GitHub Discussions API y tiene mayor escalabilidad que utterances, pero su proceso de configuración puede ser relativamente complejo.
3.  **utterances**: Funciona basado en GitHub Issues y utiliza la infraestructura de GitHub directamente sin necesidad de una infraestructura de servidor adicional. Esta es la opción más optimizada para mantener el valor central de un SSG: ser 'Lightweight'.

| Elemento de comparación | Disqus | giscus | utterances |
| :--- | :--- | :--- | :--- |
| **Repositorio de datos** | Base de datos propia | GitHub Discussions | GitHub Issues |
| **Presencia de anuncios** | Sí (en la versión gratuita) | No | No |
| **Consumo de recursos** | Alto | Medio | Bajo |
| **Método de autenticación** | Cuenta propia / Social login | Login con GitHub | Login con GitHub |

## Arquitectura y principio de funcionamiento

utterances funciona mediante un script del lado del cliente que utiliza la REST API de GitHub. 

1.  **Almacenamiento de datos**: Los comentarios escritos por los usuarios se crean y almacenan como Issues en el GitHub Repository especificado.
2.  **Mecanismo de identificación**: Se identifica un Issue único basado en el Pathname de la URL de cada post. Esto permite crear un espacio de comentarios independiente para cada post.
3.  **Proceso de autenticación**: El usuario escribe un comentario tras pasar por la autenticación OAuth mediante su cuenta de GitHub. Esto ofrece la ventaja de omitir procesos de registro adicionales en entornos de blogs centrados en desarrolladores.

## Implementación principal y métodos de configuración

### 1. Instalación de la GitHub App y configuración de permisos
Primero, se debe instalar la GitHub App para otorgar Access Permission al repositorio correspondiente. En este proceso, es imprescindible incluir permisos de lectura y escritura para `Issues`.

### 2. Inserción del script del cliente
Inserte el siguiente script en la ubicación donde desee mostrar los comentarios dentro del archivo de layout de su tema de Hugo (por ejemplo, `layouts/_default/single.html`).

```html
<!-- Configuración del script del sistema de comentarios utterances -->
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"       <!-- nombre-de-usuario/nombre-del-repo -->
        issue-term="pathname"           <!-- Criterio de identificación de issue (usa el pathname de la URL) -->
        redirect-to="https://username.github.io" <!-- URL de redirección -->
        theme="auto"                    <!-- Configuración de tema (auto: sincronizado con la configuración del sistema) -->
        mappings="pathname"             <!-- Método de mapeo -->
        action="allow-anonymous"        <!-- Permitir comentarios anónimos -->
        reactions-enabled="true"        <!-- Habilitar reacciones con emojis -->
        emit-metadata="false"           <!-- Enviar metadatos -->
        input-position="bottom">        <!-- Posición del cuadro de entrada (top/bottom) -->
</script>
```

### Descripción detallada de los parámetros principales

*   **`issue-term` & `mappings`**: Si se configura como `pathname`, el issue se empareja basándose en la ruta de la URL de la página actual. Esto proporciona el efecto de separar los datos de los comentarios sin confusión, incluso en entornos de Multilingual Blog donde las rutas varían por idioma.
*   **`theme`**: Al usar la opción `auto`, detecta la media query `prefers-color-scheme` del navegador para alternar automáticamente entre Dark Mode y Light Mode.
*   **`repo`**: Especifica el repositorio de destino donde se almacenarán los comentarios.

## Rendimiento y resultados

Tras completar la configuración y realizar el Build y Deployment, se confirmaron las siguientes ventajas técnicas:

1.  **Optimización de recursos**: La degradación del rendimiento debido a la carga de librerías externas es mínima, manteniendo resultados positivos en las métricas de Lighthouse.
2.  **Integridad de datos**: Se confirmó que no hay interferencia de datos de comentarios entre posts gracias al método de mapeo basado en la URL.
3.  **Experiencia de Usuario (UX)**: Proporciona un entorno de Feedback inmediato para usuarios desarrolladores que ya poseen una cuenta de GitHub, sin necesidad de procesos de autenticación adicionales.

## Conclusión

Basado en GitHub Issues, utterances es la solución óptima para implementar una potente función de comentarios manteniendo la ligereza de un sitio estático. Especialmente, la eficiencia operativa es muy alta ya que no genera costes de gestión de una Database adicional y todos los datos se gestionan dentro del ecosistema de GitHub. Se recomienda como una herramienta de interacción estable y ligera para administradores de blogs basados en SSG, incluyendo Hugo.