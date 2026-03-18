from app.models import Plan, TaskState
from app.tools import TOOL_REGISTRY


def execute_plan(plan: Plan, user_input: str) -> TaskState:
    state = TaskState(
        user_input=user_input,
        planned_steps=[step.step_name for step in plan.steps],
        completed_steps=[],
        outputs={},
        final_output="",
        status="RUNNING"
    )

    for step in plan.steps:
        step_name = step.step_name

        tool_function = TOOL_REGISTRY.get(step_name)

        if tool_function is None:
            state.outputs[step_name] = f"No tool registered for step: {step_name}"
            continue

        result = tool_function(user_input)

        state.completed_steps.append(step_name)
        state.outputs[step_name] = result

        if step_name in ["use_calculator", "summarize_text", "extract_keywords"]:
            state.final_output = result

    state.status = "COMPLETED"
    return state