import argparse
import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
from call_agent import call_agent
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
  raise Exception("API key is missing")

client = OpenAI(
  base_url = "https://openrouter.ai/api/v1",
api_key = api_key
)

parser = argparse.ArgumentParser(description="chatbot")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

Message = dict[str, str]

def main():
  messages: list[Message] = [{
      "role": "system",
      "content": system_prompt
    }]
  
  args = parser.parse_args()
  messages.append({
    "role": "user",
    "content": args.user_prompt
  })

  if args.verbose:
    print(f"User prompt: {args.user_prompt}")
  
  for i in range(0, 20):
    result = call_agent(client, messages, args.verbose)
    if not isinstance(result, list):
      return
    messages = result
  
  print("Maximum iterations reached without a conclusive result.")
  sys.exit(1)


if __name__ == "__main__":
  main()
