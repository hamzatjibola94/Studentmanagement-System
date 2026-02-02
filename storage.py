import json
from typing import Any


class Storage:
    """
    Responsible for persistence (saving/loading).
    """

    def __init__(self, filename: str):
        self.filename = filename

    def load(self) -> dict[str, Any]:
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            # First run
            return {"students": [], "courses": [], "enrollments": []}
        except json.JSONDecodeError:
            # Corrupted JSON 
            return {"students": [], "courses": [], "enrollments": []}

    def save(self, data: dict[str, Any]) -> None:
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
