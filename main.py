from crewai import Agent, Task, Crew, Process, LLM
from dotenv import load_dotenv

import os
from dotenv import load_dotenv
os.environ.pop("GOOGLE_API_KEY", None)
load_dotenv(override=True)

# Connect Gemini 3.5 Flash Lite
llm = LLM(
    model="gemini/gemini-3.5-flash-lite"
)

# AGENT 1: Research Agent
researcher = Agent(
    role="Technical Researcher",
    goal="Explain the given topic accurately",
    backstory="You are an expert technical researcher.",
    llm=llm,
    verbose=True
)

# AGENT 2: Teaching Agent
teacher = Agent(
    role="Programming Teacher",
    goal="Create simple explanations with examples",
    backstory="You are an experienced programming teacher.",
    llm=llm,
    verbose=True
)

# AGENT 3: Quiz Agent
quiz_creator = Agent(
    role="Quiz Creator",
    goal="Generate five MCQ questions",
    backstory="You are an expert exam question creator.",
    llm=llm,
    verbose=True
)

# Get topic from user
topic = input("Enter your topic: ")

# TASK 1: Research
research_task = Task(
    description=f"""
    Research the topic: {topic}.
    Explain its important concepts clearly.
    """,
    expected_output="A clear explanation of the topic.",
    agent=researcher
)

# TASK 2: Teaching
teaching_task = Task(
    description=f"""
    Prepare beginner-friendly teaching material for {topic}.
    Include simple explanations and two real-world examples.
    Use the research provided.
    """,
    expected_output="Simple explanation and two real-world examples.",
    agent=teacher,
    context=[research_task]
)

# TASK 3: Quiz Creation
quiz_task = Task(
    description=f"""
    Create five MCQ questions about {topic}.
    Each question must have four options.
    Include the correct answer and a short explanation.
    """,
    expected_output="Five MCQs with four options and correct answers.",
    agent=quiz_creator,
    context=[teaching_task]
)

# CREATE CREW
my_crew = Crew(
    agents=[researcher, teacher, quiz_creator],
    tasks=[research_task, teaching_task, quiz_task],
    process=Process.sequential,
    verbose=True
)

# EXECUTE CREW
result = my_crew.kickoff()

# DISPLAY RESULT
print("\n===== FINAL LEARNING MATERIAL =====")
print(result)