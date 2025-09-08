# Functions
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
from google.genai import types

def call_function(function_call_part, verbose=False):
  wd = "./calculator"
  args = {**function_call_part.args, "working_directory": wd}
  function_name = function_call_part.name
  if verbose:
    print(f"Calling function: {function_call_part.name}({function_call_part.args})")
  else:
    print(f"Calling function: {function_call_part.name}")
  match function_name:
    case "get_files_info":
      result = get_files_info(**function_call_part.args, working_directory=wd)
      ai_result = types.Content(
          role="tool",
          parts=[
              types.Part.from_function_response(
                  name=function_name,
                  response={"result": result},
              )
          ],
      )
    case "get_file_content":
      result = get_file_content(**function_call_part.args, working_directory=wd)
      ai_result = types.Content(
          role="tool",
          parts=[
              types.Part.from_function_response(
                  name=function_name,
                  response={"result": result},
              )
          ],
      )
    case "write_file":
      result = write_file(**function_call_part.args, working_directory=wd)
      ai_result = types.Content(
          role="tool",
          parts=[
              types.Part.from_function_response(
                  name=function_name,
                  response={"result": result},
              )
          ],
      )
    case "run_python_file":
      result = run_python_file(**function_call_part.args, working_directory=wd)
      ai_result = types.Content(
          role="tool",
          parts=[
              types.Part.from_function_response(
                  name=function_name,
                  response={"result": result},
              )
          ],
      )
    case _:
      return types.Content(
          role="tool",
          parts=[
              types.Part.from_function_response(
                  name=function_name,
                  response={"error": f"Unknown function: {function_name}"},
              )
          ],
      )

  return ai_result