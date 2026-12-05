import argparse
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions, call_function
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

  response = client.chat.completions.create(
    model = "openrouter/free",
    messages = messages,
    tools = available_functions
  )

  if response.usage is None:
    raise Exception("Request failed: usage is empty")

  if args.verbose:
    p_tokens = response.usage.prompt_tokens
    c_tokens = response.usage.completion_tokens
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {p_tokens}")
    print(f"Response tokens: {c_tokens}")
  
  r_msg = response.choices[0].message
  if len(r_msg.tool_calls or []) is not None:
    for tc in r_msg.tool_calls:
      result = call_function(tc, args.verbose)
      if len(result["content"]) == 0:
        raise Exception("call_function result content is empty")
    if args.verbose:
      print(f"-> {result['content']}")
      
  else:
    print(f"Response: {r_msg.content}")


if __name__ == "__main__":
  main()
