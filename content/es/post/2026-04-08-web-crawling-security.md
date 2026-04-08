---
title: "Desde el web crawling hasta la automatización de seguridad"
date: 2026-04-08T14:41:13+09:00
draft: false
tags:
  - Crawler
  - Playwright
  - Security
  - Python
  - Tor
categories:
  - Security
---

Últimamente estoy totalmente obsesionado con la automatización y estoy construyendo diversas cosas. Al principio, empecé con algo sencillo, como crear un crawler básico para extraer información de productos de un sitio web o URLs de páginas específicas, pero esto fue creciendo hasta que ahora he dado el salto al ámbito de la automatización de pruebas de seguridad.

Cuando empecé con el crawling, pensaba que la combinación de BeautifulSoup y requests era lo mejor. Siguiendo la documentación oficial, enviar peticiones básicas y parsear el HTML era más sencillo de lo que esperaba.

```python
import requests
from bs4 import BeautifulSoup

response = requests.get('https://example.com')
soup = BeautifulSoup(response.text, 'html.parser')
print(soup.title.text)
```

Sin embargo, a medida que la web se volvía más compleja, sentí las limitaciones de simplemente obtener el HTML. Hoy en día, muchos sitios cargan los datos mediante JavaScript, por lo que las peticiones HTTP convencionales a menudo solo muestran una pantalla en blanco. Por eso, empecé a estudiar Playwright. Playwright es realmente potente para manejar páginas dinámicas porque permite controlar un navegador real. Al seguir los ejemplos de la documentación oficial y abrir el navegador directamente, me cautivó la posibilidad de automatizar diversas acciones dentro del navegador, yendo más allá del simple crawling.

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")
    print(page.title())
    browser.close()
```

Al utilizar Playwright, puse la mirada en la automatización de pruebas de seguridad. Como puedo manipular las páginas web directamente a través del navegador, se volvió posible diseñar escenarios para probar vulnerabilidades de seguridad, como introducir valores en campos de entrada específicos o hacer clic en botones.

Especialmente al hacer crawling, es común encontrarse con problemas de bloqueo de IP. Para solucionar esto, implementé un crawling anónimo pasando a través de la red Tor. Al usar Tor, puedo rotar las IP constantemente, lo que me permite recolectar datos con mucha más libertad evitando bloqueos. Creo que no hay mejor método para extraer grandes volúmenes de datos manteniendo el anonimato.

Dando un paso más allá, pasé de la simple recolección de datos a la fase de escaneo de vulnerabilidades de seguridad propiamente dichas. Para esto utilicé VulnHunter, un escáner de vulnerabilidades diseñado basado en MCP (Model Context Protocol). Este es una verdadera joya, ya que permite gestionar más de 70 herramientas de seguridad en un solo lugar. La gran ventaja es que puedes ejecutar escaneos en un entorno integrado sin necesidad de instalar cada herramienta individualmente o introducir comandos manualmente.

Pero no se trata solo de recibir una avalancha de resultados de escaneo; he creado una estructura que combina la IA para automatizar también el análisis. Envío los numerosos logs de seguridad detectados por el escáner a un modelo de IA y le pido que resuma qué riesgos reales existen y cómo actuar ante ellos. Antes, un experto en seguridad tendría que revisar esos logs durante horas, pero ahora la IA realiza un análisis primario en un instante, transformando por completo el flujo de trabajo.

Por supuesto, el crawling y la automatización no siempre son fáciles. Si envías peticiones demasiado rápido sin pensar, es muy probable que sobrecargues el servidor o seas bloqueado. Por eso, he adoptado el hábito de revisar siempre el `robots.txt` primero. Lo básico es moverse dentro del rango permitido por el administrador del sitio. Además, es esencial considerar el `rate limiting` e introducir retrasos adecuados entre peticiones. Por último, no se pueden olvidar las consideraciones legales, como los derechos de autor o los términos de uso de los datos recolectados. He aprendido a base de golpes que ser técnicamente perfecto no significa que puedas usar todo lo que encuentres.

Sentía que era un desperdicio ver estas herramientas de automatización solo como texto blanco sobre fondo negro en la terminal. Así que decidí crear una GUI utilizando el framework Flet. Flet es muy cómodo porque permite crear interfaces limpias con un estilo similar a Flutter usando solo Python. Al añadir funciones como un botón para iniciar el crawling, una barra de progreso para ver el estado actual y la capacidad de mostrar el reporte de resultados directamente en pantalla, la sensación de estar ante una verdadera "herramienta" se volvió mucho más real.

Al final, lo que empezó como un simple script se convirtió en un sistema completo que abarca el control del navegador, el uso de redes anónimas, escaneo de seguridad, análisis con IA y una GUI. Aunque al principio solo quería extraer algunos datos, cuanto más profundizo, más siento que el encanto de la automatización no tiene fin. Tengo muchas ganas de ver qué otras herramientas podré combinar para crear sistemas aún más eficientes en el futuro.