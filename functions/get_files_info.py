import os

from google.genai import types
from utils.files import validate_target_dir

def get_files_info(working_directory, directory="."):
    files_info = []
    try:
        target_abs_path, error = validate_target_dir(working_directory, directory)
        if target_abs_path:
            for file_name in os.listdir(target_abs_path):
                path_to_file = os.path.join(target_abs_path, file_name)
                info = f"- {file_name}: file_size={os.path.getsize(path_to_file)} bytes, is_dir={os.path.isdir(path_to_file)}"
                files_info.append(info)
    except Exception as e: 
        error = f"Error: {e}"
    return f"""Result for {"current" if directory == "." else directory}:
        {error if error else "\n\t".join(files_info)}"""


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)        
    