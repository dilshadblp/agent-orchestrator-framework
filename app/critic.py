from app.models import TaskState, CriticResult


def review_execution(state: TaskState) -> CriticResult:
    if not state.final_output:
        return CriticResult(
            approved=False,
            feedback="Final output is empty. The workflow needs improvement."
        )

    if len(state.completed_steps) < 2:
        return CriticResult(
            approved=False,
            feedback="Too few workflow steps were completed."
        )

    if state.status != "COMPLETED":
        return CriticResult(
            approved=False,
            feedback="Task execution did not complete successfully."
        )

    return CriticResult(
        approved=True,
        feedback="Execution looks valid and completed successfully."
    )