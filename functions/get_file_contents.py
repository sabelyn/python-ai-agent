import os
from config import MAX_FILE_CHARS

def get_file_content(working_dir: str, file_path: str) -> str:
  try:
    working_abs_path = os.path.abspath(working_dir)
    target_file = os.path.normpath(os.path.join(working_abs_path, file_path))

    is_valid_target = os.path.commonpath([target_file, working_abs_path]) == working_abs_path
    if not is_valid_target:
      return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory"
    if not os.path.isfile(target_file):
      return f"Error: File not found or is not a regular file: \"{file_path}\""

    return read_file(target_file)

  except Exception as e:
    print(e)
    return "Error: An unexpected error occurred"

def read_file(path: str) -> str:
  with open(path, "r") as f:
    content = f.read(MAX_FILE_CHARS)
    if f.read(1):
      content += f"[...File \"{path}\" truncated at {MAX_FILE_CHARS} characters]"
    return content
  