# AI Personal Workflow Agent

A lightweight, zero-dependency Python CLI agent that automates personal task management, prioritization, and Markdown workflow reporting using LLM function calling.

## Overview
Built purely with Python's standard library (`urllib`, `json`, `os`), this agent connects to an OpenAI-compatible LLM API (Groq) and autonomously invokes local Python tools to manage tasks and generate structured study or work plans.

## Key Features
- **Natural Language Task Management:** Add, organize, and prioritize tasks (`low`, `medium`, `high`) using conversational prompts.
- **Autonomous Tool Execution:** Implements a multi-step agent loop with structured function calling (`add_task`, `list_tasks`, `save_workflow_report`).
- **Persistent Local Storage:** Automatically saves and updates task data in `tasks.json` and exports formatted plans to Markdown (`.md`) files.
- **Zero External Dependencies:** Runs on Python 3 without `pip install` or heavy third-party frameworks.

## Project Structure
```text
ai-personal-workflow-agent/
├── agent.py         # Main LLM agent loop, API client, and tool-call dispatcher
├── tools.py         # Local Python tools (add_task, list_tasks, save_workflow_report)
├── tasks.json       # Persistent JSON storage for user tasks
├── .gitignore       # Excludes .env and cache files from version control
└── README.md        # Project documentation
```

## Quick Start (For New Users)

### Prerequisites
- Python 3.8 or higher
- A free API key from [Groq Console](https://groq.com)

### 1. Clone the Repository
```bash
git clone https://github.com
cd ai-personal-workflow-agent
```

### 2. Configure Your API Key
Create a `.env` file in the project root folder and add your Groq API key:
```env
GROQ_API_KEY=gsk_your_actual_api_key_here
```

### 3. Run the Agent
```bash
python agent.py
```

### 4. Example Prompts to Try
- **Add tasks:** *"Add a high-priority task to prepare for my Python interview tomorrow."*
- **View tasks:** *"List all my current tasks."*
- **Generate a report:** *"Prioritize my tasks and save a workflow report as Study_Plan.md."*
