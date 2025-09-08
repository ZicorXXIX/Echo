import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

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
                contents=messages
            )
        # print("RESPONSE:")
        # print(response.text)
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
