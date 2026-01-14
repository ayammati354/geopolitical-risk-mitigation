import random

class ConflictMitigationSimulator:
    def __init__(self, initial_risk):
        self.risk = initial_risk
        self.history = [initial_risk]

    def apply_strategy(self, strategy_name):
        strategies = {
            "multilateral_diplomacy": -0.15,
            "economic_incentives": -0.10,
            "backchannel_communication": -0.08,
            "peacekeeping_deployment": -0.05,
            "sanctions_relief": -0.12,
            "neutral_mediation": -0.20
        }
        
        reduction = strategies.get(strategy_name, 0)
        # Add some randomness to represent real-world unpredictability
        actual_reduction = reduction * random.uniform(0.5, 1.5)
        self.risk = max(0.0, self.risk + actual_reduction)
        self.history.append(round(self.risk, 2))
        return actual_reduction

    def run_simulation(self, strategy_list):
        print(f"Starting Simulation with Initial Risk: {self.risk}")
        for strategy in strategy_list:
            change = self.apply_strategy(strategy)
            print(f"Applied {strategy}: Risk changed by {round(change, 2)}. Current Risk: {round(self.risk, 2)}")
        
        return self.history

if __name__ == "__main__":
    sim = ConflictMitigationSimulator(0.85) # Starting at Critical Risk
    plan = [
        "backchannel_communication",
        "neutral_mediation",
        "economic_incentives",
        "multilateral_diplomacy"
    ]
    results = sim.run_simulation(plan)
    print(f"\nSimulation History: {results}")
