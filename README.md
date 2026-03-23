# softi

**SDLC-Oriented Framework for Tool Integration**

A CLI framework that brings structured SDLC workflows to AI coding agents. Wraps Claude Code, Codex CLI, Gemini CLI, Cursor and similar tools with phase-driven workflows, human approval gates, artifact versioning, and governance rules.

> **Core principle:** Code drives all phase transitions. LLM executes only within phases. Phase transitions are never LLM-driven.

## What it does

- **Phase-driven workflows** — All work flows through composable phases with defined inputs, outputs, and gates
- **Human approval gates** — HITL gates that cannot be bypassed via prompt
- **Artifact versioning** — Specs and decisions are never overwritten, new revisions created alongside
- **Governance rules** — Constitution-based rules checked between every phase transition
- **Tool-agnostic** — Works across Claude Code, Codex CLI, Gemini CLI, Cursor

## Installation

```bash
pip install softi
```

## Usage

```bash
softi setup                                    # Initialize in your project
softi feature "add rate limiting to /api/auth" # Feature workflow
softi fix "null pointer in UserService"        # Quick fix workflow
softi epic "build payments module"             # Full epic workflow
softi review                                   # Code review
softi test                                     # QA workflow
softi docs                                     # Documentation
softi help                                     # Read-only advisor
```

## Status

**In Development** — PoC phase

## License

MIT
