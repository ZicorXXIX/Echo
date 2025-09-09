import os
from google.genai import types

def get_files_info(working_directory, directory=None):
    working_directory = os.path.abspath(working_directory)
    target_directory = os.path.abspath(os.path.join(working_directory, directory or "."))

    # Check if target is within the working directory
    if not target_directory.startswith(working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_directory):
        return f'Error: "{directory}" is not a directory'

    result_lines = []
    try:
        items = os.listdir(target_directory)
        for item in items:
            item_path = os.path.join(target_directory, item)
            is_dir = os.path.isdir(item_path)
            file_size = os.path.getsize(item_path)
            result_lines.append(f'- {item}: file_size={file_size} bytes, is_dir={is_dir}')
    except Exception as e:
        return f'Error: {str(e)}'

    return '\n'.join(result_lines)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
