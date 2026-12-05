import os
import subprocess
from functions.util import get_valid_path

def run_python_file(working_dir: str, file_path: str, args: list[str] | None = None) -> str:
  try:
    path = get_valid_path(working_dir, file_path)
    if path is None:
      return f"Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory"
    if not os.path.isfile(path):
      return f"Error: \"{file_path}\" does not exist or is not a regular file"
    if not path.endswith(".py"):
      return f"Error: \"{file_path}\" is not a Python file"

    command = ["python", path]
    if args:
      command.extend(args)
    
    result = subprocess.run(command, text=True, capture_output=True, timeout=30)
    output: list[str] = []
    if result.returncode > 0:
      output.append(f"Process exited with code {result.returncode}")
    if len(result.stdout) == 0 and len(result.stderr) == 0:
      output.append("No output produced")
    else:
      if len(result.stdout) > 0:
        output.append(f"STDOUT: {result.stdout}")
      if len(result.stderr) > 0:
        output.append(f"STDERR: {result.stderr}")
    return "\n".join(output)

  except Exception as e:
    return f"Error: Executing Python: {e}"


schema_run_python_file = {
  "type": "function",
  "function": {
    "name": "run_python_file",
    "description": "Executes the specified python (.py) file",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "The path to the .py file to execute, relative to the working directory"
        },
      },
    },
  }
}
