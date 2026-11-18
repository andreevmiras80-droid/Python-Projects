import json
from pathlib import Path
def average_score(path: Path) -> float:
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
                        
            data = json.load(f)
        if data and isinstance(data, dict):
            scores = data.get("scores", [])
        else:
            raise ValueError("Doesn't exist")
            
        if scores and all(isinstance(x, (int, float)) for x in scores):    
       
            return sum(scores) / len(scores) 
        else:
        
            raise ValueError("No scores to average.")
        
             
    
    
    except FileNotFoundError:
        
        raise ValueError("File not found.")
    except json.JSONDecodeError as e:
        
        raise ValueError("Invalid JSON format.") from e
    
print(average_score(Path("broken.json")))  
