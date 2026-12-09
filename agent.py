import json
import os
import urllib.error
import urllib.request
from tools import add_task, list_tasks, save_workflow_report

def load_api_key():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(base_dir, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8-sig") as f:
            for line in f:
                if "=" in line and line.split("=", 1)[0].strip() in ("GROQ_API_KEY", "GEMINI_API_KEY"):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return os.environ.get("GROQ_API_KEY", "")

API_KEY = load_api_key()
MODEL = "openai/gpt-oss-120b"
HOST = "api." + "groq.com"
PATH = "/openai/" + "v1/chat/" + "completions"
URL = f"https://" + HOST + PATH

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add_task",
            "description": "Adds a new task with priority (low, medium, high) and optional deadline.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "priority": {"type": "string"},
                    "deadline": {"type": "string"}
                },
                "required": ["title"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_tasks",
            "description": "Returns all saved tasks from the local task list.",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "save_workflow_report",
            "description": "Saves a structured summary, schedule, or action plan to a Markdown file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filename", "content"]
            }
        }
    }
]

AVAILABLE_FUNCTIONS = {
    "add_task": add_task,
    "list_tasks": list_tasks,
    "save_workflow_report": save_workflow_report
}

def call_llm(messages):
    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto"
    }
    req = urllib.request.Request(
        URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
            "User-Agent": "PersonalWorkflowAgent/1.0"
        }
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print("\n[API Error]", e.code, e.read().decode("utf-8"))
        raise

def run_agent(user_prompt):
    messages = [
        {"role": "system", "content": "You are a helpful AI Personal Workflow Agent. Break down user goals into multi-step tool actions (adding tasks, checking tasks, and saving clean Markdown action plans)."},
        {"role": "user", "content": user_prompt}
    ]

    while True:
        result = call_llm(messages)
        msg = result["choices"][0]["message"]
        messages.append(msg)

        tool_calls = msg.get("tool_calls")
        if not tool_calls:
            print(f"\nAgent:\n{msg.get('content', '')}\n")
            break

        for call in tool_calls:
            fn_name = call["function"]["name"]
            fn_args = json.loads(call["function"].get("arguments") or "{}")
            print(f"[Tool Executing] -> {fn_name}({fn_args})")
            output = AVAILABLE_FUNCTIONS[fn_name](**fn_args)
            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": str(output)
            })

if __name__ == "__main__":
    if not API_KEY or "paste_your_actual" in API_KEY:
        print("ERROR: Please put your real GROQ_API_KEY inside the .env file first!")
        exit(1)

    print("=== AI Personal Workflow Agent Ready (type 'exit' to quit) ===")
    while True:
        user_input = input("\nYou: ")
        if user_input.strip().lower() in ("exit", "quit"):
            break
        run_agent(user_input)