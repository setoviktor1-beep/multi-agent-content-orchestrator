# Multi-Agent Content Orchestrator - Complete Project Documentation

**Generated:** 2025-01-06  
**Purpose:** Complete project structure and file contents for AI analysis

---

## 📁 PROJECT STRUCTURE

```
multi_agent_content_orchestrator/
│
├── README.md
│
├── AGENTS/
│   ├── editor_prompt.md
│   ├── researcher_prompt.md
│   └── writer_prompt.md
│
├── EXAMPLES/
│   ├── example_1_success.md
│   └── example_2_fail_loop.md
│
├── PROTOCOLS/
│   ├── claim_map_schema.json
│   ├── editor_report_schema.json
│   ├── gate_rules.md
│   └── handoff_schema.json
│
├── SYSTEM/
│   ├── orchestrator_system_prompt.md
│   └── policies.md
│
├── TESTS/
│   ├── adversarial_tests.md
│   └── qa_checklist.md
│
├── WORKFLOWS/
│   └── workflow_blog_post.md
│
└── multi_agent_premium/
    ├── README.md
    ├── requirements.txt
    ├── run.py
    ├── setup.py
    ├── VERSION
    ├── CHANGELOG.md
    ├── QUICK_START.md
    ├── SALES.md
    ├── LICENSE
    ├── config_check.py
    ├── quick_test.py
    ├── Dockerfile
    ├── docker-compose.yml
    ├── install.sh
    ├── setup.sh
    ├── setup.bat
    │
    ├── agents/
    │   ├── __init__.py
    │   ├── researcher.py
    │   ├── writer.py
    │   └── editor.py
    │
    ├── api_adapters/
    │   ├── __init__.py
    │   ├── base_adapter.py
    │   ├── anthropic_adapter.py
    │   ├── openai_adapter.py
    │   ├── gemini_adapter.py
    │   └── factory.py
    │
    ├── core/
    │   ├── __init__.py
    │   ├── base_agent.py
    │   └── orchestrator.py
    │
    ├── workflows/
    │   └── __init__.py
    │
    ├── config/
    │   └── __init__.py
    │
    ├── tests/
    │   ├── __init__.py
    │   └── test_agents.py
    │
    ├── examples/
    │   ├── __init__.py
    │   └── demo.py
    │
    ├── docs/
    │   ├── TUTORIAL.md
    │   └── USER_GUIDE.md
    │
    └── delivery/
        └── STRIPE_SETUP.md
```

---

# ═══════════════════════════════════════════════════════════════════════════
# FILE: README.md
# ═══════════════════════════════════════════════════════════════════════════

# Multi-Agent Content Orchestrator

A strict, production-grade 3-agent newsroom system for LLMs. This system eliminates hallucinations and enforces quality control through structured handoffs and hard gates.

## The Concept available

This is not just a prompt; it is a **System**.

- **Researcher**: Fetches facts. No creativity.
- **Writer**: Writes narrative. No new facts.
- **Editor**: Checks compliance. No mercy.

## Quickstart

### Option 1: Manual Run (In any Chat LLM)

1. Copy `SYSTEM/orchestrator_system_prompt.md` into the chat first to set the stage.
2. When the Orchestrator asks for **Research**, copy `AGENTS/researcher_prompt.md`.
3. When research is done, copy `AGENTS/writer_prompt.md`.
4. Finally, copy `AGENTS/editor_prompt.md`.

### Option 2: API Integration

Use the schemas in `PROTOCOLS/` to build a Python/Node wrapper that calls the LLM API with these system prompts.

## Directory Structure

- **SYSTEM**: The brain. Orchestrator rules and global policies.
- **AGENTS**: The workers. Specific personas for Research, Writing, Editing.
- **PROTOCOLS**: The logic. JSON schemas and Gate definitions.
