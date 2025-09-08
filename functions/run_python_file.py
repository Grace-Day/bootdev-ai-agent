# Imports
import os
import subprocess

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
