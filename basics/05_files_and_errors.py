"""Lesson 5: Reading/writing JSON files and handling errors with try/except."""

import json
from pathlib import Path

# Store data in a temporary demo file inside this folder
data_file = Path(__file__).parent / "demo_data.json"

sample_notes = [
    {"id": 1, "note": "Learn Python basics"},
    {"id": 2, "note": "Build a CLI project without frameworks"},
]

# Writing JSON to a file (with-statement closes the file automatically)
with data_file.open("w", encoding="utf-8") as file:
    json.dump(sample_notes, file, indent=2)
print(f"Saved {len(sample_notes)} notes to {data_file.name}")

# Reading JSON back and handling possible errors safely
try:
    with data_file.open("r", encoding="utf-8") as file:
        loaded = json.load(file)
    print("Loaded notes:", loaded)
except FileNotFoundError:
    print("File does not exist yet.")
except json.JSONDecodeError:
    print("File contains invalid JSON.")

# Clean up the demo file
if data_file.exists():
    data_file.unlink()
    print(f"Cleaned up {data_file.name}")
