import json
from pathlib import Path
import numpy as np
def load_shop(path: Path) -> float:
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
            names = data.get("name", [])
            prices = data.get("price", [])
            solds = data.get("sold", [])
            if names and isinstance(names, list) and prices and isinstance(prices, list) and solds and isinstance(solds, list):
                revenue = prices * solds
                return revenue
            for x in np.argmax(revenue):
                print(f"Best selling item: {names[x]} with revenue: {revenue[x]}")
           
       
    except FileNotFoundError:
        raise ValueError("File not found.")
    except json.JSONDecodeError as e:    
        raise ValueError("Invalid JSON format.")
print(load_shop(Path("shop.json")))    