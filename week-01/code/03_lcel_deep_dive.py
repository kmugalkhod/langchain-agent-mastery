"""
Episode 1 - Demo 3: LCEL (LangChain Expression Language) Deep Dive
LangChain Agent Mastery | Medium Course

Run: uv run python week-01/code/03_lcel_deep_dive.py

KEY POINT: LCEL replaces the old Chain classes with composable pipe syntax.
"""

from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic


# Change this to switch providers — all demos below work with either
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

llm = ChatAnthropic(model="claude-sonnet-4-20250514", temperature=0)

# ============================================================
# PART 1: The Pipe Operator - Your New Best Friend
# ============================================================

# OLD WAY (v0.1):
# chain = LLMChain(llm=llm, prompt=prompt)  # ❌ Deprecated
# result = chain.run(topic="AI")

# NEW WAY (LCEL):
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in one sentence for a senior developer."
)

# The pipe (|) operator chains components together
chain = prompt | llm | StrOutputParser()

result = chain.invoke({"topic": "LCEL"})
print("📝 Simple chain result:")
print(f"   {result}\n")

# ============================================================
# PART 2: What's Actually Happening Under the Hood
# ============================================================

# Each component is a "Runnable" with .invoke(), .stream(), .batch()
# The pipe operator connects: output of left → input of right

# Let's trace each step:

print("🔍 Step-by-step trace:")

# Step 1: Prompt formats the template
step1 = prompt.invoke({"topic": "LCEL"})
print(f"   Step 1 (Prompt):  {step1.messages[0].content}")


# Step 2: LLM generates response
step2 = llm.invoke(step1)
print(f"   Step 2 (LLM):     {step2.content[:80]}...")

# Step 3: Parser extracts string
step3 = StrOutputParser().invoke(step2)
print(f"   Step 3 (Parser):  {step3[:80]}...\n")

# ============================================================
# PART 3: Streaming - Why LCEL is Powerful
# ============================================================

print("🌊 Streaming (token by token):")
for chunk in chain.stream({"topic": "vector databases"}):
    print(chunk, end="", flush=True)
print("\n")

# ============================================================
# PART 4: Batch Processing
# ============================================================

topics = [
    {"topic": "RAG"},
    {"topic": "embeddings"},
    {"topic": "prompt engineering"},
]

print("⚡ Batch processing (3 requests in parallel):")
results = chain.batch(topics)
for topic, result in zip(topics, results):
    print(f"   {topic['topic']}: {result[:60]}...")


# ============================================================
# PART 5: RunnableParallel - Fan Out & Combine
# ============================================================

print("\n🔀 Parallel execution:")

# Run multiple chains at once and combine results

analysis_chain = RunnableParallel(
    summary = ChatPromptTemplate.from_template(
        "Summarize {topic} in 10 words"
    ) | llm | StrOutputParser(),

    difficulty = ChatPromptTemplate.from_template(
        "Rate the learning difficulty of {topic} as : Easy, Medium, or Hard. Reply with just word"
    ) | llm | StrOutputParser(),

    prerequisites = ChatPromptTemplate.from_template(
        "List 2 prerequisites for learning {topic}. Be very brief"
    ) | llm | StrOutputParser(),
)

result = analysis_chain.invoke({"topic": "LangGraph"})

print(f"   Summary:       {result['summary']}")
print(f"   Difficulty:    {result['difficulty']}")
print(f"   Prerequisites: {result['prerequisites']}")


# ============================================================
# PART 6: RunnableLambda - Custom Functions in Chains
# ============================================================

print("\n🔧 Custom functions in chains:")

def word_count(text: str) -> dict:
    """
    Custom function that adds metadata
    """

    return {
        "text" : text,
        "word_count" : len(text.split()),
        "char_count" : len(text)
    }

enriched_chain = (
    ChatPromptTemplate.from_template("Explain {topic} briefly")
    | llm 
    | StrOutputParser()
    | RunnableLambda(word_count)
)

result =  enriched_chain.invoke({"topic": "neural networks"})
print(f"   Text:       {result['text'][:60]}...")
print(f"   Words:      {result['word_count']}")
print(f"   Characters: {result['char_count']}")

# ============================================================
# PART 7: Chaining Multiple LLM Calls
# ============================================================

print("\n🔗 Multi-step chain (generate → critique → improve):")

generate = ChatPromptTemplate.from_template(
    "Write a one-line Python tip about {topic}"
) | llm | StrOutputParser()

critique = ChatPromptTemplate.from_template(
    "Critique this python tip and suggest an improvement : \n{tip}"
) | llm | StrOutputParser()

full_chain = (
    {"tip" : generate , "topic" : RunnablePassthrough()}
    | RunnableLambda(lambda x : {"tip" : x["tip"]}) 
    | critique
)

result = full_chain.invoke({"topic": "error handling"})
print(f"   {result}...")

print("\n✅ LCEL demo complete! Every component is composable, streamable, and batchable.")