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

Últimamente, al analizar el tráfico que llega a mi blog, noté que usuarios extranjeros entraban desde lugares inesperados. Me di cuenta de que no bastaba con publicar contenido solo en coreano; necesitaba crear una estructura que me permitiera comunicarme con personas de todo el mundo. Así que, me lancé al reto de construir un blog multilingüe utilizando Hugo que soporte nada menos que 8 idiomas. Fue un proyecto bastante ambicioso que incluyó coreano, inglés, japonés, chino, francés, español, ruso y hasta árabe.

Al empezar la configuración de Hugo, mi mayor dilema fue la forma de implementar el multilingüismo. Hugo ofrece dos métodos: añadir el código de idioma al final del nombre del archivo o separar el `contentDir` por cada idioma. Pensé que, a medida que aumentara la cantidad de artículos, el método de los nombres de archivo sería muy difícil de gestionar, así que opté por el método de `contentDir`, dividiendo los directorios por idioma. De esta manera, los directorios de contenido están completamente separados para cada idioma, lo que hace que la estructura se sienta mucho más limpia.

La configuración real se realizó especificando el `contentDir` para cada idioma en el archivo `hugo.toml`, tal como se indica en la documentación oficial de Hugo.

```toml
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

Tras configurar esto, pude gestionar las carpetas por idioma, como `content/en` o `content/ko`. Al tener una estructura de carpetas clara, no me confundí al momento de editar o gestionar artículos de un idioma específico.

Sin embargo, traducir los artículos no era el final del camino. También tenía que traducir todas las cadenas de texto de la interfaz de usuario (UI) del blog, como "Read More" o "Search". Sabía que si hacía esto mediante hardcoding, el mantenimiento se convertiría en un infierno, así que utilicé la función `i18n` de Hugo. Este método consiste en crear archivos `.toml` por idioma dentro de la carpeta `i18n` para gestionar los mensajes de la UI.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

De esta forma, desde la plantilla puedo llamar a la cadena correspondiente usando algo como `{{ i18n "read_more" }}`, y el sistema cargará automáticamente el texto adecuado para el idioma actual. Para la traducción de la UI, este parece ser el método definitivo.

El mayor obstáculo fue, sin duda, el trabajo de traducción en sí. Traducir manualmente artículos en 8 idiomas era casi imposible. Por ello, construí un pipeline de traducción automática utilizando un LLM que corre de forma local. Escribí un script en Python que lee los archivos Markdown existentes, los envía a la API de un LLM local y guarda el resultado traducido en la carpeta del idioma correspondiente. Al principio, la calidad de la traducción era inconsistente, pero tras refinar los prompts, logré que se mantuviera correctamente la terminología técnica propia de un blog de tecnología. Gracias a este pipeline, el tiempo necesario para completar el contenido en los 8 idiomas se redujo drásticamente.

Entre todos los idiomas, el árabe (ar) fue especialmente complicado. El árabe utiliza un sistema RTL (Right-to-Left), donde el texto fluye de derecha a izquierda, por lo que no bastaba con traducir el texto. Todo el layout debía invertirse. Tuve que utilizar la propiedad `direction: rtl;` en CSS y era imprescindible implementar un proceso para añadir dinámicamente el atributo `dir` a la etiqueta `html` según el idioma. Cuando vi que el diseño se rompía al cargar la página en árabe, solté un suspiro, pero afortunadamente pude solucionarlo limpiamente controlando los atributos HTML.

En la etapa de despliegue también hubo sorpresas inesperadas. Tuve bastantes problemas con los códigos de idioma al desplegar en GitHub Pages, especialmente con la configuración del chino. Yo intentaba configurarlo como `zh`, pero algunos entornos requerían `zh-cn`, lo que causaba conflictos en las rutas. Al final, tuve que contrastar la documentación oficial con los requisitos del entorno de despliegue para ajustar cada código de idioma uno por uno. En este proceso, comprendí profundamente que el código de idioma no es solo un nombre, sino una clave crucial que determina las rutas de todo el sistema.

Por último, lo más importante en un blog multilingüe es la comunicación. Si no hay una función de comentarios, el blog se convierte en un simple tablón de anuncios unidireccional. Utilicé `utterances` para construir el sistema de comentarios. `utterances` funciona basado en GitHub Issues, y confirmé que, incluso en un entorno multilingüe, la sección de comentarios se genera correctamente siguiendo la ruta de cada idioma. Gracias a esto, se creó un entorno donde los usuarios de todo el mundo pueden dejar sus opiniones libremente en su propio idioma.

Lo que aprendí al construir este blog de 8 idiomas es que, tanto como la configuración técnica, son importantes el flujo del contenido y los detalles del layout. No se trata solo de añadir más idiomas, sino de que el proceso de cuidar que los usuarios de cada región no sientan una sensación de extrañeza fue bastante gratificante. Ahora, mi blog está listo para ser leído desde cualquier parte del mundo.