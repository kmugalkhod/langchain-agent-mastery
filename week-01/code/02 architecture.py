"""
Episode 1 - Demo 2: LangChain v0.2+ Architecture
LangChain Agent Mastery | Medium Course

Run: uv run python week-01/code/02_architecture.py

KEY POINT: LangChain is now MODULAR - you only install what you need.
"""

from dotenv import load_dotenv
load_dotenv()

# ============================================================
# THE OLD WAY (v0.1) - Don't do this anymore!
# ============================================================
# from langchain.llms import OpenAI           # ❌ Deprecated
# from langchain.chat_models import ChatOpenAI # ❌ Deprecated
# from langchain.agents import initialize_agent # ❌ Deprecated

# ============================================================
# THE NEW WAY (v0.2+) - Modular imports
# ============================================================

# CORE: The foundation - always needed

from langchain_core.messages import HumanMessage, AIMessage,SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser

from langchain_anthropic import ChatAnthropic 

# from langchain_google_genai import ...       # uv add langchain-google-genai
# from langchain_openai import ChatOpenAI      # uv add langchain-openai
# from langchain_ollama import ChatOllama      # uv add langchain-ollama

# COMMUNITY: Third-party integrations
# from langchain_community.tools import TavilySearchResults
# from langchain_community.vectorstores import FAISS

# ============================================================
# Architecture Overview (show as diagram in slides)
# ============================================================


"""
┌─────────────────────────────────────────────────┐
│                 YOUR APPLICATION                 │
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
"""


# ============================================================
# Demo: The modularity in action
# ============================================================

# You can swap providers with ONE line change

def get_llm(provider="openai"):
    """Swap LLM providers without changing any other code."""
    print(provider)
    if provider == "openai":
        return ChatOpenAI(model = "gpt-4o-mini", temperature=0)
    elif provider == "anthropic":
        return ChatAnthropic(model = "claude-sonnet-4-20250514", temperature= 0)
    elif provider == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model="llama3.1")


llm = get_llm(provider="anthropic")

messages = [
    SystemMessage(content="You are a helpful coding assistant."),
    HumanMessage(content="What's the best way to handle errors in Python? One sentence."),
]

response = llm.invoke(messages)

print(f"Response: {response.content}")

# Inspect the full metadata to see available keys
meta = response.response_metadata

print(f"\nModel: {meta.get('model_name', meta.get('model', 'N/A'))}")

# OpenAI uses 'token_usage', Anthropic uses 'usage'
token_usage = meta.get('token_usage') or meta.get('usage', {})
if token_usage:
    # OpenAI keys: prompt_tokens, completion_tokens, total_tokens
    # Anthropic keys: input_tokens, output_tokens
    input_t = token_usage.get('prompt_tokens', token_usage.get('input_tokens', 0))
    output_t = token_usage.get('completion_tokens', token_usage.get('output_tokens', 0))
    total_t = token_usage.get('total_tokens', input_t + output_t)
    print(f"Tokens — input: {input_t}, output: {output_t}, total: {total_t}")
else:
    print(f"Token usage: not found → keys: {list(meta.keys())}")


# Streaming

print("---------------------------------Streaming---------------------------------------------")


llm1 = get_llm(provider="anthropic")
# print(f"\n🌊 anthropic : ", end="")


for chunk in llm1.stream("What is LangChain in 5 words?"):
    # Only print actual text — some chunks carry metadata, not content
    if isinstance(chunk.content, str) and chunk.content:
        print(chunk.content, end="", flush=True)
    last_chunk = chunk

# Token usage arrives in the last chunk's response_metadata
usage_meta = getattr(last_chunk, 'usage_metadata', None)
if usage_meta:
    input_t = usage_meta.get('input_tokens', 0)
    output_t = usage_meta.get('output_tokens', 0)
    total_t = usage_meta.get('total_tokens', input_t + output_t)
    print(f"\n   📊 Tokens — input: {input_t}, output: {output_t}, total: {total_t}")
else:
    print(f"\n   📊 Token usage not available in stream for {provider}")


# print("\n✅ Architecture demo complete! Same code, any provider, invoke or stream.")