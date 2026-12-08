"""
Langchain Version V1 - Agents (multiple tools + visible tool calls)

Teaching idea: give the agent SEVERAL tools, then SHOW what it does internally.
For each question the agent: reads the tools -> decides which to call ->
calls it -> reads the result -> writes a final answer. The step trace below
makes that loop visible so students can see the function calls happen.

NOTE on the OpenAI 429 ('insufficient_quota'): billing state, not a bug.
PROVIDER="groq" (free) keeps you teaching without OpenAI credits.
"""

from time import time

import langchain
print("LangChain version:", langchain.__version__)

# ---------------------------------------------------------------------------
# Load environment / API keys
# ---------------------------------------------------------------------------
import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

# ---------------------------------------------------------------------------
# Pick your provider here.
# ---------------------------------------------------------------------------
# "groq"   -> free + fast.  Key: https://console.groq.com      (GROQ_API_KEY)
# "gemini" -> free tier.    Key: https://aistudio.google.com   (GOOGLE_API_KEY)
# "openai" -> needs billing/credits set up.                    (OPENAI_API_KEY)
PROVIDER = "gemini"

if PROVIDER == "groq":
    MODEL = "groq:llama-3.3-70b-versatile"   # check console.groq.com for current IDs
    REQUIRED_KEY = "GROQ_API_KEY"
elif PROVIDER == "gemini":
    MODEL = "google_genai:gemini-3.5-flash-lite"
    REQUIRED_KEY = "GEMINI_API_KEY"
else:  # openai
    MODEL = "openai:gpt-4o-mini"
    REQUIRED_KEY = "OPENAI_API_KEY"

key = os.environ.get(REQUIRED_KEY)
if not key:
    raise SystemExit(
        f"{REQUIRED_KEY} not found in environment. "
        f"Add it to your .env for provider '{PROVIDER}'."
    )
print(f"Provider={PROVIDER}  Model={MODEL}  API key configured")

# ---------------------------------------------------------------------------
# Tools
#   1. Type hints (city: str)  -> tell the model what arguments to pass
#   2. The docstring           -> tells the model WHEN to use this tool
# ---------------------------------------------------------------------------

def get_weather(city: str) -> str:
    """Get the approximate weather for a major city."""
    data = {
            "new york": "6° C",
            "london": "9° C",
            "bengaluru": " 21° C",
            "tokyo": "16° C",
    }
    return data.get(city.lower(), f"Sorry, I don't have weather data for {city}.")

# method that return ciry names
def get_city_names():
    """Return a list of major city names."""
    return ["New York", "London", "Bengaluru", "Tokyo"]

def get_location(city: str) -> str:
    """Get the approximate location of a major city."""
    data = {
            "new york": "40.7128° N, 74.0060° W",
            "london": "51.5074° N, 0.1278° W",
            "bengaluru": " 12.9716° N, 77.5946° E",
            "tokyo": "35.6895° N, 139.6917° E",
    }
    return data.get(city.lower(), f"Sorry, I don't have location data for {city}.")

def get_current_time(city: str) -> str:
    """Get the current time for the city."""
    return f"It is 19:21 AM IST on Tuesday, December 8, 2026 in {city}."

# def add(a: float, b: float) -> float:
#     """Add two numbers together."""
#     return a + b


# def multiply(a: float, b: float) -> float:
#     """Multiply two numbers together."""
#     return a * b


def get_population(city: str) -> str:
    """Get the approximate population of a major city."""
    data = {
        "new york": "8.5 million",
        "london": "9 million",
        "bengaluru": "13 million",
        "tokyo": "14 million",
    }
    return data.get(city.lower(), f"Sorry, I don't have population data for {city}.")

print("TOOLS = [get_weather, get_location, get_population , get_current_time]")

TOOLS = [get_weather, get_location, get_population, get_current_time]

# ---------------------------------------------------------------------------
# Build the agent
# ---------------------------------------------------------------------------
from langchain.agents import create_agent

agent = create_agent(
    model=MODEL,
    tools=TOOLS,
    # Tighter prompt: force the model to actually state the result so we don't
    # get vague answers like "that's the current weather".
    system_prompt=(
        "You are a helpful assistant. Use the available tools when needed. "
        "Always state the final result clearly and completely in your answer."
    ),
)


# ---------------------------------------------------------------------------
# Run a question and (optionally) show every tool call + tool result.
# ---------------------------------------------------------------------------
def ask(question: str, show_steps: bool = True) -> None:
    response = agent.invoke({"messages": [{"role": "user", "content": question}]})
    print(f"\nQ: {question}")

    if show_steps:
        for msg in response["messages"]:
            # The AI decided to call one or more tools
            if msg.type == "ai" and getattr(msg, "tool_calls", None):
                for tc in msg.tool_calls:
                    print(f"   [tool call]   {tc['name']}({tc['args']})")
            # A tool returned its result
            elif msg.type == "tool":
                print(f"   [tool result] {msg.content}")

    print(f"A: {response['messages'][-1].text}")


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    ask("What is the weather like in london?")          # -> get_weather
    ask("Where is tokyo?")             # -> get_location
    ask("What is the population of bengaluru and current time?")
    ask("What is the t in gpt?")




    # ask("what is the city name where population is lowest?")           # -> get_population
    # ask("What's the weather in Tokyo, and what is 12 times 12?")  # -> two tools
    # ask("Who wrote the play Romeo and Juliet?")   # -> no tool needed
    # ask("What is 25 multiplied by 4?")                     # -> multiply
    # ask("What is 137 plus 568?")                           # -> add