import os
from functions.util import get_valid_path

class FileInfo:
  def __init__(self, name: str, size: int, is_dir: bool) -> None:
    self.name = name
    self.size = size
    self.is_dir = is_dir

def get_files_info(working_dir: str, directory: str) -> str:
  try:
    target_dir = get_valid_path(working_dir, directory)
    if target_dir is None:
      return f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory"
    if not os.path.isdir(target_dir):
      return f"Error: \"{directory}\" is not a directory"

    files_info = list_files(target_dir)
    return "\n".join(
      map(lambda f: f"- {f.name}: file_size={f.size} bytes, is_dir={f.is_dir}", files_info)
    )

  except Exception as e:
    print(e)
    return "Error: An unexpected error occurred"

def list_files(directory: str) -> list[FileInfo]:
  contents = os.listdir(directory)
  return list(map(
    lambda f_name: FileInfo(f_name, os.path.getsize(os.path.join(directory, f_name)), os.path.isdir(os.path.join(directory, f_name))),
    contents
  ))

schema_get_files_info = {
  "type": "function",
  "function": {
    "name": "get_files_info",
    "description": "Lists files in a specified directory relative to the working directory, providing file size and whether each is a directory",
    "parameters": {
      "type": "object",
      "properties": {
        "directory": {
          "type": "string",
          "description": "Directory path from which to list files, relative to the working directory (default is the working directory itself)",
          "default": ""
        },
      },
    },
  }
}
