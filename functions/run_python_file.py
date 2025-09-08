# Imports
import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
  # Check user has provided strings
  try:
    cwd_full_path = os.path.abspath(working_directory)
    want_full_path = os.path.abspath(os.path.join(working_directory, file_path))
  except TypeError:
    return f"Error: only strings are accepted for file and directory paths."

  # Check that the inputs aren't just ""
  if not working_directory or not file_path:
    return f"Error: provide non-empty inputs."

  # Check if the file to run is within the 'working_directory' the user set
  if not want_full_path.startswith(cwd_full_path):
    return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

  # Check if it exists
  if not os.path.isfile(want_full_path):
    return f'Error: File "{file_path}" not found.'

  # Check if .py
  if not want_full_path.endswith(".py"):
    return f'Error: "{file_path}" is not a Python file.'

  # Run the file
  to_run = ['uv','run']
  to_run.append(want_full_path)
  if len(args) > 0:
    to_run.extend(args)
  try:
    run = subprocess.run(to_run, capture_output=True, timeout=30, cwd=os.path.dirname(want_full_path), text=True)
  except Exception as e:
    return f'Error: executing Python file: {e}'
  result = ''
  if not run.stdout and not run.stderr:
    result += f'No output produced.'
  if len(run.stdout) >= 1:
    result += f'STDOUT:\n{run.stdout}'
  if len(run.stderr) >= 1:
    result += f'STDERR:\n{run.stderr}'
  if run.returncode != 0:
    result += f'Process exited with code {run.returncode}'
  return result

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a Python file using uv run. Adding uv run is not needed, the function will do that.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory where the Python file to execute is, relative to the working directory. If not provided, no need to set.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to execute, including the .py extension.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="An optional Python list ([]) of arguments to include, any space should make a new item in the list. So '--verbose true' would be ['--verbose', 'true']. If not provided no need to set.",
            ),
        },
    ),
)