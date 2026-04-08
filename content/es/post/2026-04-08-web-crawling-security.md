---
title: "Desde el Web Crawling hasta la Automatización de Seguridad"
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

## Resumen

Este artículo describe el proceso de construcción de un pipeline de automatización que comienza con la simple recolección de datos web (Web Scraping) y evoluciona hacia la automatización de navegadores (Browser Automation), la evasión de bloqueos de IP mediante redes anónimas, y el escaneo de vulnerabilidades de seguridad y análisis de IA basado en MCP (Model Context Protocol). Nos centraremos en una arquitectura donde herramientas que inicialmente eran simples scripts se expanden hasta convertirse en un sistema integral de automatización de seguridad.

## Técnicas de recolección de datos web estáticos y dinámicos

La recolección de datos web se divide en dos enfoques dependiendo del método de renderizado del sitio web objetivo.

### 1. Análisis de páginas estáticas (Static Parsing)

Para páginas estáticas donde los datos están incluidos en el código fuente HTML, se envía una solicitud HTTP a través de la librería `requests` y se utiliza `BeautifulSoup` para analizar la estructura del DOM (Document Object Model). Este método tiene la ventaja de consumir pocos recursos y ser rápido.

```python
import requests
from bs4 import BeautifulSoup

# Configuración de la URL objetivo
url = 'https://example.com'

# Realizar solicitud HTTP GET
response = requests.get(url)

# Verificar código de respuesta (200 OK)
if response.status_code == 200:
    # Parseo de HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    # Extraer el título de la página
    print(f"Page Title: {soup.title.text}")
else:
    print(f"Error: {response.status_code}")

# [Input Example] URL: https://example.com
# [Output Example] Page Title: Example Domain
```

### 2. Control de páginas dinámicas (Dynamic Control)

Los sitios web con estructura SPA (Single Page Application), donde los datos se cargan posteriormente mediante JavaScript, no pueden recolectarse únicamente con solicitudes HTTP convencionales. Para resolver esto, implementamos la automatización de navegadores utilizando `Playwright`. Playwright permite controlar motores de navegador reales (Chromium, Firefox, WebKit) para acceder al DOM final que refleja el resultado de la ejecución de JavaScript.

```python
from playwright.sync_api import sync_playwright

def run_browser_automation(url):
    with sync_playwright() as p:
        # Ejecutar instancia del navegador (si headless=False, se puede visualizar el navegador)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Navegar a la página y esperar a la red
        page.goto(url)
        
        # Imprimir título de la página (resultado tras la ejecución de JS)
        print(f"Dynamic Page Title: {page.title()}")
        
        browser.close()

# Ejemplo de ejecución
run_browser_automation("https://example.com")

# [Input Example] URL: https://example.com
# [Output Example] Dynamic Page Title: Example Domain
```

## Anonimato de red y respuesta al bloqueo de IP

Para solucionar el problema del bloqueo de IP (IP Blocking) que ocurre durante la recolección masiva de datos, adoptamos un método que utiliza la red Tor (The Onion Router). Al utilizar la red Tor, es posible realizar una rotación de direcciones IP (IP Rotation) en cada solicitud, lo que permite distribuir la carga de tráfico que se concentra en una sola IP y asegurar el anonimato. Esto permite evadir las políticas de Rate Limiting (limitación de solicitudes) de los servidores web, facilitando una recolección de datos estable.

## Escaneo de vulnerabilidades basado en MCP y análisis de IA

En la etapa de detección de vulnerabilidades de seguridad basada en los datos recolectados, utilizamos `VulnHunter`. VulnHunter está diseñado sobre la base de MCP (Model Context Protocol), lo que estandariza la interfaz entre diferentes herramientas de seguridad.

### 1. Arquitectura de escaneo integrado
VulnHunter gestiona de forma integrada más de 70 herramientas de seguridad (Security Tools) bajo un único protocolo. Gracias a esto, los usuarios pueden realizar escaneos de manera consistente en un entorno unificado sin necesidad de conocer los comandos individuales de cada herramienta.

### 2. Automatización del análisis de logs basada en IA
Para procesar eficientemente la gran cantidad de logs de seguridad (Security Logs) generados durante el proceso de escaneo, combinamos LLM (Large Language Model). Cuando los datos de vulnerabilidades detectados por el escáner se envían como entrada al modelo de IA, esta realiza las siguientes tareas:
- Clasificación de la severidad (Severity) de la vulnerabilidad.
- Análisis contextual de los datos de los logs.
- Generación de resúmenes de pasos de remediación (Remediation Steps).

Esta estructura reduce drásticamente el tiempo que los expertos en seguridad dedicaban al análisis primario de logs y contribuye a mantener la consistencia en el análisis.

## Estabilidad operativa del sistema e implementación de GUI

### 1. Garantía de estabilidad operativa
Para asegurar la operación estable del sistema de automatización, se cumplen los siguientes tres elementos:
- **Cumplimiento de Robots.txt**: Se verifica prioritariamente el rango de crawling permitido definido por el administrador del sitio web.
- **Aplicación de Rate Limiting**: Se establece un tiempo de retraso (Delay) adecuado entre solicitudes para evitar la sobrecarga del servidor.
- **Revisión de regulaciones legales**: Se consideran los derechos de autor y los términos de servicio (Terms of Service) de los datos recolectados desde la etapa de implementación técnica.

### 2. Implementación de GUI (Graphical User Interface)
Para mejorar la comodidad del usuario más allá de una interfaz basada en terminal, utilizamos el framework `Flet`. Flet permite construir interfaces de usuario a nivel de aplicación de escritorio utilizando el motor de Flutter en un entorno Python. Esto permite visualizar el progreso de la recolección mediante una barra de progreso (Progress Bar) y establecer un entorno de control integrado donde el reporte de seguridad final se puede consultar inmediatamente en la GUI.

## Conclusión

Este sistema ha evolucionado desde un simple script de recolección de datos hacia un pipeline de automatización integral que abarca el control de navegadores, el uso de redes anónimas, escaneo de seguridad basado en MCP, análisis de IA y control basado en GUI. Esta arquitectura modular posee la ventaja estructural de poder expandirse de manera flexible incluso si se añaden nuevas herramientas de seguridad o modelos de análisis en el futuro.