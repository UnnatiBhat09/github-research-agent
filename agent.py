import json
from openai import OpenAI

from config import OPENAI_API_KEY, MAX_ITERATIONS
from tools.github_tools import list_repo
from tools.file_reader import read_file
from tools.search_tool import search_files
from tools.logger import log_tool

client = OpenAI(api_key=OPENAI_API_KEY)

tools = [
    {
        "type": "function",
        "function": {
            "name": "list_repository",
            "description": "List every file inside a GitHub repository.",
            "parameters": {
                "type": "object",
                "properties": {
                    "owner": {
                        "type": "string"
                    },
                    "repo": {
                        "type": "string"
                    }
                },
                "required": ["owner", "repo"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_repository",
            "description": "Search filenames in the repository.",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string"
                    },
                    "files": {
                        "type": "array"
                    }
                },
                "required": ["keyword", "files"]
            }
        }
    }
]

repo_files = []

repo_url = input("Repository URL: ")
question = input("Question: ")

parts = repo_url.rstrip("/").split("/")

owner = parts[-2]
repo = parts[-1]

messages = [
    {
        "role": "system",
        "content": """You are a GitHub research agent.

Use tools whenever needed.

Never exceed 15 iterations.

Answer only after gathering enough information.
"""
    },
    {
        "role": "user",
        "content": f"""
Repository:

{repo_url}

Question:

{question}
"""
    }
]

iteration = 0

while iteration < MAX_ITERATIONS:

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        tools=tools
    )

    message = response.choices[0].message

    if not message.tool_calls:
        print("\nFinal Answer\n")
        print(message.content)
        break

    for tool_call in message.tool_calls:

        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        log_tool(name, args)

        if name == "list_repository":

            repo_files = list_repo(owner, repo)

            result = str(repo_files)

        elif name == "search_repository":

            result = search_files(repo_files["tree"], args["keyword"])

        else:

            result = "Unknown tool."

        messages.append(message)

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            }
        )

    iteration += 1

if iteration == MAX_ITERATIONS:
    print("Maximum iterations reached.")