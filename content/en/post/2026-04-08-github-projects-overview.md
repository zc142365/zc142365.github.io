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

# GitHub Project Archive: A Record of Technical Challenges and Problem Solving

A GitHub repository is more than just a storage for code; it is a record of the engineering process undertaken to define and solve specific technical problems. In this post, I summarize the technical architectures and implementation details of my major projects, focusing on LLM (Large Language Model) optimization, infrastructure automation, and system utility development.

## 1. AI & LLM: Model Optimization and Library Customization

My recent projects have focused on running LLMs in local environments and maximizing inference efficiency. This goes beyond simply calling APIs; it involves directly controlling model weights and modifying the internal logic of libraries.

### Local-LLM-Finetune-Journey: Model Quantization and Fine-tuning
This project aims to build an optimization pipeline to run high-performance coding models within limited hardware resources.

*   **Base Model**: Qwen2.5 32B Coder
*   **Optimization Process**:
    1.  **Llamafied**: Converted the model architecture to be compatible with the Llama structure.
    2.  **QDora (Orpo, Hermes)**: Improved performance in specific domains through dataset-based fine-tuning.
    3.  **Quantization**: Applied the GPTQ (Generalized Post-Training Quantization) algorithm to perform quantization at INT4 precision.
*   **Result**: Found the optimal balance by reducing the model's parameter size to lower VRAM (Video RAM) usage while minimizing the loss in inference performance (Perplexity).

### qwen-image-diffusers-patch: Open Source Library Patching
A project to resolve path reference errors and loading logic bottlenecks encountered while using the `diffusers` library.

*   **Problem Definition**: The file loading logic within `pipeline_loading_utils.py` caused exceptions or inefficient I/O in certain environments.
*   **Solution**: Analyzed the library's source code directly and applied a patch to modify the logic.
*   **Significance**: Adopted an engineering approach where external libraries are not treated as black boxes, but rather as components whose internal implementation can be modified to resolve runtime errors.

### yolo-ollama-flet-gui: AI Model Control Interface
Implemented a Python-based GUI (Graphical User Interface) to lower the high entry barrier of CLI (Command Line Interface) environments.

*   **Stack**: Python, Flet (Flutter-based framework)
*   **Core Logic**: Controls the YOLO (You Only Look Once) object detection model and Ollama LLM engine on the backend, visualizing model execution and result output based on user input.
*   **Goal**: Focused on improving User Experience (UX) by abstracting technical complexity.

## 2. Infrastructure & DevOps: IaC and Management Automation

The core of infrastructure management is preventing human error and ensuring reproducibility by managing all configurations as code.

### portainer-fork: Workflow Optimization via UI Customization
A fork project to extend the functionality of Portainer, a Docker and Kubernetes management tool.

*   **Tech Stack**: TypeScript, Go
*   **Implementation Purpose**: Modified the source code directly to reduce existing UI overhead and implement dashboards and workflows optimized for specific operating environments.
*   **Learning Outcome**: Gained the ability to analyze open-source project architectures and contribute to large-scale codebases.

### IaC and Container Optimization (CF_Service_Infra & CM_ott_Dockerfile)
Projects aimed at increasing infrastructure deployment automation and efficiency.

*   **AWS CloudFormation**: Maintained infrastructure consistency by defining and building private cloud infrastructure declaratively.
*   **Dockerfile Optimization**: When writing Dockerfiles for Spring Boot application deployment, applied multi-stage builds to lighten the final image size and enhance security.

### Easy-GPU-PV-KoreanGuide: System Configuration Automation
Automated the complex process of setting up GPU Paravirtualization (GPU-PV) in a Windows Hyper-V environment.

*   **Implementation Method**: Developed PowerShell scripts to perform complex registry and configuration processes via a single command.
*   **Value**: Improved the accessibility of technical documentation and reduced environment setup time by minimizing manual tasks.

## 3. Automation & Utilities: Coding Repetitive Tasks

I focused on increasing productivity by automating repetitive tasks that arise during the development and operations processes.

| Project Name | Tech Stack | Key Features & Implementation |
| :--- | :--- | :--- |
| `product_url_crawler` | Python, Selenium | URL data collection and extraction via web browser automation |
| `keyboard_mouse_listener` | Python, pynput | Implementation of a system listener that detects OS-level input events |
| `SimpleVirtualBackground` | Python, Electron, UnityCaptureFilter | A desktop app that captures virtual webcam frames to process real-time video backgrounds |

## Conclusion: Documentation for Sustainable Engineering

Managing GitHub repositories is more than just uploading code; it involves strategic activities from three perspectives:

1.  **Documentation**: Recording the rationale behind past decisions to prevent technical debt and increase maintainability.
2.  **Contribution**: Lowering the problem-solving cost for the community by sharing solutions through open source.
3.  **Growth**: Enforcing code quality through public exposure and cultivating technical communication skills through systematic README writing.

This archive serves as the foundation for future technical challenges and will continue to expand through regular updates.