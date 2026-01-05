from google.adk.agents import Agent
from app.prompt import AGENT_PROMPT
from app.sub_agents.science_teacher.agent import science_teacher
from app.sub_agents.math_teacher.agent import math_teacher
from app.sub_agents.history_teacher.agent import history_teacher
from app.sub_agents.report_card_reviewer.agent import report_card_reviewer
from app.sub_agents.grade_recorder.agent import grade_recorder

from app.tools.register_student_grades import register_student_grades
from app.tools.student_exam import student_exam


root_agent = Agent(
    name="director",
    model="gemini-2.0-flash-lite",
    instruction=AGENT_PROMPT,
    sub_agents=[
        history_teacher,
        math_teacher,
        science_teacher,
        report_card_reviewer,
        grade_recorder,
    ],
    tools = [
        register_student_grades,
        student_exam,
    ]
)
