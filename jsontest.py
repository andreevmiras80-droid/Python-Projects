import json
from pathlib import Path
def get_users_name(path: Path) -> float:
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
            names = data.get("name", [])
        if names and isinstance(names, str):
            return names 
        else:
            print(f"No names found in file: {path}")
            raise ValueError("No Names")
        
             
    
    
    except FileNotFoundError:
        print(f"File not found: {path}")
        raise ValueError("File not found.")
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from file: {path}: {e}")
        raise ValueError("Invalid JSON format.")
    
print(get_users_name(Path("names.json")))  
