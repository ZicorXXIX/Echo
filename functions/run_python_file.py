from google.genai import types
import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_directory, file_path))

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        result = subprocess.run(
                ['python', abs_file_path, *args],
                capture_output=True,
                text=True,
                timeout=30,
                cwd=abs_working_directory
                )
        print(result)
        output = f'STDOUT:"{result.stdout}"\nSTDERR:"{result.stderr}"\n' 
        if result.returncode != 0:
            output += f'Process exited with code "{result.returncode}"'
        if not result.stdout:
            return "No output produced."
        return output
    
    except Exception as e:
        return f'Error: "{str(e)}"'



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python script with optional arguments, restricted to a given working directory. Use tools to list all files in working directory and then if the file is present execute do no ask user for files loactaion",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory."
            ),
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The root working directory where the script should be executed."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional command-line arguments to pass to the script."
            )
        },
        required=["file_path", "working_directory"]
    )
)

