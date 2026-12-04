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

def main():
  args = parser.parse_args()

  response = client.chat.completions.create(
    model = "openrouter/free",
    messages = [
      {
        "role": "user",
        "content": args.user_prompt
      }
    ]
  )

  if response.usage is None:
    raise Exception("Request failed: usage is empty")

  p_tokens = response.usage.prompt_tokens
  c_tokens = response.usage.completion_tokens
  text = response.choices[0].message.content

  print(f"Prompt tokens: {p_tokens}")
  print(f"Response tokens: {c_tokens}")
  print(f"Response: {text}")


if __name__ == "__main__":
  main()
