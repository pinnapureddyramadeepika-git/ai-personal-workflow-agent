from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import time
import urllib.error
import urllib.request
from tools import add_task, list_tasks, save_workflow_report

def load_api_key():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(base_dir, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8-sig") as f:
            for line in f:
                if "=" in line and line.split("=", 1)[0].strip() == "GROQ_API_KEY":
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return os.environ.get("GROQ_API_KEY", "")

API_KEY = load_api_key()
MODEL = "openai/gpt-oss-20b"
HOST = "api." + "groq.com"
PATH = "/openai/" + "v1/chat/" + "completions"
URL = "https://" + HOST + PATH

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

import time

def execute_agent_web(user_prompt):
    logs = []
    messages = [
        {"role": "system", "content": "You are an AI Personal Workflow Agent. Create at most 3-4 concise tasks, check tasks if needed, and save one concise Markdown action plan. Keep responses brief."},
        {"role": "user", "content": user_prompt}
    ]
    while True:
        payload = {"model": MODEL, "messages": messages, "tools": TOOLS, "tool_choice": "auto", "max_tokens": 800}
        result = None
        for attempt in range(3):
            req = urllib.request.Request(
                URL,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}", "User-Agent": "Mozilla/5.0"}
            )
            try:
                with urllib.request.urlopen(req) as resp:
                    result = json.loads(resp.read().decode("utf-8"))
                    break
            except urllib.error.HTTPError as e:
                err_body = e.read().decode("utf-8")
                if e.code == 429 and attempt < 2:
                    time.sleep(3)
                    continue
                return {"logs": logs, "reply": f"API Error {e.code}: {err_body}"}

        msg = result["choices"][0]["message"]
        messages.append(msg)
        tool_calls = msg.get("tool_calls")
        if not tool_calls:
            return {"logs": logs, "reply": msg.get("content", "")}

        for call in tool_calls:
            fn_name = call["function"]["name"]
            fn_args = json.loads(call["function"].get("arguments") or "{}")
            logs.append(f"Executed: {fn_name}({fn_args})")
            output = AVAILABLE_FUNCTIONS[fn_name](**fn_args)
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": str(output)[:600]})
HTML_PAGE = """<!DOCTYPE html>
<html>
<head>
  <title>AI Personal Workflow Agent</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 720px; margin: 40px auto; padding: 0 20px; background: #0f172a; color: #f8fafc; }
    h1 { color: #38bdf8; }
    textarea { width: 100%; height: 90px; padding: 12px; border-radius: 8px; border: 1px solid #334155; background: #1e293b; color: white; font-size: 15px; }
    button { margin-top: 10px; padding: 10px 20px; background: #38bdf8; color: #0f172a; font-weight: bold; border: none; border-radius: 8px; cursor: pointer; }
    .box { margin-top: 20px; padding: 15px; background: #1e293b; border-radius: 8px; white-space: pre-wrap; }
    .log { color: #4ade80; font-family: monospace; font-size: 13px; }
  </style>
</head>
<body>
  <h1>AI Personal Workflow Agent</h1>
  <p>Enter a multi-step goal (e.g., add tasks, prioritize them, and generate an action plan).</p>
  <textarea id="prompt" placeholder="Add DBMS assignment (high priority), revise OS today, and save a study plan..."></textarea>
  <button onclick="send()">Run Workflow</button>
  <div id="logs" class="box log" style="display:none;"></div>
  <div id="reply" class="box" style="display:none;"></div>
  <script>
    async function send() {
      const prompt = document.getElementById('prompt').value;
      const replyBox = document.getElementById('reply');
      const logBox = document.getElementById('logs');
      replyBox.style.display = 'block'; replyBox.textContent = 'Agent thinking & executing tools...';
      logBox.style.display = 'none';
      const res = await fetch('/run', { method: 'POST', body: JSON.stringify({prompt}) });
      const data = await res.json();
      if (data.logs && data.logs.length) {
        logBox.style.display = 'block';
        logBox.textContent = data.logs.join('\\n');
      }
      replyBox.textContent = data.reply;
    }
  </script>
</body>
</html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(HTML_PAGE.encode("utf-8"))

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        result = execute_agent_web(body.get("prompt", ""))
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode("utf-8"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Open http://localhost:{port} in your browser!")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()