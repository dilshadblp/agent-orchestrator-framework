# Agent Orchestrator Framework

A Python + FastAPI project that demonstrates a **planner-executor-critic** workflow for LLM-style agent systems.

This project was built to explore the **software engineering foundations of agentic systems**, with a focus on structured task planning, tool-based execution, workflow state management, and result validation. It is designed as an engineering-oriented project rather than a simple AI demo, and serves as part of a broader portfolio in **AI systems engineering, software architecture, and backend platform design**.

---

## Overview

Modern LLM-enabled systems are no longer limited to single prompt-response interactions. Many real-world applications require an orchestration layer that can:

- interpret user intent
- break work into steps
- call tools dynamically
- manage workflow state
- validate outputs before returning results

This project implements a lightweight backend architecture for exactly that pattern.

The current implementation follows a **planner → executor → critic** model:

1. A request is received through a REST API
2. A planner decides which workflow steps are needed
3. An executor runs those steps using registered tools
4. A critic reviews the execution and validates the result
5. A structured response is returned to the client

---

## Why I Built This Project

I built this project to better understand how **agentic AI systems** can be engineered using clear software architecture rather than relying only on prompt experimentation.

My background is in **Java backend engineering, Spring Boot, microservices, and scalable backend APIs**, and I wanted to extend that engineering mindset into the design of modern AI systems.

This project is part of a broader effort to develop practical, research-aligned systems in areas such as:

- agent orchestration
- tool calling
- workflow validation
- execution observability
- AI systems architecture

It is also intended to support future work in:

- PhD applications in software engineering / applied AI systems
- open technical portfolio development
- long-term evidence for high-impact technical work

---

## Real-World Use Cases

This architecture can be adapted for many practical systems, including:

- incident triage assistants
- support automation workflows
- code review or bug analysis assistants
- document summarisation pipelines
- internal enterprise assistants
- safe tool-using AI agents

For example, a user could ask:

- "Analyse this production incident and summarise the likely root cause"
- "Summarise this operational report"
- "Extract key concepts from this architecture note"
- "Calculate a value and validate the response"

---

## Core Architecture

The current system is intentionally modular.

Client Request
   ↓
FastAPI API Layer
   ↓
Planner
   ↓
Executor
   ↓
Tool Registry
   ↓
Task State
   ↓
Critic
   ↓
Structured Response

---

## Tech Stack

- Python 3.11
- FastAPI
- Uvicorn
- Pydantic
- REST API design

---

## Project Structure

agent-orchestrator-framework/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── planner.py
│   ├── executor.py
│   ├── critic.py
│   └── tools.py
│
├── requirements.txt
├── .gitignore
└── README.md

---

## API Endpoints

GET /health  
Returns the status of the service.

POST /run-task  
Processes user input using the planner → executor → critic workflow.

---

## Example Request

{
  "user_input": "calculate 100 + 25"
}

---

## Example Response

{
  "plan": [
    "understand_request",
    "use_calculator",
    "prepare_final_response"
  ],
  "completed_steps": [
    "understand_request",
    "use_calculator",
    "prepare_final_response"
  ],
  "execution_output": "Calculated result: 125",
  "critic_feedback": "Execution looks valid and completed successfully.",
  "approved": true,
  "status": "COMPLETED"
}

---

## Current Features
	•	REST API with FastAPI
	•	planner-executor-critic architecture
	•	structured workflow state
	•	tool registry pattern
	•	basic execution validation
	•	Swagger/OpenAPI documentation
	•	modular code structure

---

## Future Improvements

Planned future enhancements include:
	•	LLM-based planning instead of rule-based planning
	•	richer execution traces
	•	task IDs and workflow history
	•	safer mathematical parsing instead of eval()
	•	observability and telemetry
	•	policy-aware tool access
	•	asynchronous execution support
	•	Docker containerisation
	•	benchmark and evaluation suppor

---

## Why This Project Matters

This project is not intended as a simple demo, but as an engineering exploration into how modern AI systems can be built using:
	•	modular architecture
	•	clear execution flows
	•	typed data contracts
	•	extensible tooling patterns
	•	workflow validation

It represents the intersection of my backend engineering experience and my growing interest in AI systems, agentic workflows, and software engineering for intelligent systems.

---

## Run Locally

1. Create virtual environment
python3 -m venv venv
source venv/bin/activate

2. Install dependencies
pip install -r requirements.txt  

3. Start the server
python -m uvicorn app.main:app --reload  

4. Open API docs
Open: http://127.0.0.1:8000/docs