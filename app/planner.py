from app.models import Plan, PlanStep


def create_plan(user_input: str) -> Plan:
    text = user_input.lower()

    steps = [
        PlanStep(
            step_name="understand_request",
            description="Understand and classify the user request"
        )
    ]

    if "sum" in text or "calculate" in text:
        steps.append(
            PlanStep(
                step_name="use_calculator",
                description="Perform arithmetic calculation"
            )
        )
    elif "summary" in text or "summarize" in text:
        steps.append(
            PlanStep(
                step_name="summarize_text",
                description="Generate a short summary"
            )
        )
    else:
        steps.append(
            PlanStep(
                step_name="extract_keywords",
                description="Extract important keywords from the text"
            )
        )

    steps.append(
        PlanStep(
            step_name="prepare_final_response",
            description="Prepare final output for the user"
        )
    )

    return Plan(steps=steps)