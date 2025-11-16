from pydantic_ai import Agent
from tools.formula1_tools import getCurrentSeasonDrivers, getTeam
from dotenv import load_dotenv

load_dotenv()

f1_agent = Agent(
    system_prompt=f"""
        You are an expert F1 agent which will get current drivers and details of the F1 teams
    """, model="openai:gpt-4o", tools=[getCurrentSeasonDrivers, getTeam]
)


def run_sync(prompt: str):
    result = f1_agent.run_sync(prompt)
    return result.output
