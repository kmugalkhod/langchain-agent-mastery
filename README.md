<p align="center">
  <img src="assets/banner.png" alt="LangChain Agent Mastery Banner" width="100%" />
</p>

<h1 align="center">🤖 LangChain Agent Mastery</h1>

<p align="center">
  <strong>A free, comprehensive course on building production AI agents with LangChain, LangGraph & LangSmith</strong>
</p>

<p align="center">
  <a href="#-quick-start"><img src="https://img.shields.io/badge/Quick_Start-green?style=for-the-badge" alt="Quick Start" /></a>
  <a href="#-course-modules"><img src="https://img.shields.io/badge/22_Episodes-blue?style=for-the-badge" alt="22 Episodes" /></a>
  <a href="#-articles-on-medium"><img src="https://img.shields.io/badge/Read_on-Medium-black?style=for-the-badge&logo=medium" alt="Medium" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.11+-blue?logo=python&logoColor=white" alt="Python 3.11+" />
  <img src="https://img.shields.io/badge/LangChain-v0.2+-teal?logo=chainlink&logoColor=white" alt="LangChain v0.2+" />
  <img src="https://img.shields.io/badge/LangGraph-latest-purple" alt="LangGraph" />
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License" />
  <img src="https://img.shields.io/github/stars/YOUR_USERNAME/langchain-agent-mastery?style=social" alt="GitHub Stars" />
</p>

---

## 🎯 What Is This?

This is a **free, open-source course** that takes you from LangChain fundamentals to building production-ready multi-agent systems. Each module includes a Medium article explaining the concepts and working Python code you can run immediately.

**You will build 7 real projects:**

| # | Project | What It Does |
|---|---------|-------------|
| 1 | Research Assistant | Searches the web, summarizes findings, cites every source |
| 2 | Customer Support Chatbot | Context-aware bot with memory, escalation & handoffs |
| 3 | Private Document Q&A | RAG pipeline over PDFs, web pages & docs with citations |
| 4 | Multi-Source Routing Agent | Routes queries across docs, databases & the web automatically |
| 5 | Plan-and-Execute Agent | Breaks tasks into steps, executes with human approval gates |
| 6 | Content Creation Pipeline | 4 agents collaborate: research → write → review → publish |
| 7 | **Capstone: Full-Stack Agent System** | RAG + Tools + Multi-Agent + LangGraph — deployed to production |

---

## ⚡ Quick Start

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (blazing-fast Python package manager)
- API key for at least one LLM provider ([OpenAI](https://platform.openai.com/api-keys) or [Anthropic](https://console.anthropic.com/))

### Setup

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/langchain-agent-mastery.git
cd langchain-agent-mastery

# 2. Install all dependencies
uv sync

# 3. Set up your API keys
cp .env.example .env
# Edit .env and add your keys

# 4. Verify everything works
uv run python week-01/code/01_setup.py
```

You should see:

```
✅ LangChain Core:  0.2.x
✅ LangChain:       0.2.x

🟢 OpenAI:    Hello from GPT!
🟣 Anthropic: Hello from Claude!

🎉 Environment ready! Let's build some agents.
```

### Alternatively, run any single file

```bash
# Run a specific demo
uv run python week-01/code/03_lcel_deep_dive.py

# Or run a project
uv run python week-03/project/research_assistant.py
```

---

## 📚 Course Modules

### Week 1–2: Foundations

> *Master the building blocks every LangChain agent is built on.*

| Ep | Article | Code | Key Concepts |
|----|---------|------|-------------|
| 1 | [LangChain Architecture](articles/01_architecture.md) | [`01_setup.py`](week-01/code/01_setup.py), [`02_architecture.py`](week-01/code/02_architecture.py) | Modular packages, layered stack, uv setup |
| 2 | [LCEL Masterclass](articles/02_lcel_deep_dive.md) | [`03_lcel_deep_dive.py`](week-01/code/03_lcel_deep_dive.py) | Pipe operator, stream, batch, parallel |
| 3 | [Chains vs Agents vs Graphs](articles/03_chains_vs_agents_vs_graphs.md) | [`04_chains_vs_agents_vs_graphs.py`](week-01/code/04_chains_vs_agents_vs_graphs.py) | Decision framework, when to use what |
| 4 | [Chat Models](articles/04_chat_models.md) | [`05_chat_models.py`](week-01/code/05_chat_models.py) | OpenAI, Anthropic, local, streaming |
| 5 | [Prompt Engineering](articles/05_prompt_engineering.md) | [`06_prompt_templates.py`](week-01/code/06_prompt_templates.py) | Templates, few-shot, 5 production patterns |
| 6 | [Output Parsers](articles/06_output_parsers.md) | [`07_output_parsers.py`](week-01/code/07_output_parsers.py) | JSON, Pydantic, structured output |

### Week 3–4: Tool-Using Agents & Memory

> *Build agents that reason, use tools, and remember conversations.*

| Ep | Topic | Code | Key Concepts |
|----|-------|------|-------------|
| 7 | Your First AI Agent | `week-03/code/` | ReAct pattern, @tool, AgentExecutor |
| 8 | Advanced Tools & Error Handling | `week-03/code/` | Pydantic schemas, retries, fallbacks |
| 9 | 🔨 **PROJECT: Research Assistant** | `week-03/project/` | Web search + summarization + citations |
| 10 | Memory & Chat History | `week-04/code/` | Buffer, summary, persistent memory (Redis) |
| 11 | 🔨 **PROJECT: Support Chatbot** | `week-04/project/` | Persona design, escalation, multi-turn |

### Week 5–6: RAG (Retrieval-Augmented Generation)

> *Build knowledge systems that answer questions from your private documents.*

| Ep | Topic | Code | Key Concepts |
|----|-------|------|-------------|
| 12 | RAG From Scratch | `week-05/code/` | Loaders, splitters, embeddings, chunking |
| 13 | Vector Stores Deep Dive | `week-05/code/` | Chroma, Pinecone, FAISS, retriever types |
| 14 | Advanced RAG | `week-05/code/` | Parent-doc, multi-query, re-ranking |
| 15 | 🔨 **PROJECT: Document Q&A** | `week-05/project/` | End-to-end RAG with conversational memory |

### Week 7–8: Agentic RAG & LangGraph

> *Agents that decide when to retrieve, with stateful graph workflows.*

| Ep | Topic | Code | Key Concepts |
|----|-------|------|-------------|
| 16 | Agentic RAG | `week-07/code/` | Agent-controlled retrieval, corrective RAG |
| 17 | 🔨 **PROJECT: Multi-Source Agent** | `week-07/project/` | Docs + Web + SQL routing |
| 18 | LangGraph 101 | `week-08/code/` | Nodes, edges, state, conditional branching |
| 19 | Human-in-the-Loop & Streaming | `week-08/code/` | Checkpoints, approval gates, persistence |
| 20 | 🔨 **PROJECT: Plan-and-Execute Agent** | `week-08/project/` | Task decomposition with human approval |

### Week 9–10: Multi-Agent Systems & Production

> *Build agent teams and ship them to production.*

| Ep | Topic | Code | Key Concepts |
|----|-------|------|-------------|
| 21 | Multi-Agent Systems | `week-09/code/` | Supervisor pattern, handoffs, shared state |
| 22 | 🔨 **PROJECT: Content Pipeline** | `week-09/project/` | Research → Write → Review → Publish |
| 23 | LangSmith & Deployment | `week-10/code/` | Tracing, evaluation, LangServe, FastAPI |
| 24 | Advanced Patterns | `week-10/code/` | Self-reflection, code agents, MCP |

### Week 11: Capstone

> *Everything combined into one production system.*

| Ep | Topic | Code | Key Concepts |
|----|-------|------|-------------|
| 25 | 🏆 **CAPSTONE Part 1: Architecture** | `capstone/` | System design, RAG + tools + multi-agent |
| 26 | 🏆 **CAPSTONE Part 2: Build & Deploy** | `capstone/` | Implementation, LangSmith, deployment |

---

## 📖 Articles on Medium

Each episode has a companion Medium article with detailed explanations, diagrams, and context that goes beyond code comments.

**Series:** [LangChain Agent Mastery on Medium](https://medium.com/@YOUR_USERNAME/list/langchain-agent-mastery)

| # | Article | Status |
|---|---------|--------|
| 1 | [LangChain in 2025: The New Architecture That Changed Everything](https://medium.com/@YOUR_USERNAME/langchain-in-2025) | ✅ Published |
| 2 | LCEL Masterclass: The Pipe Operator That Replaces Everything | 🚧 Coming Soon |
| 3 | Chains vs Agents vs Graphs: The Only Decision Framework You Need | 🚧 Coming Soon |
| 4 | Chat Models in LangChain: OpenAI, Claude & Beyond | 🚧 Coming Soon |
| 5 | Prompt Engineering with LangChain Templates | 🚧 Coming Soon |
| 6 | Output Parsers: Getting Structured Data from LLMs | 🚧 Coming Soon |
| 7–26 | *Follow on Medium for updates* | 📅 Upcoming |

---

## 🗂️ Repository Structure

```
langchain-agent-mastery/
├── README.md
├── pyproject.toml              # Project config & dependencies
├── uv.lock                     # Locked dependency versions
├── .env.example                # Template for API keys
├── .gitignore
│
├── articles/                   # Medium article source (Markdown)
│   ├── 01_architecture.md
│   ├── 02_lcel_deep_dive.md
│   ├── 03_chains_vs_agents_vs_graphs.md
│   ├── 04_chat_models.md
│   ├── 05_prompt_engineering.md
│   └── 06_output_parsers.md
│
├── week-01/                    # Foundations (Architecture, LCEL, Models)
│   └── code/
│       ├── 01_setup.py                         # Ep 1: Environment setup
│       ├── 02_architecture.py                  # Ep 1: Modular architecture demo
│       ├── 03_lcel_deep_dive.py                # Ep 2: LCEL pipe operator
│       ├── 04_chains_vs_agents_vs_graphs.py    # Ep 3: Pattern comparison
│       ├── 05_chat_models.py                   # Ep 4: Chat models & providers
│       ├── 06_prompt_templates.py              # Ep 5: Prompt engineering
│       └── 07_output_parsers.py                # Ep 6: Structured output
│
├── week-03/                    # Tool-Using Agents
│   ├── code/
│   └── project/                # Research Assistant
│
├── week-04/                    # Memory & Conversational AI
│   ├── code/
│   └── project/                # Support Chatbot
│
├── week-05/                    # RAG
│   ├── code/
│   └── project/                # Document Q&A
│
├── week-07/                    # Agentic RAG & LangGraph
│   ├── code/
│   └── project/                # Multi-Source Agent
│
├── week-08/                    # LangGraph Advanced
│   ├── code/
│   └── project/                # Plan-and-Execute Agent
│
├── week-09/                    # Multi-Agent Systems
│   ├── code/
│   └── project/                # Content Pipeline
│
├── week-10/                    # Production & Advanced
│   └── code/
│
├── capstone/                   # Full-Stack Agent System
│
├── assets/                     # Images, diagrams, banners
│   ├── banner.png
│   └── architecture.drawio
│
└── docs/                       # Course planning docs
    ├── production_plan.docx
    └── seo_plan.docx
```

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|-------------|
| **Core Framework** | LangChain v0.2+, LangGraph, LangSmith |
| **Language** | Python 3.11+ |
| **Package Manager** | [uv](https://docs.astral.sh/uv/) |
| **LLM Providers** | OpenAI (GPT-4o), Anthropic (Claude Sonnet), Ollama (local) |
| **Vector Stores** | Chroma, FAISS, Pinecone |
| **Databases** | Redis (memory), PostgreSQL (persistence) |
| **Deployment** | FastAPI, LangServe, Docker |
| **Observability** | LangSmith |

---

## ⚙️ Environment Setup (Detailed)

### 1. Install uv

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Verify
uv --version
```

### 2. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/langchain-agent-mastery.git
cd langchain-agent-mastery
uv sync
```

### 3. Configure API keys

```bash
cp .env.example .env
```

Edit `.env` with your keys:

```env
# Required: At least one LLM provider
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here

# Optional: LangSmith observability (free tier available)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your-key-here
LANGCHAIN_PROJECT=langchain-agent-mastery

# Optional: For RAG episodes
# PINECONE_API_KEY=your-key-here
```

**Where to get API keys:**

| Provider | URL | Free Tier? |
|----------|-----|-----------|
| OpenAI | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | $5 credit for new accounts |
| Anthropic | [console.anthropic.com](https://console.anthropic.com/) | $5 credit for new accounts |
| LangSmith | [smith.langchain.com](https://smith.langchain.com/) | Yes — free tier available |
| Ollama | [ollama.ai](https://ollama.ai/) | Fully free & local |

### 4. Verify

```bash
uv run python week-01/code/01_setup.py
```

### 5. Run any demo

```bash
# Run a specific file
uv run python week-01/code/03_lcel_deep_dive.py

# Run with a different provider
PROVIDER=anthropic uv run python week-01/code/02_architecture.py
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Found a bug or typo?

Open an [issue](https://github.com/YOUR_USERNAME/langchain-agent-mastery/issues) with:
- Which file has the problem
- What's wrong
- What it should be

### Want to improve an article or code example?

1. Fork the repo
2. Create a branch: `git checkout -b fix/lcel-streaming-example`
3. Make your changes
4. Run the code to verify: `uv run python <your-file>`
5. Submit a PR with a clear description

### Want to add a translation?

We'd love translations! Create a folder like `articles/es/` (for Spanish) or `articles/hi/` (for Hindi) and submit a PR.

### Contribution guidelines

- All code must run successfully with `uv run`
- Keep code comments educational — explain *why*, not just *what*
- Follow existing file naming conventions
- Test with both OpenAI and Anthropic when possible

---

## 📊 Learning Path

Not sure where to start? Here's a guide based on your experience level:

### 🟢 "I'm new to LangChain"

Start from Episode 1 and go in order. Each episode builds on the previous one.

```
Week 1-2 (Foundations) → Week 3-4 (Agents) → Week 5-6 (RAG) → ...
```

### 🟡 "I've used LangChain before but it's outdated"

Start with Episodes 1-3 to understand the new architecture, then jump to whatever interests you most.

```
Ep 1 (Architecture) → Ep 2 (LCEL) → Ep 3 (Decision Framework) → Pick your track
```

### 🔴 "I want to build agents NOW"

Jump to Week 3 (Tool-Using Agents) or Week 7 (LangGraph). Reference earlier episodes if you hit unfamiliar concepts.

```
Ep 7 (First Agent) → Ep 18 (LangGraph) → Ep 21 (Multi-Agent) → Capstone
```

---

## ❓ FAQ

<details>
<summary><strong>Do I need both OpenAI and Anthropic API keys?</strong></summary>

No — one is enough. The code shows both providers, but you can use either. If you want to avoid API costs entirely, install [Ollama](https://ollama.ai/) and use local models for free.
</details>

<details>
<summary><strong>How much will the API calls cost?</strong></summary>

Most demos use `gpt-4o-mini` which costs ~$0.15 per million input tokens. Running all Week 1 code costs less than $0.10. Projects in later weeks may cost $0.50–$2.00 each depending on usage.
</details>

<details>
<summary><strong>Can I use this course to learn LangChain for my job?</strong></summary>

Absolutely. The code is production-grade, not toy examples. The capstone project is designed to be portfolio-worthy. Many patterns (provider factory, error handling, structured output) are taken directly from production applications.
</details>

<details>
<summary><strong>Why uv instead of pip?</strong></summary>

uv is 10-100x faster than pip, creates reproducible lockfiles by default, handles virtual environments automatically, and is quickly becoming the standard for modern Python development. If you prefer pip, you can run `pip install -r requirements.txt` instead — a `requirements.txt` is generated from `pyproject.toml` for compatibility.
</details>

<details>
<summary><strong>I'm getting an error. What should I do?</strong></summary>

1. Check that your `.env` file has valid API keys
2. Run `uv sync` to ensure all dependencies are installed
3. Check the [Issues](https://github.com/YOUR_USERNAME/langchain-agent-mastery/issues) tab — someone may have hit the same problem
4. Open a new issue with the error message and which file you were running
</details>

<details>
<summary><strong>Can I use this content for my own course/blog?</strong></summary>

Yes! This is MIT licensed. You can use, modify, and redistribute the code. If you use the articles, please credit this repo. A star ⭐ is always appreciated.
</details>

---

## 📈 Progress Tracker

Use this to track your progress through the course:

- [ ] **Week 1-2: Foundations**
  - [ ] Ep 1: Architecture — ran `01_setup.py`, `02_architecture.py`
  - [ ] Ep 2: LCEL — ran `03_lcel_deep_dive.py`, built my own chain
  - [ ] Ep 3: Chains vs Agents vs Graphs — ran `04_chains_vs_agents_vs_graphs.py`
  - [ ] Ep 4: Chat Models — ran `05_chat_models.py`, tested streaming
  - [ ] Ep 5: Prompts — ran `06_prompt_templates.py`, built a few-shot prompt
  - [ ] Ep 6: Output Parsers — ran `07_output_parsers.py`, built a Pydantic extractor
- [ ] **Week 3-4: Agents & Memory**
  - [ ] Ep 7-8: Built first agent with custom tools
  - [ ] Ep 9: 🔨 Completed Research Assistant project
  - [ ] Ep 10-11: 🔨 Completed Support Chatbot project
- [ ] **Week 5-6: RAG**
  - [ ] Ep 12-14: Built RAG pipeline from scratch
  - [ ] Ep 15: 🔨 Completed Document Q&A project
- [ ] **Week 7-8: Agentic RAG & LangGraph**
  - [ ] Ep 16-17: 🔨 Completed Multi-Source Agent
  - [ ] Ep 18-20: 🔨 Completed Plan-and-Execute Agent
- [ ] **Week 9-10: Multi-Agent & Production**
  - [ ] Ep 21-22: 🔨 Completed Content Pipeline
  - [ ] Ep 23-24: Deployed with LangSmith observability
- [ ] **Week 11: Capstone**
  - [ ] Ep 25-26: 🏆 Built and deployed Full-Stack Agent System

---

## ⭐ Star History

If this course helped you, give it a star! It helps others discover it.

[![Star History Chart](https://api.star-history.com/svg?repos=YOUR_USERNAME/langchain-agent-mastery&type=Date)](https://star-history.com/#YOUR_USERNAME/langchain-agent-mastery&Date)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE) — use it however you want.

---

<p align="center">
  <strong>Built with ❤️ for the AI developer community</strong>
  <br/>
  <a href="https://medium.com/@YOUR_USERNAME">Follow on Medium</a> •
  <a href="https://twitter.com/YOUR_HANDLE">Follow on Twitter/X</a> •
  <a href="https://github.com/YOUR_USERNAME/langchain-agent-mastery/issues">Report Issue</a>
</p>