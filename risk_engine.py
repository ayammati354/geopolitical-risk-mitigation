import json

class GeopoliticalRiskEngine:
    def __init__(self):
        self.indicators = {
            "military_mobilization": 0.0,
            "diplomatic_tension": 0.0,
            "economic_sanctions": 0.0,
            "cyber_attacks": 0.0,
            "nuclear_rhetoric": 0.0
        }
        self.weights = {
            "military_mobilization": 0.35,
            "diplomatic_tension": 0.15,
            "economic_sanctions": 0.10,
            "cyber_attacks": 0.15,
            "nuclear_rhetoric": 0.25
        }

    def update_indicator(self, name, value):
        if name in self.indicators:
            self.indicators[name] = max(0.0, min(1.0, value))

    def calculate_total_risk(self):
        total_risk = sum(self.indicators[i] * self.weights[i] for i in self.indicators)
        return total_risk

    def get_risk_level(self, score):
        if score < 0.3: return "LOW - Maintain Diplomacy"
        if score < 0.5: return "MODERATE - Increase Mediation"
        if score < 0.7: return "HIGH - Urgent De-escalation Required"
        return "CRITICAL - Immediate Crisis Management Protocol"

    def generate_report(self):
        score = self.calculate_total_risk()
        level = self.get_risk_level(score)
        report = {
            "risk_score": round(score, 2),
            "risk_level": level,
            "breakdown": self.indicators
        }
        return report

if __name__ == "__main__":
    engine = GeopoliticalRiskEngine()
    
    # Example Scenario: High Tension in Eastern Europe
    engine.update_indicator("military_mobilization", 0.8)
    engine.update_indicator("diplomatic_tension", 0.9)
    engine.update_indicator("cyber_attacks", 0.6)
    engine.update_indicator("nuclear_rhetoric", 0.4)
    
    report = engine.generate_report()
    print(json.dumps(report, indent=4))
