# Startup.Child

**Idea Generation Agent for Autonomous Engineering Framework**

This project implements the `StartupDiscoveryAgent` — an autonomous agent operating within a multi-agent system designed to identify, validate, and generate execution plans for high-impact startup opportunities capable of reaching $10M ARR within 24-36 months in 2026.

## Agents in System

- **SystemScanAgent**
- **RepoAnalysisAgent**
- **MarketResearchAgent**
- **BuildAgent**
- **RevenueStrategyAgent**
- **LaunchAgent**

## Core Functionality

The `StartupDiscoveryAgent`:

1. Reads `SystemProfile.inference_config`
2. Performs deep system scan of C:\ and D:\
3. Analyzes existing GitHub repositories
4. Filters opportunities based on $10M ARR criteria
5. Generates detailed startup opportunity documents

## Output Files

- `SystemProfile.json`
- `SYSTEM_PROFILE.md`
- `existing_projects[].json`
- `startup_opportunities.md`

## Inference Backend Selection

All agents must read `SystemProfile.inference_config` before invoking any model.

Backend selection rules:

- Ollama → single-user local dev, prototyping
- llama.cpp → CPU inference / offload environments
- vLLM → multi-user production workloads
- ExLlamaV2 → NVIDIA multi-GPU quantized inference

Never hardcode model invocation. Always route through `SystemProfile.inference_config`.