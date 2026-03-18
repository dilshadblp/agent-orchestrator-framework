from pydantic import BaseModel
from typing import List, Dict, Any


class TaskRequest(BaseModel):
    user_input: str


class PlanStep(BaseModel):
    step_name: str
    description: str


class Plan(BaseModel):
    steps: List[PlanStep]


class TaskState(BaseModel):
    user_input: str
    planned_steps: List[str]
    completed_steps: List[str]
    outputs: Dict[str, Any]
    final_output: str
    status: str


class CriticResult(BaseModel):
    approved: bool
    feedback: str


class TaskResponse(BaseModel):
    plan: List[str]
    completed_steps: List[str]
    execution_output: str
    critic_feedback: str
    approved: bool
    status: str