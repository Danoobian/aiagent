import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import MODEL_NAME, SYSTEM_PROMPT


def main():
    is_verbose, gemini_messages = validate_prompt(sys.argv)
    gemini_client = create_gemini_client()
    gemini_response = generate_gemini_response(gemini_client, gemini_messages)
    print_gemini_response(gemini_response, is_verbose, gemini_messages)


def validate_prompt(args):
    verbose = False
    if len(args) == 1:
        print("ERROR: no prompt given")
        print("usage: 'uv run main.py <required_prompt>'")
        sys.exit(1)
    elif "--verbose" in args:
        args.remove("--verbose")
        verbose = True

    user_prompt = " ".join(args[1:])
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    return verbose, messages


def create_gemini_client():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client


def generate_gemini_response(client, prompt):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    return response


def print_gemini_response(response, verbose, messages):
    if verbose:
        print("--------------------------------------------------------")
        print(f"User prompt: {messages[0].parts[0].text}\n")
        print(f"Response from Gemini model {MODEL_NAME}:\n")
        print(response.text)
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        print("--------------------------------------------------------")
    else:
        print("--------------------------------------------------------")
        print(f"Response from Gemini model {MODEL_NAME}:\n")
        print(response.text)
        print("--------------------------------------------------------")


if __name__ == "__main__":
    main()
