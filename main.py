import os
import argparse
from config import MAX_ITERATIONS
from prompts import system_prompt
from call_function import available_functions, call_function
from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    parser = argparse.ArgumentParser(description="Chat with OpenRouter API")
    parser.add_argument("user_prompt", type=str, help="The prompt to send to the API")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": args.user_prompt
                }
            ]
    
    if args.verbose:
        print("User prompt:", args.user_prompt)

    for _ in range(MAX_ITERATIONS):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )

        if not response.usage:
            raise RuntimeError("API response appears to be malformed")

        if args.verbose:
            print("Prompt tokens:", response.usage.prompt_tokens)
            print("Response tokens:", response.usage.completion_tokens)

        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:
            print(message.content)
            return

        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)
            if not result_message.get("content"):
                raise RuntimeError(f"Function {tool_call.function.name} returned no content")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)

    raise SystemExit(f"Stopped after {MAX_ITERATIONS} iterations without a final answer")


if __name__ == "__main__":
    main()