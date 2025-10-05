import os
from dotenv import load_dotenv
from google import genai

from config import MODEL_NAME


def main():
    gemini_client = create_gimini_client()
    gemini_response = generate_gemini_response(gemini_client)
    print(f"--- Response from Gemini, model: {MODEL_NAME} ---")
    print(gemini_response.text)
    print("-------------------------------------------------")


def create_gimini_client():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client


def generate_gemini_response(client):
    response = client.models.generate_content(
        model=MODEL_NAME, contents="Why is the sky blue?"
    )
    return response


if __name__ == "__main__":
    main()
