# 📓 NotebookLM Agentic RAG Integration & Workspace Journal

> **System Status:** Configured & Authenticated  
> **Active Account:** `piratepiyush579@gmail.com`  
> **CLI Binary:** `.venv/bin/notebooklm`  

---

## 🏗️ 1. Architecture Overview (Two-Stage Agentic RAG)

This workspace integrates **Google Gemini Notebook (NotebookLM)** with the **Antigravity AI Agent** using the `notebooklm-py` Python/CLI interface.

```
┌─────────────────────────────────────────────────────────┐
│ 1. SOURCE COMPILER & EXTRACTOR (Agent + notebooklm-py) │
│    - Web scraping, YouTube transcript fetching          │
│    - Local folder & notes batch upload (.venv/bin/...)  │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│ 2. GROUNDED KNOWLEDGE ENGINE (NotebookLM Server-Side)   │
│    - Server-side document analysis & zero-token RAG     │
│    - Cited answers strictly grounded in uploaded sources│
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│ 3. INTERACTIVE TUTOR & VISUAL DESIGNER (Antigravity AI) │
│    - 5-Phase Teaching Protocol (AGENTS.md)              │
│    - Visual diagrams (ASCII/Mermaid) & guided hints     │
└─────────────────────────────────────────────────────────┘
```

---

## 🛠️ 2. Environment & CLI Setup

- **Virtual Environment:** `.venv/` (created via `uv`)
- **Package Installed:** `notebooklm-py[browser]` (v0.8.0)
- **Browser Engine:** Playwright Chromium (installed & configured)
- **Authentication State:** Stored at `~/.notebooklm/profiles/default/storage_state.json`

### Key CLI Commands Reference

| Action | Command |
| :--- | :--- |
| **Check Status** | `.venv/bin/notebooklm status` |
| **Create Notebook** | `.venv/bin/notebooklm create "DSA Topic 0 - Fundamentals"` |
| **Set Active Notebook**| `.venv/bin/notebooklm use <notebook-id>` |
| **Upload File/Folder** | `.venv/bin/notebooklm source add <path-to-file-or-url>` |
| **Deep Research** | `.venv/bin/notebooklm source add-research "topic" --mode deep` |
| **Query RAG** | `.venv/bin/notebooklm ask "your question here"` |
| **Generate Artifact** | `.venv/bin/notebooklm generate mind-map` / `generate quiz` |
| **Export Data** | `.venv/bin/notebooklm download mind-map` / `download report` |

---

## 🎯 3. Current Progress & Next Steps

### Completed
- [x] Researched `notebooklm-py` capabilities and limitations.
- [x] Installed `notebooklm-py[browser]` in `.venv`.
- [x] Configured Playwright Chromium binaries.
- [x] Successfully authenticated `piratepiyush579@gmail.com`.
- [x] Logged session state to workspace memory graph (`Session Activity Log`).

### Pending / Next Session Actions
- [ ] Create initial notebook: `DSA Topic 0 - Fundamentals`.
- [ ] Add sources: `00_fundamentals/README.md`, local notes, and curated YouTube URLs for Big-O / Recursion.
- [ ] Test flag-triggered CLI queries (`.venv/bin/notebooklm ask`) during tutoring turns.
