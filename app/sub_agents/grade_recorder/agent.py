from google.adk.agents import Agent
from app.sub_agents.grade_recorder.prompt import AGENT_PROMPT
from app.tools.register_student_grades import register_student_grades


grade_recorder = Agent(
    name="grade_recorder",
    model="gemini-2.0-flash-lite",
    instruction=AGENT_PROMPT,
    tools=[
        register_student_grades,
    ]
)
