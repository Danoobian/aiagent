import os
from dotenv import load_dotenv
from google import genai

from config import MODEL_NAME


def main():
    gemini_client = create_gimini_client()
    gemini_response = generate_gemini_response(gemini_client)
    print_gemini_response(gemini_response)


def create_gimini_client():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client


def generate_gemini_response(client):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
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
