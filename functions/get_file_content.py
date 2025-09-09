import os
from os.path import isdir, isfile
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    working_directory = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    print(target_file)

    if not target_file.startswith(working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            more_data = f.read(1)
        if more_data:
            file_content_string += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string
    except Exception as e:
        return f'Error: {str(e)}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a specific file within the working directory. Returns the file content, truncated if it's too large.the working directory is present get its content do not ask user for directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The root working directory. File must be inside this directory.",
            ),
        },
        required=["file_path", "working_directory"],
    )
)
