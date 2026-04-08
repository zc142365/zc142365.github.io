---
title: "My GitHub Project Roundup: An Open Source Portfolio"
date: 2026-04-08T15:06:23+09:00
draft: false
tags:
  - GitHub
  - OpenSource
  - Portfolio
  - Python
  - TypeScript
categories:
  - Portfolio
---

# Looking Back at My GitHub History: Traces of Trial, Error, and Challenges

Sometimes, looking at my GitHub contribution graph brings up a flood of emotions. To some, it might just be a collection of green dots, but to me, it's like a diary that captures which technologies I stayed up all night wrestling with and how many problems I tried to solve.

Today, I want to walk through the projects on my GitHub, record why I built them, and what I learned throughout the process.

---

## 1. AI and LLM: The Journey of Making Models My Own

Recently, about 80% of my interests have been focused on AI, specifically LLMs (Large Language Models). Beyond just using APIs, I found great joy in the process of actually touching and optimizing the models myself.

### Local-LLM-Finetune-Journey
This project is the essence of my AI learning journey. It didn't start with a simple "I tried running a model," but rather with the question: **"How can I efficiently run my own coding model in my local environment?"**

It documents the process of taking the Qwen2.5 32B Coder model, going through the Llamafied process, and fine-tuning it using QDora (Orpo, Hermes). Finally, I performed GPTQ INT4 Quantization, which allowed me to experience the delicate balancing act between model performance and file size. While making the model smarter is great, this project made me deeply realize the importance of 'optimization'—ensuring the model runs smoothly on my hardware without lagging.

### qwen-image-diffusers-patch
When studying LLMs, you sometimes hit the limits of the libraries themselves. While using the `diffusers` package, I encountered bottlenecks in specific paths or loading logic. I couldn't just wait indefinitely for a library update, so I chose to find files like `pipeline_loading_utils.py` and apply patches directly.

Through this experience, I realized that "a library is not a black box, but a bundle of code that I can open and modify at any time." I uploaded this patch code to GitHub because I hoped my solution would help others who might be struggling with the same issue.

### yolo-ollama-flet-gui
AI models are powerful, but typing commands into a terminal can be a barrier to entry for general users or non-technical colleagues. To solve this, I used Python's `Flet` library to create a GUI that can control YOLO and Ollama. It was an experience in practicing 'turning technology into User Experience (UX)'—making complex model execution processes possible with just a few clicks.

---

## 2. Infrastructure and DevOps: Automation and Customization of Management

When dealing with infrastructure, the core question is: "How can I manage this easily and without mistakes?"

### portainer-fork: Why did I bother forking it?
This project reflects my philosophy on infrastructure management. Portainer, the UI for managing Docker and Kubernetes, is a fantastic tool. However, as I used it, I found myself needing specific customizations for certain environments.

I felt a sense of frustration: "The existing UI is too heavy, or I wish there was a feature that shows my frequent workflows at a glance." Instead of just using it as-is, I forked it to customize the UI directly using TypeScript and Go. The experience of modifying an open-source project to suit my needs was incredibly helpful in gaining a deep understanding of the existing ecosystem.

### CF_Service_Infra & CM_ott_Dockerfile
The importance of IaC (Infrastructure as Code) cannot be overstated. While working on a project to build private cloud infrastructure using `AWS CloudFormation`, I realized how dangerous it is to manually click through the console.

Additionally, by writing my own `Dockerfile` for deploying Spring Boot projects, I laid the groundwork for container image lightweighting and automated deployment pipelines. I came to view infrastructure not as something you build once and finish, but as a 'living organism' that must be continuously managed and automated.

### Easy-GPU-PV-KoreanGuide
This is a slightly unique project. Setting up GPU Paravirtualization (GPU-PV) in a Windows Hyper-V environment is notoriously tricky. Even when searching for information, most documentation was in English, so I compiled a guide along with PowerShell scripts specifically for Korean users. I felt that beyond providing technical solutions, increasing 'information accessibility' is one of the important roles of a developer.

---

## 3. Automation and Utilities: The Habit of Not Tolerating Inconvenience

In development, there are moments when you think, "Ugh, it's so annoying to do this every single time." I don't let those moments pass; I turn them into code.

- **product_url_crawler**: I was tired of visiting sites to copy URLs manually, so I built a crawler using Selenium. It's simple automation, but I felt a massive difference in data collection efficiency.
- **keyboard_mouse_listener**: I created a listener to detect system events using Python's `pynput`. By controlling input at the OS level, I got a taste of system programming.
- **SimpleVirtualBackground**: A project built by mixing Python and Electron. Using UnityCaptureFilter, I implemented a feature that creates a virtual webcam and modifies video frames in real-time to change the background. It was a fun attempt at combining Computer Vision with desktop app development.

---

## Why do I upload code to GitHub? (Open Source & Documentation)

If you look at my projects, many of them aren't "perfect." There are repositories like `bun_test_web` created simply to study a new runtime, and others like `V_lang_learn` that serve as records of learning a new language.

Despite this, I upload everything to GitHub for three reasons:

1.  **Documentation:** So I can look back later at the problems I was solving. Often, I can't remember why I wrote code a certain way six months ago.
2.  **Contribution:** The "trial and error" I went through (e.g., `qwen-image-diffusers-patch`) can be a shortcut for someone else. I believe the open-source spirit isn't about something grand; it starts with sharing small tips you've solved.
3.  **Growth:** Making code public means showing it to others, which naturally forces me to write cleaner code and write more systematic READMEs.

## Closing

My GitHub is still growing. Some days I wrestle with AI models, and other days I struggle with infrastructure settings, but I am confident that all these processes ultimately make me a better developer.

Moving forward, I intend to never stop asking "Why?", to solve inconveniences with code whenever I find them, and to consistently document that process. I'm already excited to see what kind of projects will fill my contribution graph next.