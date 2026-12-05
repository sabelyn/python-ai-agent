import os

def get_valid_path(working_dir: str, path: str) -> str | None:
  working_abs = os.path.abspath(working_dir)
  target_path = os.path.normpath(os.path.join(working_abs, path))
  if os.path.commonpath([working_abs, target_path]) != working_abs:
    return None
  return target_path
