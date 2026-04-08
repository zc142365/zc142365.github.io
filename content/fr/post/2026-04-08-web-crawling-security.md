---
title: "Du web crawling à l'automatisation de la sécurité"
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

Ces derniers temps, je suis à fond dans l'automatisation et je n'arrête pas de créer de nouveaux outils. Au début, je me contentais de créer de simples crawlers pour récupérer des informations sur des produits ou extraire des URL de pages spécifiques, mais cela a grandi pour finalement m'amener vers le domaine de l'automatisation des tests de sécurité.

Quand j'ai commencé le crawling, je pensais que le combo BeautifulSoup et requests était le summum. Comme indiqué dans la documentation officielle, envoyer des requêtes de base et parser le HTML était plus simple que prévu.

```python
import requests
from bs4 import BeautifulSoup

response = requests.get('https://example.com')
soup = BeautifulSoup(response.text, 'html.parser')
print(soup.title.text)
```

Cependant, à mesure que le web devient plus complexe, j'ai ressenti les limites de la simple récupération de HTML. De nombreux sites modernes chargent leurs données via JavaScript, ce qui fait que les requêtes HTTP classiques ne renvoient souvent qu'une page vide. C'est pourquoi j'ai commencé à étudier Playwright. Playwright est extrêmement puissant pour gérer les pages dynamiques car il permet de contrôler un véritable navigateur. En suivant les exemples de la documentation et en lançant moi-même un navigateur, j'ai trouvé fascinant de pouvoir automatiser diverses actions au sein du navigateur, bien au-delà du simple crawling.

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")
    print(page.title())
    browser.close()
```

En utilisant Playwright, j'ai naturellement porté mon attention sur l'automatisation des tests de sécurité. Puisque je peux manipuler directement les pages web via le navigateur, il est devenu possible de concevoir des scénarios de test pour vérifier la présence de vulnérabilités, par exemple en saisissant des valeurs dans des champs de formulaire ou en cliquant sur des boutons.

En particulier, lors du crawling, on se heurte souvent au problème du blocage d'IP. Pour résoudre cela, j'ai implémenté un crawling anonyme en passant par le réseau Tor. L'utilisation de Tor permet de faire circuler l'IP en continu, ce qui permet d'éviter les blocages et de collecter des données beaucoup plus librement. Pour extraire de gros volumes de données tout en maintenant l'anonymat, c'est sans doute la meilleure méthode.

Pour aller encore plus loin, je suis passé de la simple collecte de données au scan proprement dit des vulnérabilités de sécurité. Pour cela, j'ai utilisé VulnHunter, un scanner de vulnérabilités conçu sur la base du MCP (Model Context Protocol). C'est un outil impressionnant qui permet de gérer plus de 70 outils de sécurité en un seul endroit. L'avantage majeur est de pouvoir lancer des scans dans un environnement unifié, sans avoir à installer chaque outil individuellement ou à taper chaque commande.

Mais je ne me suis pas arrêté à l'affichage des résultats de scan ; j'ai construit une structure qui combine l'IA pour automatiser l'analyse. J'envoie les nombreux logs de sécurité détectés par le scanner à un modèle d'IA, et je lui demande de résumer les risques réels et les mesures à prendre. Auparavant, un expert en sécurité aurait dû passer des heures à examiner ces logs, mais l'IA effectue désormais une première analyse instantanée, ce qui transforme complètement le flux de travail.

Bien sûr, le crawling et l'automatisation ne sont pas toujours de tout repos. Envoyer des requêtes trop rapidement peut surcharger le serveur ou entraîner un blocage. J'ai donc pris l'habitude de toujours vérifier le fichier `robots.txt` en premier. Il est fondamental de respecter le périmètre autorisé par l'administrateur du site. De plus, il est essentiel de prévoir un délai approprié entre les requêtes en tenant compte du `rate limiting`. Enfin, on ne peut pas oublier les considérations juridiques comme les droits d'auteur ou les conditions d'utilisation des données collectées. J'ai appris à mes dépens que la perfection technique ne garantit pas un usage libre.

Il serait dommage de ne voir ces outils d'automatisation que sous forme de texte blanc sur fond noir dans mon terminal. J'ai donc utilisé le framework Flet pour créer une interface graphique (GUI). Flet est très pratique car il permet de créer des UI élégantes, proches de Flutter, en utilisant uniquement Python. En ajoutant des fonctionnalités comme un bouton pour démarrer le crawling, une barre de progression pour suivre l'avancement et l'affichage immédiat du rapport de résultats, j'ai vraiment eu l'impression de posséder un véritable "outil".

En fin de compte, ce qui n'était qu'un simple script est devenu un système complet intégrant le contrôle du navigateur, l'utilisation de réseaux anonymes, le scan de sécurité, l'analyse par IA et une interface GUI. Au départ, je voulais juste extraire quelques données, mais plus je creuse, plus je réalise que le charme de l'automatisation est infini. J'ai hâte de voir quels autres outils je pourrai combiner pour créer des systèmes encore plus efficaces.