# AI Personal Workflow Agent

An autonomous, zero-dependency AI workflow assistant built from scratch in Python. It takes high-level natural language goals, breaks them into multi-step actions using LLM function calling, manages persistent tasks, and generates structured Markdown action plans.

**Live Demo:**  https://ai-personal-workflow-agent.onrender.com/
*(Note: Hosted on Render's free tier—if inactive, the first request may take ~45 seconds to wake up.)*

---

## Key Features
- **Autonomous Multi-Step Execution:** Decomposes a single prompt into chained tool calls (`add_task`, `list_tasks`, `save_workflow_report`) without manual step-by-step prompting.
- **Custom Agent Loop from Scratch:** Built using Python's standard library (`urllib`, `json`, `http.server`) without heavy third-party agent frameworks.
- **Persistent Task & Report Storage:** Saves prioritized tasks with deadlines to `tasks.json` and generates structured `.md` action plans in `notes/`.
- **Interactive Web UI:** Clean browser interface displaying real-time tool execution logs alongside the final synthesized plan.

---

## Architecture
```text
User Prompt (Web UI / CLI)
       │
       ▼
  Agent Loop (app.py / agent.py) ◄──► LLM API (Function Calling)
       │
       ├──► add_task()             ──► tasks.json
       ├──► list_tasks()           ──► reads tasks.json
       └──► save_workflow_report() ──► notes/*.md
```

---

## Project Structure
```text
ai-personal-workflow-agent/
├── app.py          # Built-in Python web server & browser UI
├── agent.py        # CLI interactive agent loop
├── tools.py        # Task management & Markdown report tools
├── .gitignore      # Excludes .env, logs, and cache files
└── README.md       # Project documentation
```

---

## Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd ai-personal-workflow-agent
   ```
2. **Create a `.env` file** in the project root and add your API key:
   ```env
   GROQ_API_KEY=your_api_key_here
   ```
3. **Start the web app:**
   ```bash
   python app.py
   ```
   Open `http://localhost:8000` in your browser (or run `python agent.py` for the terminal version).