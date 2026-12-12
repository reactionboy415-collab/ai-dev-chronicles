import json, fcntl, os

def atomic_write_json(path, data):
    """Writes JSON data atomically using fcntl for process locking."""
    with open(path, "a+") as lock_file:
        fcntl.flock(lock_file, fcntl.LOCK_EX)
        temp_path = f"{path}.tmp"
        with open(temp_path, "w") as f:
            json.dump(data, f, indent=4)
        os.replace(temp_path, path)

# Usage: atomic_write_json("db.json", {"updated_at": 1715432000})
