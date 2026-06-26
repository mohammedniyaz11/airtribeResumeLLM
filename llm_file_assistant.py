import json
import requests
import os

from fs_tools import FileTools

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:latest"

SYSTEM_PROMPT = """
You are an AI File Assistant.

You have these tools:

1. list_files(directory, extension)
2. read_file(filepath)
3. search_in_file(filepath, keyword)
4. write_file(filepath, content)

Rules:

Always respond ONLY with valid JSON.

For list files:

{
    "tool":"list_files",
    "arguments":{
        "directory":"resumes"
    }
}

For read file:

{
    "tool":"read_file",
    "arguments":{
        "filepath":"resumes/john.pdf"
    }
}

For search:

{
    "tool":"search_in_file",
    "arguments":{
        "filepath":"resumes/john.pdf",
        "keyword":"Python"
    }
}

For write:

{
    "tool":"write_file",
    "arguments":{
        "filepath":"output/test.txt",
        "content":"Hello"
    }
}

Never explain.
Never use markdown.
Only JSON.
"""


def ask_llm(query):

    prompt = f"""
{SYSTEM_PROMPT}

User Query:

{query}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def execute_tool(tool_response):

    try:

        tool_json = json.loads(tool_response)

    except Exception:

        print("LLM returned invalid JSON")
        print(tool_response)

        return

    tool = tool_json["tool"]

    args = tool_json["arguments"]

    print("\nTool Selected :", tool)

    if tool == "list_files":

        result = FileTools.list_files(
            args["directory"],
            args.get("extension")
        )

        print(json.dumps(result, indent=4))

    elif tool == "read_file":

        result = FileTools.read_file(
            args["filepath"]
        )

        print(result["content"])

    elif tool == "search_in_file":

        filepath = args["filepath"]
        keyword = args["keyword"]

        result = FileTools.search_in_file(
            filepath,
            keyword
        )

        print(json.dumps(result, indent=4))

    elif tool == "write_file":

        result = FileTools.write_file(
            args["filepath"],
            args["content"]
        )

        print(result)

    else:

        print("Unknown Tool")


def main():

    print("=" * 60)
    print("LLM FILE ASSISTANT (OLLAMA)")
    print("=" * 60)

    while True:

        query = input("\nYou : ")

        if query.lower() == "exit":
            break

        response = ask_llm(query)

        print("\nLLM Response:")
        print(response)

        execute_tool(response)


if __name__ == "__main__":
    main()