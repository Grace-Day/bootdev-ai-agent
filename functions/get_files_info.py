# Imports
import os

def get_files_info(working_directory, directory="."):
  # Check user has provided strings
  try:
    cwd_full_path = os.path.abspath(working_directory)
    want_full_path = os.path.abspath(os.path.join(working_directory, directory))
  except TypeError:
    return f"Error: provide strings for your directories"

  # Check that those strings aren't just ""
  if not working_directory or not directory:
    return f"Error: provide non-empty strings for your directories"

  # Check if the directory to list is within the 'working_directory' the user set
  if not want_full_path.startswith(cwd_full_path):
    return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

  # Check if it is actually a directory
  if not os.path.isdir(want_full_path):
    return f'Error: "{want_full_path.split('/')[-1]}" is not a directory'

  # Create the listing
  listing = []
  for file in os.listdir(want_full_path):
    file_path = os.path.join(want_full_path, file)
    size = os.path.getsize(file_path)
    is_dir = os.path.isdir(file_path)
    size = 0
    if not is_dir:
      size = os.path.getsize(file_path)
    listing.append(f" - {file}: file_size={size} bytes, is_dir={str(is_dir)}")
  return "\n".join(sorted(listing))