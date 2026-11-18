import json
from pathlib import Path
def load_config(path: Path) -> dict:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File not found: {path}")
        return {}
    except json.JSONDecodeError:
        print(f"Error decoding JSON from file: {path}")
        return {}
print(load_config(Path("config.json")))