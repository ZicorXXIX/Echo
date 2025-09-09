from google.genai import types
import os

def write_file(working_directory, file_path, content):
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(os.path.join(abs_working_directory,file_path)))

    print(abs_file_path.startswith(abs_working_directory))
    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(os.path.dirname(abs_file_path)):
        try:
            os.makedirs(os.path.dirname(abs_file_path))            
        except Exception as e:
            return f'Error: "{str(e)}"'
    with open(abs_file_path, "w") as f:
        f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text content to a file within the working directory. Creates directories if they do not exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory."
            ),
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The base working directory where the file should be created or modified."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write into the file."
            ),
        },
        required=["file_path", "working_directory", "content"]
    )
)

