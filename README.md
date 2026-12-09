# AI Personal Workflow Agent

A lightweight, zero-dependency Python CLI agent that automates personal task management, prioritization, and Markdown workflow reporting using LLM function calling.

## Overview
Built with Python's standard library (`urllib`, `json`, `os`), this agent connects to an OpenAI-compatible LLM API (Groq) and autonomously invokes local Python tools to manage tasks and generate structured study or work plans.

## Key Features
- **Natural Language Task Management:** Add, organize, and prioritize tasks (`low`, `medium`, `high`) using conversational prompts.
- **Autonomous Tool Execution:** Implements a multi-step agent loop with structured function calling (`add_task`, `list_tasks`, `save_workflow_report`).
- **Persistent Local Storage:** Automatically saves and updates task data in `tasks.json` and exports formatted plans to `.md` files (e.g., `Prioritized_Study_Plan.md`).
- **Zero External Dependencies:** Runs purely on the Python 3 standard library—no heavy third-party frameworks required.

## Project Structure
```text
AI-Personal-Workflow-Agent/
├── agent.py         # Main LLM agent loop, API client, and tool-call dispatcher
├── tools.py         # Local Python tools (add_task, list_tasks, save_workflow_report)
├── tasks.json       # Persistent JSON storage for user tasks
├── .env.example     # Environment variable template
├── .gitignore       # Excludes .env and cache files from version control
└── README.md        # Project documentation
```

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com<your-username>/AI-Personal-Workflow-Agent.git
   cd AI-Personal-Workflow-Agent
   ```

2. **Configure your API key:**
   Create a `.env` file in the root folder (see `.env.example`) and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

3. **Run the agent:**
   ```bash
   python agent.py
   ```

## Example Workflow
When given a prompt such as organizing upcoming exams and project deadlines, the agent:
1. Reads existing items via `list_tasks`.
2. Adds new prioritized action items via `add_task`.
3. Generates a structured schedule and exports it via `save_workflow_report`.
