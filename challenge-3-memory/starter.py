"""
Challenge 3: Agent with Persistent Memory
Give your agent memory that survives restarts using FAISS.
Model: Amazon Nova Pro via Bedrock

Instructions:
  1. Fill in the TODO sections below
  2. Run: python starter.py
  3. Store some facts, then quit and restart to verify persistence
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent
from strands_tools import mem0_memory

MODEL = "us.amazon.nova-pro-v1:0"


# ============================================================
# Create Agent with mem0_memory Tool
# ============================================================
# mem0_memory uses FAISS to store facts as vectors locally
# The agent automatically decides when to store vs recall memories
agent = Agent(
    model=MODEL,
    tools=[mem0_memory],
    system_prompt=(
        "You are a helpful assistant with persistent memory. "
        "When users tell you to remember something, store it using your memory tool. "
        "When users ask about stored information, recall it from memory. "
        "Be friendly and conversational."
    )
)


# ============================================================
# Interactive Loop — Chat with the Memory Agent
# ============================================================

print("🧠 Memory Agent Ready!")
print("Try: 'Remember that my name is [your name] and I love [food]'")
print("Then: 'What's my name and what food do I like?'")
print("Type 'quit' to exit.\n")

while True:
    try:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Bye! 👋")
            break

        # Send user input to the agent and print the response
        response = agent(user_input)
        print(f"Agent: {response}\n")

    except KeyboardInterrupt:
        print("\nBye! 👋")
        break

print("\n✅ Challenge 3 complete!")
