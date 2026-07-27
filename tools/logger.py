from datetime import datetime

LOG_FILE = "logs/tool_calls.log"

def log_tool(tool_name, arguments):
    with open(LOG_FILE, "a") as f:
        f.write(
            f"{datetime.now()} | {tool_name} | {arguments}\n"
        )