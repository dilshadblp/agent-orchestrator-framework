from fastapi import FastAPI
from app.models import TaskRequest, TaskResponse
from app.planner import create_plan
from app.executor import execute_plan
from app.critic import review_execution

app = FastAPI(title="Agent Orchestrator Framework")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/run-task", response_model=TaskResponse)
def run_task(request: TaskRequest):
    plan = create_plan(request.user_input)
    task_state = execute_plan(plan, request.user_input)
    critic_result = review_execution(task_state)

    return TaskResponse(
        plan=[step.step_name for step in plan.steps],
        completed_steps=task_state.completed_steps,
        execution_output=task_state.final_output,
        critic_feedback=critic_result.feedback,
        approved=critic_result.approved,
        status=task_state.status
    )