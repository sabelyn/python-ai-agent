import os
from functions.util import get_valid_path

def write_file(working_dir: str, file_path: str, content: str) -> str:
  try:
    target_file = get_valid_path(working_dir, file_path)
    if target_file is None:
      return f"Error: Cannot write \"{file_path}\" as it is outside the permitted working directory"
    if os.path.isdir(target_file):
      return f"Error: Cannot write to \"{file_path}\" as it is a directory"

    os.makedirs(os.path.dirname(target_file), exist_ok=True)
    with open(target_file, "w") as f:
      f.write(content)
    
    return f"Successfully wrote to \"{file_path}\" ({len(content)} characters written)"

  except Exception as e:
    print(e)
    return "Error: An unexpected error has occurred"