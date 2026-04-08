---
title: "Du Web Scraping à l'automatisation de la sécurité"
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

## Aperçu

Cet article décrit le processus de construction d'un pipeline d'automatisation qui part de la simple collecte de données Web (Web Scraping) pour évoluer vers l'automatisation de navigateur (Browser Automation), l'évitement du blocage d'IP via des réseaux anonymes, et enfin le scan de vulnérabilités de sécurité et l'analyse par IA basés sur le MCP (Model Context Protocol). Nous nous concentrerons sur l'architecture permettant de transformer des outils sous forme de simples scripts en un système d'automatisation de sécurité intégré.

## Techniques de collecte de données Web statiques et dynamiques

La collecte de données Web se divise en deux approches selon la méthode de rendu du site cible.

### 1. Parsing de pages statiques (Static Parsing)

Pour les pages statiques où les données sont incluses directement dans le code source HTML, nous envoyons une requête HTTP via la bibliothèque `requests` et utilisons `BeautifulSoup` pour parser la structure DOM (Document Object Model). Cette méthode présente l'avantage d'être rapide et peu gourmande en ressources.

```python
import requests
from bs4 import BeautifulSoup

# Configuration de l'URL cible
url = 'https://example.com'

# Exécution de la requête HTTP GET
response = requests.get(url)

# Vérification du code de réponse (200 OK)
if response.status_code == 200:
    # Parsing du HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    # Extraction du titre de la page
    print(f"Page Title: {soup.title.text}")
else:
    print(f"Error: {response.status_code}")

# [Input Example] URL: https://example.com
# [Output Example] Page Title: Example Domain
```

### 2. Contrôle de pages dynamiques (Dynamic Control)

Pour les sites structurés en SPA (Single Page Application) où les données sont chargées ultérieurement via JavaScript, une simple requête HTTP ne suffit pas. Pour résoudre ce problème, nous introduisons l'automatisation de navigateur avec `Playwright`. Playwright permet de contrôler de véritables moteurs de navigateur (Chromium, Firefox, WebKit) afin d'accéder au DOM final une fois l'exécution du JavaScript terminée.

```python
from playwright.sync_api import sync_playwright

def run_browser_automation(url):
    with sync_playwright() as p:
        # Lancement de l'instance du navigateur (headless=False pour visualiser le navigateur)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Navigation vers la page et attente du réseau
        page.goto(url)
        
        # Affichage du titre de la page (résultat après exécution du JS)
        print(f"Dynamic Page Title: {page.title()}")
        
        browser.close()

# Exemple d'exécution
run_browser_automation("https://example.com")

# [Input Example] URL: https://example.com
# [Output Example] Dynamic Page Title: Example Domain
```

## Anonymat réseau et gestion du blocage d'IP

Pour résoudre les problèmes de blocage d'IP (IP Blocking) survenant lors de la collecte massive de données, nous adoptons une méthode passant par le réseau Tor (The Onion Router). L'utilisation du réseau Tor permet de faire une rotation d'IP (IP Rotation) à chaque requête, ce qui permet de répartir la charge de trafic concentrée sur une seule IP et de garantir l'anonymat. Cela permet de contourner les politiques de Rate Limiting (limitation de débit) des serveurs Web pour une collecte de données stable.

## Scan de vulnérabilités basé sur MCP et analyse par IA

Pour l'étape de détection des vulnérabilités de sécurité à partir des données collectées, nous utilisons `VulnHunter`. VulnHunter est conçu sur la base du MCP (Model Context Protocol), ce qui permet de standardiser l'interface entre les différents outils de sécurité.

### 1. Architecture de scan intégrée
VulnHunter gère plus de 70 outils de sécurité (Security Tools) via un protocole unique. Ainsi, l'utilisateur peut effectuer des scans de manière cohérente dans un environnement unifié, sans avoir à mémoriser les commandes de chaque outil individuel.

### 2. Automatisation de l'analyse de logs par IA
Pour traiter efficacement la vaste quantité de logs de sécurité (Security Logs) générés lors du processus de scan, nous combinons l'utilisation de LLM (Large Language Model). Lorsque les données de vulnérabilités détectées par le scanner sont transmises au modèle d'IA, celle-ci effectue les tâches suivantes :
- Classification de la sévérité (Severity) des vulnérabilités
- Analyse contextuelle des données de logs
- Génération de résumés des mesures correctives (Remediation Steps)

Cette structure réduit considérablement le temps consacré par les experts en sécurité à l'analyse primaire des logs et contribue à maintenir la cohérence de l'analyse.

## Stabilité opérationnelle et implémentation de l'interface GUI

### 1. Garantie de la stabilité opérationnelle
Pour assurer le fonctionnement stable du système d'automatisation, nous respectons les trois éléments suivants :
- **Respect de Robots.txt** : Vérifier prioritairement la plage d'autorisation de crawling définie par l'administrateur du site.
- **Application du Rate Limiting** : Configurer un délai (Delay) approprié entre les requêtes pour éviter de surcharger le serveur.
- **Examen des réglementations légales** : Prendre en compte les droits d'auteur et les conditions d'utilisation (Terms of Service) dès l'étape de l'implémentation technique.

### 2. Implémentation de l'interface GUI (Graphical User Interface)
Pour aller au-delà de l'interface en ligne de commande et améliorer le confort de l'utilisateur, nous utilisons le framework `Flet`. Flet permet de construire des interfaces de niveau application de bureau en utilisant le moteur Flutter dans un environnement Python. Cela permet de visualiser l'état d'avancement du crawling via une barre de progression (Progress Bar) et de consulter immédiatement le rapport de sécurité final dans un environnement de contrôle intégré via la GUI.

## Conclusion

Ce système a évolué d'un simple script de collecte de données vers un pipeline d'automatisation intégré englobant le contrôle de navigateur, l'utilisation de réseaux anonymes, le scan de sécurité basé sur MCP, l'analyse par IA et le contrôle via GUI. Cette architecture modulaire offre l'avantage structurel de pouvoir s'étendre de manière flexible, même si de nouveaux outils de sécurité ou modèles d'analyse sont ajoutés à l'avenir.