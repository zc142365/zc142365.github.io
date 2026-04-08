---
title: "Implementación de enrutamiento automático basado en el idioma del navegador en GitHub Pages"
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

## Introducción

Para optimizar la experiencia del usuario (User Experience, UX) al operar un sitio multilingüe (Multilingual Site), es esencial contar con una función de redirección (Redirection) automática hacia la ruta que coincida con la configuración de idioma del visitante. En este artículo, describiremos un método técnico para implementar el enrutamiento automático basado en el client-side utilizando JavaScript y APIs del navegador en entornos de hosting estático (Static Hosting) como GitHub Pages, donde no es posible modificar la lógica del lado del servidor.

## Limitaciones en entornos de hosting estático

En entornos de servidores web comunes (Nginx, Node.js, etc.), se puede analizar el valor de `Accept-Language` en el HTTP Request Header para realizar una redirección inmediata desde el lado del servidor. Sin embargo, GitHub Pages es un servicio de hosting que utiliza el método de generación de sitios estáticos (Static Site Generation, SSG), por lo que no es un entorno donde se pueda controlar el comportamiento del lado del servidor.

Por lo tanto, en lugar de una redirección del lado del servidor, se debe adoptar un enfoque de enrutamiento del lado del cliente (client-side routing), donde el script cargado en el navegador detecta el entorno del cliente y cambia la ruta.

## Mecanismo de implementación clave

Para resolver los problemas de redirección infinita (Infinite Redirection) y la posible ignorancia de la intención del usuario que pueden surgir al implementar el enrutamiento automático, utilizaremos las siguientes tres estrategias.

### 1. Detección del idioma del navegador
Utilizamos la API `navigator.language` para identificar el idioma configurado en el navegador del usuario. Dado que este valor contiene códigos de idioma según el estándar ISO 639-1, lo analizamos (parse) y lo comparamos con la lista de idiomas compatibles.

### 2. Gestión del estado de la sesión
Para evitar que ocurra una redirección automática nuevamente cuando el usuario cambia el idioma manualmente, utilizamos `sessionStorage`. Una vez que la redirección se realiza con éxito, se registra un flag específico en el sessionStorage, controlando que el script no se ejecute de nuevo mientras la sesión se mantenga activa.

### 3. Optimización del alcance de ejecución
Si el script se ejecutara en todas las páginas, se producirían cálculos innecesarios. Por ello, utilizamos la variable `.IsHome` del motor de plantillas Hugo para limitar la ejecución del script únicamente cuando se accede a la ruta raíz (`/`).

## Implementación detallada

La lista de idiomas compatibles es de un total de 8: `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar`. A continuación se muestra el código JavaScript para implementarlo.

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. 세션 스토리지 내 리디렉션 수행 여부 확인
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. 지원 가능한 언어 코드 목록 (ISO 639-1 기반)
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. navigator.language를 통한 브라우저 언어 정보 추출
    // 예: 'ko-KR' 또는 'en-US' -> 'ko' 또는 'en' 추출
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0];

    // 4. 지원 언어 포함 여부 검증 및 리디렉션 수행
    if (supportedLanguages.includes(shortLang)) {
      // 해당 언어 경로로 이동 (예: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. 현재 세션 동안 리디렉션 재실행 방지를 위한 플래그 저장
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

**Ejemplo de entrada/salida (I/O Example):**

| Categoría | Valor de datos | Notas |
| :--- | :--- | :--- |
| **Input (navigator.language)** | `"ja-JP"` | Idioma configurado en el navegador |
| **Input (sessionStorage)** | `null` | Sin historial de redirección |
| **Action** | `window.location.pathname = '/ja/'` | Ejecución de cambio de ruta |
| **Output (sessionStorage)** | `"languageRedirected": "true"` | Registro de estado completado |

## Rendimiento y consideraciones

### Aspecto de rendimiento
Dado que el script se ejecuta de forma única solo en la página de inicio, el impacto en el rendimiento de la carga de la página (Page Load Performance) es mínimo. En particular, hemos evitado la creación innecesaria de elementos DOM (Document Object Model) utilizando las plantillas condicionales de Hugo.

### Aspecto de UX
La redirección automática es un medio auxiliar para la comodidad del usuario. Para prever casos como el uso de una VPN o situaciones donde la configuración del navegador no coincide con el idioma preferido real, es imprescindible colocar un menú de selección de idioma (Language Switcher) explícito en el Header o en la Sidebar del sitio. La clave es diseñar el sistema de modo que la redirección automática no vulnere la libertad de elección del usuario.