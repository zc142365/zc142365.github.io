---
title: "Implementando utterances: un sistema de comentarios basado en GitHub Issues para mi blog"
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

## Implementando el sistema de comentarios utterances en un blog de Hugo

Cuando gestionas un blog con Hugo, llega un momento en el que sientes una cierta carencia. Después de escribir un artículo, te surge la duda: "¿Estará esto bien?" o "¿Qué pensarán los demás?". Al no tener una función de comentarios, el blog se siente más como un diario personal donde hablas solo. Sin embargo, al querer añadir comentarios, no quería comprometer la "ligereza", que es la mayor ventaja de un Static Site Generator (SSG).

Mi búsqueda de un sistema de comentarios me llevó a reflexionar profundamente. Lo primero que me vino a la mente fue Disqus. Es muy famoso y tiene muchas funciones, pero me molestaba un poco que apareciera publicidad en el blog y, sobre todo, me dio la impresión de que era demasiado pesado. Lo siguiente que exploré fue giscus. Funciona basado en GitHub Discussions y es una alternativa bastante buena. Pero yo buscaba algo más simple e intuitivo.

Al final, mi elección fue utterances. Las razones son bastante claras:

Primero, funciona basado en GitHub Issues. Me resultó muy atractivo el hecho de que no necesita construir una base de datos separada, sino que utiliza los Issues de mi repositorio como almacén de comentarios.
Segundo, es open source y completamente gratuito.
Tercero, es realmente ligero. Encaja perfectamente con la filosofía de mi blog: "lo más ligero y rápido posible".

El proceso de instalación fue más sencillo de lo que pensaba. Primero, hay que instalar la GitHub App, y la clave en este proceso es otorgar los permisos necesarios para acceder a mi repositorio. Una vez instalada la App, solo hay que modificar el archivo de configuración de mi tema de Hugo, `params.yml` (o el archivo `config`, dependiendo de cómo esté estructurado el tema).

Hay algunos valores que hay que revisar con cuidado al configurar:

- `repo`: Debes escribir tu nombre de usuario de GitHub y el nombre del repositorio. (Ej: `username/repo-name`)
- `issue-term`: Es la palabra clave que identifica el issue al crear un comentario. Normalmente se usa `-` o una palabra específica.
- `theme`: Define el tema de la caja de comentarios.

Aquí hay una función que me encantó: la transición automática al modo oscuro. Si lo configuras como `theme: auto`, la caja de comentarios cambiará automáticamente a claro u oscuro según la configuración del navegador del usuario o el tema del sitio. Implementar esto manualmente habría sido bastante tedioso, pero resolverlo con una sola opción es muy cómodo.

Otro punto que me preocupaba, ya que mi blog apunta a ser multilingüe, era el siguiente: si tengo artículos en coreano e inglés mezclados, ¿no se mezclarían también los comentarios? Sin embargo, al comprobarlo, descubrí que utterances separa los comentarios de forma limpia por idioma o por post, ya que identifica los issues basándose en la ruta de la URL. Creo que es una ventaja enorme para quienes gestionan blogs multilingües.

Por último, debido a la naturaleza de un blog de desarrollo, se requiere iniciar sesión para comentar, y me gustó mucho que se pueda hacer directamente con una cuenta de GitHub. Dado que la mayoría de mis lectores serán desarrolladores, creo que es una gran ventaja poder comunicarse directamente a través de GitHub sin necesidad de un registro adicional.

Para la implementación real, el ejemplo de código se configura siguiendo la documentación oficial de la siguiente manera:

```html
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"
        issue-term="pathname"
        redirect-to="https://username.github.io"
        theme="auto"
        mappings="pathname"
        action="allow-anonymous"
        reactions-enabled="true"
        emit-metadata="false"
        input-position="bottom">
</script>
```

Tras completar la configuración y reconstruir el blog para verificarlo, la caja de comentarios apareció de forma muy limpia. Ahora ya puedo esperar el feedback que alguien pueda dejar en mis artículos. Creo que elegir la ligereza de utterances en lugar de un servicio pesado fue una excelente decisión. Si estás gestionando un blog con Hugo y te preocupan las funciones de comentarios, te recomiendo que no lo dudes y pruebes utterances.