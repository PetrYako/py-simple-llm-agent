import subprocess

from utils.files import validate_target_file
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        target_file, error = validate_target_file(
            working_directory, file_path, "execute"
        )
        if target_file:
            if not target_file.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file'
            command = ["python", target_file]
            if args:
                command.extend(args)
            result = subprocess.run(
                command,
                cwd=working_directory,
                capture_output=True,
                text=True,
                timeout=30,
            )
            result_str = ""
            if result.returncode != 0:
                result_str += f'Process existed with code {result.returncode}'
            if not result.stdout and not result.stderr:
                result_str += "No output produced"
            if result.stdout:
                result_str += f"STDOUT: {result.stdout}"
            if result.stderr:
                result_str += f"STDERR: {result.stderr}"
            return result_str    
        else:
            return error
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python file directly when the user asks to run or execute a script. Do not check if the file exists first - assume the path provided is correct.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Python run arguments",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"]
    ),
)