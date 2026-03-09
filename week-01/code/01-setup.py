"""
Episode 1 - Demo 1: Environment Setup
LangChain Agent Mastery | Medium Course

Run: uv run python week-01/code/01_setup.py

Prerequisites:
  uv sync          # installs all dependencies from pyproject.toml
  cp .env.example .env  # add your API keys
"""

# ============================================================
# STEP 1: Verify installed packages
# ============================================================
# All dependencies are managed via pyproject.toml
# Install with: uv sync

import langchain
import langchain_core
print(f"✅ LangChain Core:  {langchain_core.__version__}")
print(f"✅ LangChain:       {langchain.__version__}")

# ============================================================
# STEP 2: Load API keys from .env file
# ============================================================
from dotenv import load_dotenv
load_dotenv()

# Your .env file should contain:
# OPENAI_API_KEY=sk-...
# ANTHROPIC_API_KEY=sk-ant-...(optional)
# LANGCHAIN_TRACING_V2=true        (optional)
# LANGCHAIN_API_KEY=ls__...         (optional)
# LANGCHAIN_PROJECT=langchain-mastery (optional)

# ============================================================
# STEP 3: Verify API connections
# ============================================================
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

# # Test OpenAI
# llm_openai = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# response = llm_openai.invoke("Say 'Hello from GPT!' in exactly 4 words")
# print(f"\n🟢 OpenAI:    {response.content}")

# Test Anthropic
llm_claude = ChatAnthropic(model="claude-sonnet-4-20250514", temperature=0)
response = llm_claude.invoke("Say 'Hello from Claude!' in exactly 4 words")
print(f"🟣 Anthropic: {response.content}")

# ============================================================
# STEP 4: Verify LangSmith (optional but recommended)
# ============================================================
import os

if os.environ.get("LANGCHAIN_TRACING_V2") == "true":
    print(f"\n🔍 LangSmith: enabled (project: {os.environ.get('LANGCHAIN_PROJECT', 'default')})")
else:
    print("\n⬜ LangSmith: not configured (optional — add keys to .env to enable)")

print("\n🎉 Environment ready! Let's build some agents.")