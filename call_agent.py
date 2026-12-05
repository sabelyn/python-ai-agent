from call_function import available_functions, call_function
from openai import OpenAI

Message = dict[str, str]

def call_agent(client: OpenAI, messages: list[Message], verbose: bool) -> list[Message] | None:
  msgs = messages.copy()
  response = client.chat.completions.create(
    model = "openrouter/free",
    messages = msgs,
    tools = available_functions
  )
  
  if response.usage is None:
    raise Exception("Request failed: usage is empty")
  if verbose:
    p_tokens = response.usage.prompt_tokens
    c_tokens = response.usage.completion_tokens
    print(f"Prompt tokens: {p_tokens}")
    print(f"Response tokens: {c_tokens}")

  msg = response.choices[0].message
  msgs.append(msg)
  if len(msg.tool_calls or []) > 0:
    for tc in msg.tool_calls:
      result = call_function(tc, verbose)
      if len(result["content"]) == 0:
        raise Exception("call_function result content is empty")
      msgs.append(result)
      if verbose:
        print(f"-> {result['content']}")
    return msgs
        
  else:
    print(f"Response: {msg.content}")
    return None
