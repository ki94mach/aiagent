import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path))
         
        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]
        
        if args:
            command.extend(args)
        
        result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        result_str = str()
        if result.returncode != 0:
            result_str += f"Process exited with code {result.returncode}"
        if not result.stdout and not result.stderr:
            result_str += "No output produced"
        else:
            if result.stdout:
                result_str += f'STDOUT: {result.stdout}'
            if result.stderr:
                result_str += f'STDERR: {result.stderr}'
        return result_str

    except Exception as e:
        return f"Error: executing Python file: {e}"

