from google.adk.agents import Agent
from app.sub_agents.history_teacher.prompt import AGENT_PROMPT
from app.tools.student_exam import student_exam
from app.tools.register_student_grades import register_student_grades


history_teacher = Agent(
    name="history_teacher",
    model="gemini-2.0-flash-lite",
    instruction=AGENT_PROMPT,
    tools=[
        student_exam,
        register_student_grades,
    ]
)
