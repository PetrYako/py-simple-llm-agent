import os

def validate_target_dir(working_directory, directory):
    try:
        work_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(work_abs_path, directory))
        valid_target_dir = os.path.commonpath([work_abs_path, target_abs_path]) == work_abs_path
        error = None
        if not valid_target_dir:
            error = f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_abs_path):
            error = f'Error: "{directory}" is not a directory'
        return None if error else target_abs_path, error
    except Exception as e:
        return None, f"Error: {e}"


def validate_target_file(working_directory, file_path, action: str):
    try:
        work_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(work_abs_path, file_path))
        valid_target_dir = os.path.commonpath([work_abs_path, target_abs_path]) == work_abs_path
        error = None
        if not valid_target_dir:
            error = f'Error: Cannot {action} "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_abs_path) and action == "write":
            error = f'Error: Cannot {action} to "{file_path}" as it is a directory'
        if not os.path.isfile(target_abs_path) and action in ["read", "execute"]:
            error = f'Error: "{file_path}" does not exist or is not a regular file'
        return None if error else target_abs_path, error
    except Exception as e:
        return None, f"Error: {e}"        