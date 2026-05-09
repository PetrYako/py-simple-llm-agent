from config import MAX_CHARS
from utils.files import validate_target_file
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        target_file, error = validate_target_file(working_directory, file_path, "read")
        if target_file:
            with open(target_file, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                if f.read(1):
                    file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return file_content_string
        else:
            return error
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get file content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get the content of, relative to the working directory",
            ),
        },
        required=["file_path"]
    ),
)        