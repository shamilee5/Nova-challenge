"""
Challenge 1: Your First AI Agent
Build a simple agent using Strands SDK + Ollama (runs locally!)

Instructions:
  1. Fill in the TODO sections below
  2. Run: python starter.py
  3. Make sure 'ollama serve' is running in another terminal
"""

# Import Agent from strands
from strands import Agent

# Import OllamaModel from strands
from strands.models.ollama import OllamaModel

# Create an OllamaModel instance
# This connects to the local Ollama server running on port 11434
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="gemma3:270m"
)

# Create an Agent with the ollama_model
# The system prompt defines the agent's personality and behavior
agent = Agent(
    model=ollama_model,
    tools=[],  # No tools for this basic agent
    system_prompt="You are a helpful assistant. Be brief and informative."
)

# Ask the agent a question and print the response
print("🤖 Agent: ", end="")
response = agent("Tell me a fun fact about Python programming")
print(response)

print("\n✅ Challenge 1 complete!")
