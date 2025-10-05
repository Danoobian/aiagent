import os
import sys
from dotenv import load_dotenv
from google import genai

from config import MODEL_NAME


def main():
    user_prompt = validate_prompt(sys.argv)
    gemini_client = create_gimini_client()
    gemini_response = generate_gemini_response(gemini_client, user_prompt)
    print_gemini_response(gemini_response)


def validate_prompt(args):
    if len(args) == 1:
        print("ERROR: no prompt given")
        print("usage: 'uv run main.py <required_prompt>'")
        sys.exit(1)
    return " ".join(args[1:])


def create_gimini_client():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client


def generate_gemini_response(client, prompt):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )
    return response


def print_gemini_response(response):
    print(f"--- Response from Gemini, model: {MODEL_NAME} ---")
    print(response.text)
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print("-------------------------------------------------")


if __name__ == "__main__":
    main()
