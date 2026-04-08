---
title: "Cómo construir un blog multilingüe de 8 idiomas con Hugo"
date: 2026-04-08T14:38:27+09:00
draft: false
tags:
  - Hugo
  - i18n
  - Blog
  - Go
  - Multilingual
categories:
  - Web
---

## Resumen

Tras analizar el tráfico global y observar la entrada de usuarios de diversos países, se hizo necesario construir un entorno con soporte Multilingual que fuera más allá de un blog basado en un solo idioma. En este post, describo el proceso técnico de construcción de un blog multilingüe que soporta un total de 8 idiomas (coreano, inglés, japonés, chino, francés, español, ruso y árabe) utilizando Hugo, un Static Site Generator (SSG).

## Diseño de la estructura de contenido multilingüe

Existen principalmente dos formas de implementar la multilingüidad en Hugo. La primera consiste en añadir un Language Code como sufijo al nombre del archivo, y la segunda en separar el Content Directory para cada idioma. A medida que el volumen de contenido aumenta, la complejidad de la gestión basada en nombres de archivos crece exponencialmente; por ello, en este proyecto adopté una estructura que opera el `contentDir` de forma independiente para cada idioma.

La configuración específica se realiza en la sección `[languages]` del archivo `hugo.toml`, especificando el `contentDir` y el `weight` para cada idioma.

```toml
# Ejemplo de configuración de hugo.toml
[languages]
  [languages.en]
    languageName = 'English'
    contentDir = 'content/en'
    weight = 1
  [languages.ko]
    languageName = '한국어'
    contentDir = 'content/ko'
    weight = 2
```

Mediante esta configuración, al separar físicamente los directorios por idioma como `content/en`, `content/ko`, etc., minimicé las interferencias al modificar o gestionar contenido de un idioma específico y aseguré la claridad de la estructura de directorios.

## Internacionalización de la UI utilizando i18n

Además del cuerpo del contenido, es esencial el tratamiento multilingüe de los elementos de la User Interface (UI), como 'Read More' o 'Search'. Dado que el hardcoding reduciría la eficiencia del mantenimiento, utilicé la función de Internationalization (i18n) de Hugo. Este método consiste en gestionar los mensajes de la UI creando archivos `.toml` por idioma dentro del directorio `i18n`.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

Dentro de los archivos de plantilla, se llama a la función de Hugo de la siguiente manera para renderizar dinámicamente la cadena correspondiente al idioma activo.

```html
<!-- templates/partials/read-more.html -->
<!-- Imprime la cadena traducida automáticamente según la configuración del idioma actual -->
<a href="{{ .RelPermalink }}">{{ i18n "read_more" }}</a>

<!-- Ejemplo de salida (KO) -->
<a href="/posts/example/">더 읽기</a>

<!-- Ejemplo de salida (EN) -->
<a href="/posts/example/">Read More</a>
```

## Construcción de un pipeline de traducción automática basado en LLM

Traducir manualmente una vasta cantidad de contenido en 8 idiomas es ineficiente, por lo que construí un pipeline de traducción automática utilizando un Large Language Model (LLM) ejecutado en un entorno local. 

El proceso de funcionamiento del pipeline es el siguiente:
1. Cargar los archivos Markdown existentes mediante un script de Python.
2. Enviar el texto cargado a la API del LLM local. En este paso, se envía un Prompt diseñado meticulosamente para evitar que la terminología técnica del blog se distorsione.
3. Recibir el resultado traducido y guardarlo como un nuevo archivo Markdown dentro del `contentDir` especificado para cada idioma.

Con este proceso, reduje el tiempo de creación de contenido y mantuve la consistencia de los términos técnicos mediante prompt engineering.

## Soporte para layouts RTL (Right-to-Left)

Idiomas como el árabe (ar) utilizan el método RTL (Right-to-Left), donde el texto fluye de derecha a izquierda. Esto significa que, más allá de una simple traducción de texto, es necesario invertir todo el layout de la página web. 

Para resolver esto, implementé una lógica que inserta dinámicamente el atributo `dir` en la etiqueta HTML `<html>`, indicando la dirección del idioma actual.

```html
<!-- layouts/_default/baseof.html -->
<!DOCTYPE html>
<html lang="{{ .Language.Lang }}" dir="{{ if eq .Language.Lang "ar" }}rtl{{ else }}ltr{{ end }}">
<head>
    ...
</head>
<body>
    ...
</body>
</html>
```

En la etapa de CSS, utilicé la propiedad `direction: rtl;` para controlar la alineación y el flujo del layout, diseñándolo para ofrecer una User Experience (UX) natural a los usuarios de árabe.

## Despliegue e integración de servicios externos

Durante el proceso de despliegue a través de GitHub Pages, surgieron problemas de rutas debido a la configuración del Language Code. Especialmente al configurar el chino (`zh`), algunos entornos requerían códigos detallados como `zh-cn`, por lo que analicé los requisitos de cada entorno de despliegue para igualar los códigos de idioma. Confirmé que el código de idioma no es solo un nombre, sino un identificador clave que determina la Path del sistema.

Además, para facilitar la comunicación entre usuarios globales, introduje `utterances`, un sistema de comentarios basado en GitHub Issues. Dado que `utterances` genera secciones de comentarios independientes según la Path de cada idioma, es posible recopilar el feedback de los usuarios de manera sistemática incluso en un entorno multilingüe.

## Conclusión

A través de la separación de `contentDir` de Hugo, la función `i18n` y el control del layout mediante el soporte para RTL, logré construir con éxito un blog multilingüe que soporta 8 idiomas. Confirmé que, además de la configuración técnica, los detalles del layout que consideran las características de cada idioma son elementos clave para determinar la calidad de un servicio multilingüe.