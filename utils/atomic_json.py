import json, os, fcntl, tempfile

def atomic_write_json(path, data):
    """Writes JSON atomically using fcntl and temp files."""
    with open(path, 'a+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        with tempfile.NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as tf:
            json.dump(data, tf, indent=2)
            temp_path = tf.name
        os.replace(temp_path, path)
        fcntl.flock(f, fcntl.LOCK_UN)
