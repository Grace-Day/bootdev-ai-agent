# Imports
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Functions
# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_file_content
# from functions.write_file import write_file
# from functions.run_python_file import run_python_file
from functions.call_function import call_function

# Schemas
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file


# Env Vars
load_dotenv() # Env Vars from .env
api_key = os.environ.get("GEMINI_API_KEY") # https://aistudio.google.com/apikey

# Usage Checks
if not api_key:
    sys.exit("Please set your GEMINI_API_KEY in .env")

if len(sys.argv) < 2:
    sys.exit(
        "Usage: uv run main.py \"prompt\" [options]\n"
        "\n --verbose   Verbose output"
    )

# Vars
prompt = sys.argv[1]

def main():
    # Vars
    client = genai.Client(api_key=api_key)
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    if "--verbose" in sys.argv: verbose = True

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    # Set what functions are available
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    # Send prompt and setup available functions, system prompt, and context
    response = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt),
        )

    # Print response / call functions
    if response.function_calls:
        fcall_result = call_function(response.function_calls[0], verbose)
        if not fcall_result.parts[0].function_response.response:
            raise Exception("Error: No parts.function_response.response!")
        if verbose:
            print(f"-> {fcall_result.parts[0].function_response.response['result']}")
    else:
        print(response.text)

    if verbose:
        print(
            f"User prompt: {prompt}\n"
            f"Prompt tokens: {response.usage_metadata.prompt_token_count}\n"
            f"Response tokens: {response.usage_metadata.candidates_token_count}"
        )

if __name__ == "__main__":
    main()
