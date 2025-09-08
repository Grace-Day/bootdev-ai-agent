# Imports
import os

def write_file(working_directory, file_path, content):
  # Check user has provided strings
  try:
    cwd_full_path = os.path.abspath(working_directory)
    want_full_path = os.path.abspath(os.path.join(working_directory, file_path))
  except TypeError:
    return f"Error: only strings are accepted."
  if not isinstance(content, str):
    return f"Error: only strings are accepted."

  # Check that those strings aren't just ""
  if not working_directory or not file_path or not content:
    return f"Error: provide non-empty strings."

  # Check if the file to write is within the 'working_directory' the user set
  if not want_full_path.startswith(cwd_full_path):
    return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

  # Check if already exists as a directory name
  if os.path.isdir(want_full_path):
    return f'Error: Not writing file "{file_path}". Destination exists and is a directory.'

  # Create directory structure
  try:
    os.makedirs(os.path.dirname(want_full_path), exist_ok=True)
  except Exception as e:
    return f"Error: {e}"

  # Write the file
  try:
    with open(want_full_path, "w") as f:
      f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
  except Exception as e:
    return f"Error: {e}"