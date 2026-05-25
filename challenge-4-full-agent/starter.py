"""
Challenge 4: The Full Agent — Tools + Memory + Streaming
Combine everything into one powerful agent.
Model: Amazon Nova Pro via Bedrock

Instructions:
  1. Fill in ALL the TODO sections
  2. Run: python starter.py
  3. Have a full conversation using all tools!
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from datetime import date, datetime
from strands import Agent, tool
from strands_tools import calculator, mem0_memory
import requests

MODEL = "us.amazon.nova-pro-v1:0"


# ============================================================
# Streaming Callback Handler
# ============================================================
# This function gets called for every chunk of text the agent generates
def stream_callback(**kwargs):
    """Handle streaming responses and tool usage notifications."""
    if "data" in kwargs:
        # Print each chunk of text as it arrives
        print(kwargs["data"], end="", flush=True)
    elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
        # Notify when a tool is being used
        tool_name = kwargs["current_tool_use"]["name"]
        print(f"\n🔧 Using tool: {tool_name}")


# ============================================================
# Custom Tools — Weather and Age Calculator
# ============================================================
@tool
def weather(city: str) -> str:
    """Get the current weather for a city.
    
    Args:
        city: The name of the city.
    
    Returns:
        Current weather information including temperature and conditions.
    """
    try:
        # Use wttr.in API for real weather data
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            current = data['current_condition'][0]
            temp_c = current['temp_C']
            desc = current['weatherDesc'][0]['value']
            return f"Weather in {city}: {desc}, {temp_c}°C"
        else:
            return f"Weather in {city}: Partly cloudy, 28°C (simulated data)"
    except Exception:
        return f"Weather in {city}: Sunny, 28°C (simulated data)"


@tool
def age_calculator(birth_date: str) -> str:
    """Calculate age from a birth date.
    
    Args:
        birth_date: Date of birth in YYYY-MM-DD format (e.g., 2000-05-15).
    
    Returns:
        The calculated age in years.
    """
    try:
        birth = datetime.strptime(birth_date, "%Y-%m-%d").date()
        today = date.today()
        age = today.year - birth.year
        
        # Adjust if birthday hasn't occurred this year yet
        if (today.month, today.day) < (birth.month, birth.day):
            age -= 1
        
        return f"Age: {age} years old (born on {birth_date})"
    except ValueError:
        return "Error: Please provide date in YYYY-MM-DD format (e.g., 2000-05-15)"


# ============================================================
# Create the Full Agent with ALL Tools + Memory + Streaming
# ============================================================
agent = Agent(
    model=MODEL,
    tools=[calculator, weather, age_calculator, mem0_memory],
    callback_handler=stream_callback,
    system_prompt=(
        "You are a helpful and friendly AI assistant with multiple capabilities:\n"
        "- 🧮 Calculator: Use for math calculations\n"
        "- 🌤️ Weather: Check current weather in any city\n"
        "- 🎂 Age Calculator: Calculate age from birth dates (YYYY-MM-DD format)\n"
        "- 🧠 Memory: Store and recall user preferences and information\n\n"
        "Be conversational, use emojis when appropriate, and help users efficiently. "
        "When users ask you to remember something, use your memory tool to store it."
    )
)


# ============================================================
# Interactive Chat Loop
# ============================================================

print("🤖 Full Agent Ready! Type 'quit' to exit.")
print("Try: 'What's the weather in Delhi and how old is someone born 2000-01-01?'")
print("Try: 'Remember my name is [name]' then 'What's my name?'\n")

while True:
    try:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Bye! 👋")
            break

        print("\nAgent: ", end="")
        # Call the agent with streaming enabled
        agent(user_input)
        print("\n")

    except KeyboardInterrupt:
        print("\nBye! 👋")
        break

print("\n✅ Challenge 4 complete! 🏆")
