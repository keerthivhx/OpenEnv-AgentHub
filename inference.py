import os
import requests
import time

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:7860")
MODEL_NAME = os.getenv("MODEL_NAME", "heuristic-agent")
HF_TOKEN = os.getenv("HF_TOKEN", "")

def run_agent():
    print(f"--- Starting Agent Loop ({MODEL_NAME}) ---")
    session_id = "agent_test_session"
    
    # Reset Environment
    print("[1] Resetting environment (Task 3 - Hard Difficulty)...")
    res = requests.post(f"{API_BASE_URL}/reset", json={"session_id": session_id, "difficulty": "hard"})
    
    if res.status_code != 200:
        print("Failed to reset environment:", res.text)
        return
        
    obs = res.json()["observation"]
    print(f"Goal: {obs['task_description']}")
    
    # Pre-defined heuristic actions for Task 3 (Login -> Search -> Click result_1)
    actions = [
        {"type": "click_button", "target": "login_btn", "value": None},
        {"type": "fill_form", "target": "search_box", "value": "OpenEnv"},
        {"type": "click_button", "target": "search_btn", "value": None},
        {"type": "click_button", "target": "result_1", "value": None}
    ]
    
    total_reward = 0.0
    
    for i, action in enumerate(actions, 1):
        print(f"\n[Step {i}] Action: {action}")
        
        # Add latency specifically to simulate "thinking" to allow UI viewers a chance to see
        time.sleep(1.5)
        
        step_res = requests.post(f"{API_BASE_URL}/step", json={"session_id": session_id, "action": action})
        if step_res.status_code != 200:
            print("Step failed:", step_res.text)
            break
            
        data = step_res.json()
        reward = data["reward"]
        done = data["done"]
        info = data["info"]
        
        print(f"Reward this step: {reward} | Done: {done} | Info: {info['msg']}")
        
        if done:
            break
            
    print("\n--- Final Results ---")
    # Get final state from /state
    state_res = requests.get(f"{API_BASE_URL}/state?session_id={session_id}")
    final_state = state_res.json()
    print(f"Cumulative Reward: {final_state['reward']}")
    print("Agent completed successfully!" if final_state['done'] else "Agent did not finish.")

if __name__ == "__main__":
    try:
        run_agent()
    except Exception as e:
        print(f"Error running agent loop: {e}")
