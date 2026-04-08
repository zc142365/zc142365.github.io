---
title: "Cómo implementar redireccionamiento automático basado en el idioma del navegador en GitHub Pages"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - JavaScript
  - i18n
  - GitHub Pages
  - Geo-routing
  - Hugo
categories:
  - Web
---

## Implementar redireccionamiento automático basado en el idioma del navegador en sitios multilingües de GitHub Pages

Al gestionar un blog multilingüe, siempre surge una pregunta constante: "¿Cómo puedo mostrar el contenido en el idioma más conveniente para el usuario nada más entrar al sitio?".

Mi sitio es un sitio estático construido con Hugo y desplegado en GitHub Pages. Si un usuario que habla japonés accede a la raíz de mi sitio (`example.com/`) y, de repente, se encuentra con una página en coreano, la experiencia de usuario (UX) se ve afectada negativamente, sin importar lo bueno que sea el contenido. Como no podemos obligar a todos los usuarios a buscar un menú de selección de idioma, decidí implementar una función que lea la configuración del navegador y los redirija automáticamente a la ruta correspondiente (`/ja/`, etc.).

### Un entorno donde el redireccionamiento del lado del servidor es imposible

Normalmente, la forma estándar de hacer esto es mediante la configuración de Nginx o un entorno de servidor como Node.js, leyendo el encabezado `Accept-Language` de la solicitud. Sin embargo, GitHub Pages es, literalmente, un servicio de hosting "estático". Esto significa que no es un entorno donde podamos manipular la lógica del servidor a nuestro antojo.

Al final, mi única opción fue **procesarlo con JavaScript en el lado del cliente (navegador)**. Básicamente, hice que el navegador realizara la tarea que normalmente haría el servidor.

### La estrategia clave: `navigator.language` y `sessionStorage`

Como se puede ver en la documentación de MDN, es muy fácil saber qué idioma utiliza el navegador mediante la API `navigator.language`. Solo tengo que leer este valor y compararlo con mi lista de idiomas soportados.

Pero aquí hay un punto importante. Si simplemente detectamos el idioma y redirigimos, podemos caer en problemas de "redireccionamiento infinito" o "redireccionamiento forzado" cuando el usuario intente cambiar el idioma manualmente. Por ejemplo, si un usuario coreano quiere leer contenido en inglés y cambia a la página en inglés, pero cada vez que la página carga es enviado de vuelta al coreano, resultará frustrante.

Por eso decidí utilizar `sessionStorage`. La idea es dejar una marca que diga: "Ya hemos realizado el redireccionamiento basado en el idioma durante esta sesión". De esta manera, el redireccionamiento automático solo funcionará una vez, hasta que el usuario cierre la pestaña del navegador.

### Proceso de implementación

Soporto un total de 8 idiomas: `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar`. Creé una tabla de mapeo para estos idiomas y diseñé la lógica para que solo se ejecute si el código de idioma del navegador coincide con uno de ellos.

Además, este script no necesita ejecutarse en todo el sitio. Solo debe ejecutarse cuando se accede a la página raíz (home). Como utilizo plantillas de Hugo, puedo manejar esto de forma muy limpia utilizando la variable integrada `.IsHome`. De este modo, cuando el usuario acceda a otras páginas de idioma (por ejemplo, `/en/about/`), el script innecesario no se ejecutará, lo cual es beneficioso para el rendimiento.

El código aplicado es el siguiente:

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. Verificar en sessionStorage si ya se realizó el redireccionamiento
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. Mapeo de la lista de idiomas soportados
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. Detección del idioma del navegador (MDN: navigator.language)
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0]; // 'ko-KR' -> 'ko'

    // 4. Verificar si es un idioma soportado y redirigir
    if (supportedLanguages.includes(shortLang)) {
      // Ir a la ruta del idioma (ej: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. Registrar para no redirigir de nuevo en esta sesión
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

### Reflexiones tras la implementación

Después de implementarlo y realizar las pruebas, los resultados fueron bastante satisfactorios. Al acceder con la configuración de idioma del navegador en inglés, pude ver cómo me redirigía inmediatamente a `/en/`. Lo que más me gustó fue que, gracias a `sessionStorage`, si volvía a la página de inicio desde la página en inglés, no se repetía el redireccionamiento innecesariamente.

Por supuesto, no es perfecto. Para usuarios que usan VPN o cuya preferencia real difiere de la configuración de idioma del navegador, puede seguir siendo incómodo. Por eso, creo que al implementar esta función, es imprescindible colocar un **"Menú de selección manual de idioma (Language Switcher)"** de forma clara en la barra lateral o en el encabezado. El redireccionamiento automático debe ser un "ayudante", no una "imposición".

A pesar de las limitaciones de un sitio estático, fue una experiencia enriquecedora que me permitió profundizar en el uso de las APIs del navegador y del almacenamiento de sesión. Espero que este artículo sea de ayuda para otros desarrolladores que deseen gestionar sitios multilingües con GitHub Pages.