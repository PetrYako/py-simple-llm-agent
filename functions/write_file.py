import os

from google.genai import types

from utils.files import validate_target_file


def write_file(working_directory, file_path, content):
    try:
        target_file, error = validate_target_file(working_directory, file_path, "write")
        if error is None and target_file:
            os.makedirs(os.path.dirname(target_file), exist_ok=True)
            with open(target_file, "w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        else:
            return error
    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write to specified file or create a new file with content, relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the existing or new file, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write or overwrite"
            )
        },
        required=["file_path"]
    ),
)
