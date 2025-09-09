import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from config import system_prompt, available_functions
from functions.call_function import call_function
import traceback

def main():
    load_dotenv()

    try:
        user_prompt = sys.argv[1]
        verbose = "--verbose" in sys.argv[1:]
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)
        messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
        response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    tools=[available_functions],
                    ),
            )
        function_calls = response.function_calls
        if function_calls:
            try:
                function_call_result = call_function(function_calls[0], verbose=verbose)
            except Exception as e:
                print(f"Error during function call: {e}")
                traceback.print_exc()
                sys.exit(1)

            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

            return


        print(response.text)
        if verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    except:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here"')
        print('Example: python main.py "How do I build a calculator app?"')
        print("Error: Provide valid argv")
        sys.exit(1)

if __name__  == "__main__":
    main()
