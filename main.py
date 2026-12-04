import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI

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
  messages: list[Message] = []
  
  args = parser.parse_args()
  messages.append({
    "role": "user",
    "content": args.user_prompt
  })

  response = client.chat.completions.create(
    model = "openrouter/free",
    messages = messages
  )

  if response.usage is None:
    raise Exception("Request failed: usage is empty")

  p_tokens = response.usage.prompt_tokens
  c_tokens = response.usage.completion_tokens
  text = response.choices[0].message.content

  if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {p_tokens}")
    print(f"Response tokens: {c_tokens}")
  
  print(f"Response: {text}")


if __name__ == "__main__":
  main()
