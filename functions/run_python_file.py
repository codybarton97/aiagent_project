import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_wd = os.path.abspath(working_directory)
        target_file = os.path.abspath(os.path.join(abs_wd, file_path))

        if os.path.commonpath([abs_wd, target_file]) != abs_wd:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(target_file) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args:
            for arg in args:
                command.extend(arg)
        
        complete_pro = subprocess.run(
            command, cwd=abs_wd, capture_output=True,
            text=True, timeout=30
        )

        output = []
        if complete_pro.returncode != 0:
            output.append("Process exited with code X")

        stdout_text = (complete_pro.stdout or "").strip()
        stderr_text = (complete_pro.stderr or "").strip()
        if not stdout_text and not stderr_text:
            output.append("No output produced")
            return "\n".join(output)

        if stdout_text:
            output.append(f"STDOUT:\n{stdout_text}")
        if stderr_text:
            output.append(f"STDERR:\n{stderr_text}")
        
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"

