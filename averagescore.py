import json
from pathlib import Path
def average_score(path: Path) -> float:
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
            scores = data.get("scores", [])
        if scores and isinstance(scores, list):
            return sum(scores) / len(scores) 
        else:
            print(f"No scores found in file: {path}")
            raise ValueError("No scores to average.")
        
             
    
    
    except FileNotFoundError:
        print(f"File not found: {path}")
        raise ValueError("File not found.")
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from file: {path}: {e}")
        raise ValueError("Invalid JSON format.")
    
print(average_score(Path("data.json")))  
