# LangChain in 2025: The New Architecture That Changed Everything

*Part 1 of the LangChain Agent Mastery series — a free course on building production AI agents*

---

If you learned LangChain in 2023, forget most of what you know. The framework has been completely rebuilt from the ground up — new package structure, new composition syntax, new agent framework. If you're still importing from `langchain.llms` or using `LLMChain`, all of that is deprecated.

In this article, I'll walk you through the new architecture, explain *why* it changed, and get you set up with a modern development environment. By the end, you'll have a working setup with both OpenAI and Anthropic, ready to build agents.

## Why LangChain Needed a Rewrite

In early 2023, LangChain was a single monolithic package. You'd install `langchain` and get *everything* — models, chains, agents, vector stores, document loaders — all bundled together in one giant package.

This created three major problems:

**Dependency hell.** Every time one integration updated (say, the OpenAI SDK), the entire LangChain package needed a release. Dependencies conflicted constantly, and a simple upgrade could break your project.

**Tight coupling.** Swapping from OpenAI to Anthropic meant rewriting chunks of your application. The abstractions leaked — your code was written *for* a specific provider, not *with* a general interface.

**Import bloat.** Even if you only used OpenAI and a simple chain, you were installing packages for dozens of integrations you'd never touch.

The LangChain team recognized these issues and, starting in late 2023, embarked on a complete architectural overhaul.

## The New Modular Architecture

Here's how LangChain v0.2+ is structured. Think of it as a layered stack:

```
┌─────────────────────────────────────────────────┐
│                YOUR APPLICATION                  │
├─────────────────────────────────────────────────┤
│  LangGraph          │  LangChain                │
│  (Agent framework)  │  (Chains & retrieval)     │
├─────────────────────┴───────────────────────────┤
│              langchain-core                      │
│  (LCEL, messages, prompts, output parsers)       │
├─────────────────────────────────────────────────┤
│  langchain-openai │ langchain-anthropic │ ...    │
│           (Provider integrations)                │
├─────────────────────────────────────────────────┤
│  LangSmith (Observability & evaluation)          │
└─────────────────────────────────────────────────┘
```

Let me explain each layer:

### Layer 1: `langchain-core`

This is the heart of everything. It contains:

- **LCEL** (LangChain Expression Language) — the pipe operator syntax for composing components
- **Message types** — `HumanMessage`, `AIMessage`, `SystemMessage`
- **Prompt templates** — `ChatPromptTemplate` and friends
- **Output parsers** — extract structured data from LLM responses
- **The Runnable interface** — the universal API that every component implements

If you understand `langchain-core`, you understand LangChain. Everything else builds on top of it.

### Layer 2: Provider Integrations

Each LLM provider has its own package:

```python
# Install ONLY what you use
uv add langchain-openai      # OpenAI / Azure OpenAI
uv add langchain-anthropic   # Anthropic Claude
uv add langchain-google-genai # Google Gemini
uv add langchain-ollama      # Local models (Llama, Mistral)
uv add langchain-community   # Community integrations
```

This is the key change: **you only install what you need.** Using OpenAI? Install `langchain-openai`. Using a local model with Ollama? Install `langchain-ollama`. No bloat.

### Layer 3: LangChain + LangGraph

On top of core and providers sit two frameworks:

- **LangChain** — for chains, retrieval (RAG), and standard workflows
- **LangGraph** — for building stateful agents with graphs, conditional branching, and human-in-the-loop

These are separate packages. You can use `langchain-core` and a provider package without either of them for simple use cases.

### Layer 4: LangSmith

The observability layer. It provides tracing, evaluation, and debugging for your LLM applications. It's optional but *extremely* valuable — you can see exactly what prompts are sent, what responses come back, how long each step takes, and how much it costs.

## The Old Way vs. The New Way

Let me show you the concrete difference in code:

```python
# ❌ THE OLD WAY (deprecated)
from langchain.llms import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

llm = OpenAI(model_name="text-davinci-003")
prompt = PromptTemplate(template="Explain {topic}")
chain = LLMChain(llm=llm, prompt=prompt)
result = chain.run(topic="AI agents")
```

```python
# ✅ THE NEW WAY (v0.2+)
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(model="gpt-4o-mini")
prompt = ChatPromptTemplate.from_template("Explain {topic}")
chain = prompt | llm | StrOutputParser()
result = chain.invoke({"topic": "AI agents"})
```

Notice the differences:

1. **Imports are modular** — `langchain_openai` instead of `langchain.llms`
2. **Chat models are default** — `ChatOpenAI` instead of `OpenAI`
3. **LCEL pipe syntax** — `prompt | llm | parser` instead of `LLMChain`
4. **Explicit invocation** — `.invoke()` instead of `.run()`

Less code, clearer intent, and infinitely more composable. The pipe syntax is what we'll master in the next article.

## Setting Up Your Environment

Let's get a working environment set up. I'll show you both OpenAI and Anthropic so you can use whichever you prefer throughout this course.

### Step 1: Create a project

We'll use **uv** — the blazing-fast Python package manager written in Rust. If you don't have it yet, install it first:

```bash
# Install uv (one-time setup)
curl -LsSf https://astral.sh/uv/install.sh | sh   # macOS/Linux
# or: powershell -c "irm https://astral.sh/uv/install.ps1 | iex"  # Windows
```

Now create your project:

```bash
uv init langchain-mastery && cd langchain-mastery
```

This creates a `pyproject.toml`, `.python-version`, and a virtual environment automatically. No manual `venv` setup needed — uv handles it for you.

### Step 2: Install packages

```bash
# Core (always needed)
uv add langchain langchain-core

# LLM providers (install what you'll use)
uv add langchain-openai langchain-anthropic

# Agent framework + observability
uv add langgraph langsmith

# Utility
uv add python-dotenv
```

Notice how fast that was? uv resolves and installs dependencies in seconds, not minutes. It also automatically locks your versions in `uv.lock` so your project is reproducible.

### Step 3: Set up API keys

Create a `.env` file in your project root:

```
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your-key-here
LANGCHAIN_PROJECT=langchain-mastery
```

### Step 4: Verify everything works

Create a file called `verify.py`:

```python
import langchain_core
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

print(f"LangChain Core: {langchain_core.__version__}")

# Test OpenAI
llm_openai = ChatOpenAI(model="gpt-4o-mini", temperature=0)
response = llm_openai.invoke("Say 'Hello from GPT' in 4 words")
print(f"OpenAI: {response.content}")

# Test Anthropic
llm_claude = ChatAnthropic(model="claude-sonnet-4-20250514", temperature=0)
response = llm_claude.invoke("Say 'Hello from Claude' in 4 words")
print(f"Anthropic: {response.content}")
```

Run it with uv:

```bash
uv run verify.py
```

No need to activate a virtual environment — `uv run` automatically uses the project's venv. If both providers respond, you're ready to go.

## The Provider Swap Superpower

Here's something beautiful about the new architecture — you can swap LLM providers with a single line change:

```python
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def get_llm(provider="openai"):
    """Swap providers without changing any other code."""
    if provider == "openai":
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    elif provider == "anthropic":
        return ChatAnthropic(model="claude-sonnet-4-20250514", temperature=0)

# This chain works with ANY provider
prompt = ChatPromptTemplate.from_template("Explain {topic} in one sentence.")
chain = prompt | get_llm("openai") | StrOutputParser()

# Change "openai" to "anthropic" — nothing else changes
result = chain.invoke({"topic": "vector databases"})
print(result)
```

This is the power of the modular architecture. Your application logic is decoupled from your provider choice. In production, you can A/B test providers, fall back to alternatives when one is down, or switch entirely without touching your chain logic.

## What's Coming Next

Now that you understand the architecture and have a working environment, the next article dives deep into **LCEL — the pipe operator that replaces everything.** We'll cover invoke, stream, batch, parallel execution, and custom functions in chains.

This is the single most important concept in modern LangChain. Don't skip it.

---

*This is Part 1 of the **LangChain Agent Mastery** series. Follow along to build production AI agents from scratch.*

*→ Next: [LCEL Masterclass: The Pipe Operator That Replaces Everything](#)*