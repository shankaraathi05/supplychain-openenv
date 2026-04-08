from fastapi import FastAPI
from env import SupplyChainEnv

app = FastAPI()

env = SupplyChainEnv()

@app.post("/reset")
def reset():
    state = env.reset()
    return state

@app.post("/step")
def step(action: dict):
    action_type = action.get("action_type")
    supplier_id = action.get("supplier_id")

    state, reward, done = env.step((action_type, supplier_id))

    return {
        "state": state,
        "reward": reward,
        "done": done
    }
