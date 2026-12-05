import json
from collections.abc import Callable
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

available_functions = [
  schema_get_file_content,
  schema_get_files_info,
  schema_run_python_file,
  schema_write_file
]

func_map: dict[str, Callable[..., str]] = {
  "get_file_content": get_file_content,
  "get_files_info": get_files_info,
  "run_python_file": run_python_file,
  "write_file": write_file
}

def call_function(tool_call, verbose: bool) -> dict:
  id, name, arguments = tool_call.id, tool_call.function.name, tool_call.function.arguments
  args = json.loads(arguments or "{}")
  if verbose:
    print(f" - Calling function: {name}({args})")
  else:
    print(f" - Calling function: {name}")

  result = {
    "role": "tool",
    "tool_call_id": id,
    "content": ""
  }

  if name not in func_map:
    result["content"] = f"Error: Unknown function name: {name}"
  
  to_call = func_map[name]
  result["content"] = to_call("./calculator", **args)
  return result
