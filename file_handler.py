"""Functions for permanently saving and loading student records."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "students.json"


def load_data():
    """Load records from JSON. Return an empty list if the file is missing."""
    try:
        if not DATA_FILE.exists():
            DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
            DATA_FILE.write_text("[]", encoding="utf-8")
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("The data file must contain a list of students.")
        return data
    except json.JSONDecodeError as error:
        raise ValueError("The student data file contains invalid JSON.") from error


def save_data(students):
    """Save all student records to the JSON file."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)
