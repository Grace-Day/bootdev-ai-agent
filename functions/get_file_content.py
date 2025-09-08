# Imports
import os
from google.genai import types

# Variables
MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
  # Check user has provided strings
  try:
    cwd_full_path = os.path.abspath(working_directory)
    want_full_path = os.path.abspath(os.path.join(working_directory, file_path))
  except TypeError:
    return f"Error: provide strings for your directory and file"

  # Check that those strings aren't just ""
  if not working_directory or not file_path:
    return f"Error: provide non-empty strings for your directory and file"

  # Check if the file to read is within the 'working_directory' the user set
  if not want_full_path.startswith(cwd_full_path):
    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

  # Check if it is actually a file
  if not os.path.isfile(want_full_path):
    return f'Error: File not found or is not a regular file: "{want_full_path.split('/')[-1]}"'

  # Create the listing
  listing = []
  with open(want_full_path, "r") as f:
    file_contents = f.read(MAX_CHARS)
    listing.append(file_contents)
    if len(f.read()) > MAX_CHARS:
      listing.append(f'[...File "{want_full_path.split('/')[-1]}" truncated at {MAX_CHARS} characters]')
  return "\n".join(sorted(listing))

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a file in the specified directory, if it is longer than {MAX_CHARS} characters it will be truncated.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to read files from, relative to the working directory. If not provided, read files in the working directory itself.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to read including it's extension.",
            ),
        },
    ),
)