import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        message = []
        for item in os.listdir(target_dir):
            item_path = os.path.normpath(os.path.join(target_dir, item))
            isdir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)
            message.append(f"- {item}: file_size={size} bytes, is_dir={isdir}")

        return "\n".join(message)
    except Exception:
        return f"Error: problem with get_files_info"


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
