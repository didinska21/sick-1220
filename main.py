from pathlib import Path


# Write the 126-character entry as exact bytes, no trailing newline.
entry = b"Can't come in today: my voice is gone, but my cough has learned to say 'per my last email,' and it's already started a thread."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
