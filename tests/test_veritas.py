import pytest
from src.specialists.bid_leveler import BidLeveler
from src.specialists.spec_auditor import SpecAuditor
from src.specialists.vendor_risk import VendorRiskScreen

def test_bid_leveler():
    leveler = BidLeveler("data/standard_rates.json")
    res = leveler.level_bid({"quoted_price": 410000, "incoterm": "EXW", "exclusions": ["crane"]})
    assert res["leveled_cost"] > 410000

def test_spec_auditor():
    auditor = SpecAuditor()
    compliant, _ = auditor.audit({"voltage": 13.8, "min_kaic": 65}, {"voltage": 13.8, "kaic": 50})
    assert not compliant

def test_vendor_risk():
    screen = VendorRiskScreen("data/vendor_registry.json")
    res = screen.screen("titan", 500000.0)
    assert res["status"] == "INSUFFICIENT_EVIDENCE"