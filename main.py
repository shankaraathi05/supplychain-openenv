from env import SupplyChainEnv
import random

# Random Agent
def random_agent(state):
    action_types = ["accept", "reject", "counter"]
    supplier_id = random.randint(0, len(state["supplier_prices"]) - 1)
    action_type = random.choice(action_types)
    return (action_type, supplier_id)

# Smart Agent (basic logic)
def smart_agent(state):
    prices = state["supplier_prices"]
    budget = state["budget"]

    # choose cheapest supplier
    supplier_id = prices.index(min(prices))
    price = prices[supplier_id]

    if price < budget * 0.8:
        return ("accept", supplier_id)
    else:
        return ("counter", supplier_id)

# Run simulation
tasks = ["easy", "medium", "hard"]

for task in tasks:
    print(f"\n===== TASK: {task.upper()} =====")

    for agent_name, agent in [("Random", random_agent), ("Smart", smart_agent)]:
        env = SupplyChainEnv(task=task)
        total_reward = 0

        for episode in range(10):
            state = env.reset()
            done = False

            while not done:
                action = agent(state)
                state, reward, done = env.step(action)
                total_reward += reward

        print(f"{agent_name} Agent Total Reward: {total_reward}")
