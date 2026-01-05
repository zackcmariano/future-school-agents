from google.adk.agents import Agent
from app.sub_agents.report_card_reviewer.prompt import AGENT_PROMPT
from app.tools.fetch_student_report_card import fetch_student_report_card


report_card_reviewer = Agent(
    name="report_card_reviewer",
    model="gemini-2.0-flash",
    instruction=AGENT_PROMPT,
    tools=[
        fetch_student_report_card,
    ]
)
