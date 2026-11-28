from z3 import *
from typing import Dict, Any, Tuple

class SpecAuditor:
    def audit(self, spec: Dict[str, Any], submittal: Dict[str, Any]) -> Tuple[bool, str]:
        s = Solver()

        # Variables
        v = Real('voltage')
        k = Real('kaic')

        # Constraints
        s.add(v == submittal.get("voltage", 0))
        s.add(k == submittal.get("kaic", 0))

        # Requirements
        s.add(v == spec.get("voltage", 13.8))
        s.add(k >= spec.get("min_kaic", 65))

        if s.check() == sat:
            return True, "COMPLIANT"
        else:
            # UNSAT Core Generation
            core = s.unsat_core()
            return False, f"VIOLATION: {core}"
