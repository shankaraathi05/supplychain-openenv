import random

class SupplyChainEnv:
    def __init__(self, task="medium"):
        self.task = task

        if task == "easy":
            self.num_suppliers = 1
            self.max_rounds = 2
        elif task == "medium":
            self.num_suppliers = 3
            self.max_rounds = 3
        else:  # hard
            self.num_suppliers = 5
            self.max_rounds = 5

        self.reset()

    def reset(self):
        self.round = 0
        self.suppliers = [random.randint(70, 120) for _ in range(self.num_suppliers)]
        self.manufacturer_budget = 120
        self.demand = random.choice(["low", "medium", "high"])
        self.done = False
        return self.get_state()

    def get_state(self):
        return {
            "round": self.round,
            "supplier_prices": self.suppliers,
            "budget": self.manufacturer_budget,
            "demand": self.demand
        }

    def step(self, action):
        action_type, supplier_id = action

        reward = 0
        self.round += 1

        price = self.suppliers[supplier_id]

        if action_type == "accept":
            if price <= self.manufacturer_budget:
                base_profit = self.manufacturer_budget - price

                if self.demand == "high":
                    reward = round(base_profit * 1.5, 2)
                elif self.demand == "medium":
                    reward = base_profit
                else:
                    reward = round(base_profit * 0.5, 2)
            else:
                reward = -20

            self.done = True

        elif action_type == "reject":
            reward = -5

        elif action_type == "counter":
            reduction = random.randint(5, 15)
            self.suppliers[supplier_id] -= reduction
            reward = -2

        if self.round >= self.max_rounds:
            self.done = True

        return self.get_state(), reward, self.done