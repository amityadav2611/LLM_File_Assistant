from dotenv import load_dotenv
import os
import json
from openai import OpenAI

load_dotenv()

from fs_tools import read_file, list_files, write_file, search_in_file
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Check your .env file.")

client = OpenAI(api_key=api_key)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a file and extract content",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"}
                },
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "extension": {"type": "string"}
                },
                "required": ["directory"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "description": "Search keyword in file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["filepath", "keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filepath", "content"]
            }
        }
    }
]


def execute_tool(name, args):
    if name == "read_file":
        return read_file(**args)
    elif name == "list_files":
        return list_files(**args)
    elif name == "search_in_file":
        return search_in_file(**args)
    elif name == "write_file":
        return write_file(**args)
    else:
        return {"error": "Unknown tool"}


def run_assistant(query: str):
    messages = [{"role": "user", "content": query}]

    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    tools=TOOLS,
    tool_choice="auto"
)

    message = response.choices[0].message

    if message.tool_calls:
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            tool_result = execute_tool(tool_name, args)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(tool_result)
            })

        final_response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

        return final_response.choices[0].message.content

    return message.content


# Mock Mode (For Demo Without API)
# def run_assistant(query: str):
#     if "list" in query.lower():
#         return list_files("data/resumes")
#     elif "read" in query.lower():
#         return read_file("data/resumes/resume1.txt")
#     elif "python" in query.lower():
#         return search_in_file("data/resumes/resume1.txt", "Python")
#     else:
#         return "Mock response working"
    
if __name__ == "__main__":
    while True:
        query = input(">> ")
        print(run_assistant(query))