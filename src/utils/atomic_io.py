import json, os, tempfile

def atomic_json_dump(data, filepath):
    """Writes JSON data to a file atomically to prevent corruption."""
    parent_dir = os.path.dirname(os.path.abspath(filepath))
    fd, temp_path = tempfile.mkstemp(dir=parent_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        os.replace(temp_path, filepath)
    except Exception as e:
        os.unlink(temp_path)
        raise e
