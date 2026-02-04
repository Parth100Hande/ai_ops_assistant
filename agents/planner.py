import json
from llm.client import call_llm


def planner_agent(user_task: str) -> dict:
    """
    Planner Agent:
    - Takes a natural language task from the user
    - Uses the LLM to decide what steps are required
    - Returns a structured JSON plan
    """

    system_prompt = """
You are a planning agent.
Your job is to break a user task into clear, ordered steps.

Each step must specify:
- action: the tool to use
- input: the input for that tool

Allowed actions:
- github_search
- weather

You must respond ONLY with valid JSON.
Do not include explanations or extra text.
"""

    user_prompt = f"""
User Task:
{user_task}

Respond in this JSON format:

{{
  "steps": [
    {{
      "action": "tool_name",
      "input": "input_value"
    }}
  ]
}}
"""

    response = call_llm(system_prompt, user_prompt)

    return json.loads(response)
