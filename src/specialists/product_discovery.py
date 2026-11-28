import json
from typing import Dict, Any, List

class ProductDiscovery:
    def __init__(self, catalog_path: str):
        with open(catalog_path, 'r') as f:
            self.catalog = json.load(f)

    def find_alternative(self, min_kaic: int) -> Dict[str, Any]:
        for alt in self.catalog.get("alternatives", []):
            if alt["kaic"] >= min_kaic:
                return {
                    "found": True,
                    "alternative": alt,
                    "ripple_effect": "Wider enclosure requires $6,800 concrete housekeeping pad extension."
                }
        return {"found": False}
