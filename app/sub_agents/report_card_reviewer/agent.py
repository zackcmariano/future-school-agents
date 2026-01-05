from google.adk.agents import Agent
from app.sub_agents.report_card_reviewer.prompt import AGENT_PROMPT


report_card_reviewer = Agent(
    name="report_card_reviewer",
    model="gemini-2.0-flash-lite",
    instruction=AGENT_PROMPT
)
