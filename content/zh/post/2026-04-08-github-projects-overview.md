---
title: "我的 GitHub 项目总览：开源作品集"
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

# GitHub 项目存档：技术挑战与问题解决记录

GitHub 仓库不仅仅是代码的存储库，更是定义特定技术问题并为解决该问题而进行的工程过程的记录。本文将整理以 LLM (Large Language Model) 优化、基础设施自动化以及系统工具开发为核心开展的主要项目的技术架构与实现细节。

## 1. AI 与 LLM：模型优化与库定制

近期项目的核心在于集中于 LLM 的本地环境运行及推理效率最大化。这不仅限于简单的 API 调用，还包括直接控制模型权重并修改库内部逻辑的过程。

### Local-LLM-Finetune-Journey：模型量化与 Fine-tuning
该项目旨在构建一个优化流水线，以便在有限的硬件资源内运行高性能的代码模型。

*   **Base Model**: Qwen2.5 32B Coder
*   **Optimization Process**:
    1.  **Llamafied**：将模型架构转换为与 Llama 结构兼容的形式。
    2.  **QDora (Orpo, Hermes)**：通过基于数据集的 Fine-tuning 提升特定领域的性能。
    3.  **Quantization**：应用 GPTQ (Generalized Post-Training Quantization) 算法，以 INT4 精度进行量化。
*   **结果**：在减小模型参数规模、降低 VRAM (Video RAM) 占用率的同时，找到了使推理性能 (Perplexity) 损失最小化的最佳平衡点。

### qwen-image-diffusers-patch：开源库 Patch
该项目旨在解决使用 `diffusers` 库时发生的路径引用错误及加载逻辑瓶颈问题。

*   **问题定义**：在特定环境下，`pipeline_loading_utils.py` 内的文件加载逻辑会引发异常或导致低效的 I/O。
*   **解决方法**：通过直接分析库的源代码并应用修改逻辑的 Patch 来解决。
*   **意义**：不将外部库视为黑盒，而是通过直接修改内部实现 (Implementation) 来解决运行时错误，采用了这种工程化方法。

### yolo-ollama-flet-gui：AI 模型控制界面
为了降低 CLI (Command Line Interface) 环境的高门槛，实现了基于 Python 的 GUI (Graphical User Interface)。

*   **Stack**: Python, Flet (Flutter-based framework)
*   **Core Logic**：在后端控制 YOLO (You Only Look Once) 目标检测模型和 Ollama LLM 引擎，并根据用户输入实现模型运行及结果输出的可视化。
*   **目标**：重点在于通过抽象技术复杂度来改善用户体验 (UX)。

## 2. Infrastructure & DevOps：IaC 与管理自动化

基础设施管理的核心在于防止人为错误 (Human Error)，并通过代码管理所有配置以确保可复现性。

### portainer-fork：通过 UI 定制优化工作流
这是一个旨在扩展 Docker 及 Kubernetes 管理工具 Portainer 功能的 Fork 项目。

*   **技术栈**: TypeScript, Go
*   **实现目的**：为了减少现有 UI 的开销，并实现针对特定运行环境优化的仪表板及工作流，直接修改了源代码。
*   **学习效果**：通过分析开源项目的架构，获得了能够向大规模代码库进行贡献 (Contribution) 的能力。

### IaC 与容器优化 (CF_Service_Infra & CM_ott_Dockerfile)
旨在提高基础设施构建自动化程度和部署效率的项目。

*   **AWS CloudFormation**：通过声明式 (Declarative) 定义并构建私有云基础设施，从而保持基础设施的一致性。
*   **Dockerfile Optimization**：在编写用于部署 Spring Boot 应用程序的 Dockerfile 时，应用了 Multi-stage Build 以轻量化最终镜像体积并增强安全性。

### Easy-GPU-PV-KoreanGuide：系统设置自动化
将 Windows Hyper-V 环境下设置 GPU Paravirtualization (GPU-PV) 的复杂过程进行了自动化。

*   **实现方式**：通过编写 PowerShell 脚本，使复杂的注册表及设置过程可以通过单条命令完成。
*   **价值**：提高了技术文档的可访问性，通过最小化设置过程中的手动操作缩短了环境构建时间。

## 3. Automation & Utilities：重复任务的代码化

致力于通过自动化开发和运维过程中产生的重复性任务来提高生产力。

| 项目名称 | 技术栈 | 主要功能及实现内容 |
| :--- | :--- | :--- |
| `product_url_crawler` | Python, Selenium | 通过 Web 浏览器自动化进行 URL 数据收集与提取 |
| `keyboard_mouse_listener` | Python, pynput | 实现检测 OS 层级输入事件的系统监听器 |
| `SimpleVirtualBackground` | Python, Electron, UnityCaptureFilter | 通过捕获虚拟摄像头帧来处理实时视频背景的桌面应用 |

## 结论：为了可持续工程的记录

GitHub 仓库的运营不仅仅是上传代码的行为，还包括以下三个维度的战略活动。

1.  **Documentation (文档化)**：记录过去的决策依据，以防止技术债并提高可维护性。
2.  **Contribution (贡献)**：通过将解决的问题分享到开源社区，降低社区的问题解决成本。
3.  **Growth (成长)**：通过公开代码来强制提升代码质量，并通过编写系统的 README 来培养技术沟通能力。

本存档将成为未来技术挑战的基础，并将通过持续更新不断扩展。