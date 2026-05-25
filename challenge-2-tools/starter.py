"""
Challenge 2: Adding Tools to Your Agent
Give your agent a calculator, weather tool, and age calculator.
Model: Amazon Nova Pro via Bedrock

Instructions:
  1. Fill in the TODO sections below
  2. Run: python starter.py
  3. Needs AWS credentials configured (aws configure)
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from datetime import date, datetime
from strands import Agent, tool
from strands_tools import calculator
import requests

MODEL = "us.amazon.nova-pro-v1:0"


# ============================================================
# Custom Weather Tool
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
            # Fallback to dummy data if API fails
            return f"Weather in {city}: Partly cloudy, 28°C (simulated data)"
    except Exception as e:
        # Fallback for any errors (network issues, etc.)
        return f"Weather in {city}: Sunny, 28°C (simulated data)"


# ============================================================
# Custom Age Calculator Tool
# ============================================================
@tool
def age_calculator(birth_date: str) -> str:
    """Calculate age from a birth date.
    
    Args:
        birth_date: Date of birth in YYYY-MM-DD format (e.g., 2000-05-15).
    
    Returns:
        The calculated age in years.
    """
    try:
        # Parse the birth date
        birth = datetime.strptime(birth_date, "%Y-%m-%d").date()
        today = date.today()
        
        # Calculate age
        age = today.year - birth.year
        
        # Adjust if birthday hasn't occurred this year yet
        if (today.month, today.day) < (birth.month, birth.day):
            age -= 1
        
        return f"Age: {age} years old (born on {birth_date})"
    except ValueError:
        return "Error: Please provide date in YYYY-MM-DD format (e.g., 2000-05-15)"


# ============================================================
# Create Agent with All Tools
# ============================================================
agent = Agent(
    model=MODEL,
    tools=[calculator, weather, age_calculator],
    system_prompt=(
        "You are a helpful assistant with access to tools. "
        "Use the calculator for math, weather tool for weather info, "
        "and age_calculator for calculating ages from birth dates. "
        "Be concise and friendly."
    )
)


# ============================================================
# Test the Agent with Different Questions
# ============================================================

# Test math
print("🧮 Math test:")
response = agent("What is 42 * 17?")
print(response)

# Test weather
print("\n🌤️ Weather test:")
response = agent("What's the weather in Chennai?")
print(response)

# Test age
print("\n🎂 Age test:")
response = agent("How old is someone born on 2000-05-15?")
print(response)

print("\n✅ Challenge 2 complete!")
