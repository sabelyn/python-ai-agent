import os
from config import MAX_FILE_CHARS
from functions.util import get_valid_path

def get_file_content(working_dir: str, file_path: str) -> str:
  try:
    target_file = get_valid_path(working_dir, file_path)
    if target_file is None:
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


schema_get_file_content = {
  "type": "function",
  "function": {
    "name": "get_file_content",
    "description": "Reads the content of the specified file relative to the working directory",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "The path to the file to read, relative to the working directory"
        },
      },
    },
  }
}
