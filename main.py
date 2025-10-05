import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from config import MODEL_NAME, SYSTEM_PROMPT


def main():
    gemini_conversation = []
    is_verbose, gemini_messages = validate_prompt(sys.argv)
    gemini_conversation.extend(gemini_messages)
    gemini_client = create_gemini_client()

    for _ in range(20):
        try:
            gemini_response = generate_gemini_response(
                gemini_client, gemini_conversation
            )
        except Exception as e:
            print(f"Error: failed execution: {e}", file=sys.stderr)
            sys.exit(1)

        if gemini_response.candidates:
            for candidate in gemini_response.candidates:
                gemini_conversation.append(candidate.content)

        final_text, tool_message = print_gemini_response(
            gemini_response, is_verbose, gemini_conversation
        )
        if tool_message:
            gemini_conversation.append(tool_message)

        if final_text:
            print(f"Final response: {final_text}")
            break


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
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=SYSTEM_PROMPT
        ),
    )
    return response


def print_gemini_response(response, verbose, messages):
    print("--------------------------------------------------------")
    if verbose and messages:
        last_user = next((m for m in reversed(messages) if m.role == "user"), None)
        if last_user and last_user.parts and last_user.parts[0].text:
            print(f"User prompt: {last_user.parts[0].text}\n")

    if not response.function_calls:
        return response.text, None

    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("Error: empty function call result.")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("Error: no function responses generated, exiting.")
    print("--------------------------------------------------------")

    tool_msg = types.Content(role="user", parts=function_responses)
    return None, tool_msg


if __name__ == "__main__":
    main()
