# Imports
import os
import sys
from dotenv import load_dotenv
from google import genai

# Env Vars
load_dotenv() # Env Vars from .env
api_key = os.environ.get("GEMINI_API_KEY") # https://aistudio.google.com/apikey

# Usage Checks
if not api_key:
    sys.exit("Please set your GEMINI_API_KEY in .env")

if len(sys.argv) < 2:
    sys.exit("Usage: uv run main.py \"prompt\"")

# Vars
prompt = sys.argv[1]

def main():
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=prompt
    )
    print(response.text)
    print(
        f"Prompt tokens: {response.usage_metadata.prompt_token_count}\n"
        f"Response tokens: {response.usage_metadata.candidates_token_count}"
    )

if __name__ == "__main__":
    main()
