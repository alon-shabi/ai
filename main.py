import os
import argparse
from dotenv import load_dotenv
from google import genai
from main_loop import run_agent_loop

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Verbose output")
    args = parser.parse_args()

    run_agent_loop(client, args.user_prompt, max_iterations=20, verbose=args.verbose)

if __name__ == "__main__":
    main()
