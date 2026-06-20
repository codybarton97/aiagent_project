import os
from google.genai import types
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content of file",
            ),
        },
        required=["file_path", "content"],
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_wd = os.path.abspath(working_directory)
        target_file = os.path.abspath(os.path.join(abs_wd, file_path))

        if os.path.commonpath([abs_wd, target_file]) != abs_wd:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(target_file)
        try:
            os.makedirs(parent_dir, exist_ok=True)
        except Exception as e:
            return f"Error: {e}"

        try:
            with open(target_file, "w") as f:
                f.write(content)
        except Exception as e:
            return f"Error: {e}"

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"