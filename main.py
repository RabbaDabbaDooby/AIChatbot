import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable is not set")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    print("Hello from ai-agent!")

    messages = [
        types.Content(role="user", parts=[types.Part(text=system_prompt)]),
        types.Content(role="model", parts=[types.Part(text="OK.")]),
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)]),
    ]

    while True:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], temperature=0
            ),
        )

        if not response.candidates:
            print("No response from model.")
            break

        candidate = response.candidates[0]

        if not candidate.content.parts or not candidate.content.parts[0].function_call:
            # Model returned a text response
            break

        # Model returned a function call
        function_calls = [part.function_call for part in candidate.content.parts]
        messages.append(candidate.content)

        for function_call in function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            print(
                f"Function call result: {function_call_result.parts[0].function_response.response}"
            )
            messages.append(function_call_result)

    if response.text:
        print(f"Generated response: {response.text}")


if __name__ == "__main__":
    main()
