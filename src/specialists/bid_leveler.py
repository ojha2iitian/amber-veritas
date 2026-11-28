import json
from typing import Dict, Any, List

class BidLeveler:
    def __init__(self, standard_rates_path: str):
        with open(standard_rates_path, 'r') as f:
            self.rates = json.load(f)

    def level_bid(self, raw_bid: Dict[str, Any]) -> Dict[str, Any]:
        cost = raw_bid.get("quoted_price", 0.0)
        incoterm = raw_bid.get("incoterm", "EXW")

        # Apply deterministic multipliers
        if incoterm == "EXW":
            cost *= self.rates["freight_multiplier"] * self.rates["insurance_multiplier"]

        # Add missing scope allowances if excluded
        exclusions = raw_bid.get("exclusions", [])
        if "crane" in exclusions:
            cost += self.rates["crane_offloading_allowance"]
        if "seismic" in exclusions:
            cost += self.rates["seismic_calc_allowance"]
        if "FAT" in exclusions:
            cost += self.rates["factory_witness_test_allowance"]

        return {
            "vendor_id": raw_bid.get("vendor_id"),
            "leveled_cost": cost,
            "adjustments_made": exclusions
        }
