import numpy as np
from typing import Dict, Any, List

class ScheduleRiskForecaster:
    def forecast(self, stages: List[Dict[str, Any]], iterations: int = 10000) -> Dict[str, Any]:
        if not stages:
            return {
                "p10_weeks": 0.0,
                "p50_weeks": 0.0,
                "p90_weeks": 0.0,
                "critical_path_slip_probability": 0.0,
            }

        durations = []
        for _ in range(iterations):
            total_duration = sum(
                np.random.triangular(s["p10"], s["p50"], s["p90"]) for s in stages
            )
            durations.append(total_duration)

        p10 = float(np.percentile(durations, 10))
        p50 = float(np.percentile(durations, 50))
        p90 = float(np.percentile(durations, 90))

        return {
            "p10_weeks": p10,
            "p50_weeks": p50,
            "p90_weeks": p90,
            "critical_path_slip_probability": float(np.mean(np.array(durations) > 22.0)),
        }
