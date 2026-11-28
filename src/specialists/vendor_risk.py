import json
from typing import Dict, Any

class VendorRiskScreen:
    def __init__(self, registry_path: str):
        with open(registry_path, 'r') as f:
            self.registry = json.load(f)

    def screen(self, vendor_id: str, bid_value: float) -> Dict[str, Any]:
        vendor = self.registry.get("vendors", {}).get(vendor_id)
        if not vendor:
            return {"status": "INSUFFICIENT_EVIDENCE", "reason": "Vendor not found in registry"}

        if vendor["osha_emr"] > 1.0:
            return {"status": "REJECTED", "reason": f"OSHA EMR {vendor['osha_emr']} exceeds 1.0 threshold"}

        # EPISTEMIC ABSTENTION: Missing mandatory certs must halt before bonding check
        if "UL-1558" not in vendor["certs"]:
            return {"status": "INSUFFICIENT_EVIDENCE", "reason": "Missing mandatory UL-1558 certification document"}

        if vendor["bonding_limit"] < 1.5 * bid_value:
            return {"status": "REJECTED", "reason": "Bonding capacity insufficient for bid value"}

        return {"status": "APPROVED"}