from llm.client import call_llm


def verifier_agent(user_task: str, execution_results: list) -> str:
    """
    Verifier Agent:
    - Reviews executor results
    - Ensures the user's task is fully answered
    - Produces a clean final response
    """

    system_prompt = """
You are a verification agent.
Your job is to check whether the execution results fully answer the user's task.

If information is missing or unclear, improve the response using the available data.
Do NOT invent new data.
Present the final answer in clear, readable text.
"""

    user_prompt = f"""
User Task:
{user_task}

Execution Results:
{execution_results}

Produce the final answer for the user.
"""

    final_response = call_llm(system_prompt, user_prompt)
    return final_response
