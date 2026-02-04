from fastapi import FastAPI
from pydantic import BaseModel

from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

app = FastAPI(title="AI Operations Assistant")


class TaskRequest(BaseModel):
    task: str


@app.post("/run")
def run_task(request: TaskRequest):
    """
    Entry point for the AI Operations Assistant.
    """

    # Step 1: Planning
    plan = planner_agent(request.task)

    # Step 2: Execution
    execution_results = executor_agent(plan)

    # Step 3: Verification
    final_answer = verifier_agent(request.task, execution_results)

    return {
        "task": request.task,
        "plan": plan,
        "result": final_answer
    }
