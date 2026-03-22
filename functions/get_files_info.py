import os

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot access "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        entries = os.listdir(target_dir)

        result = []
        for entry in entries:
            full_path = os.path.join(target_dir, entry)
            is_dir = os.path.isdir(full_path)
            size = os.path.getsize(full_path)
            result.append(f"{entry} - {'dir' if is_dir else 'file'} - {size} bytes")

        return "\n".join(result)

    except Exception as e:
        return f"Error: {str(e)}"
