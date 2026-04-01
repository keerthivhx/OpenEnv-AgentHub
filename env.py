import logging
from typing import Dict, Any, Tuple, List
from tasks import Task1, Task2, Task3

logger = logging.getLogger(__name__)

class BrowserEnvironment:
    def __init__(self, difficulty: str = "easy"):
        self.difficulty = difficulty
        self.state: Dict[str, Any] = {}
        self.action_history: List[Dict[str, Any]] = []
        self.done = False
        self.reward = 0.0
        
        # Load tasks based on difficulty
        if difficulty == "easy":
            self.current_task = Task1()
        elif difficulty == "medium":
            self.current_task = Task2()
        elif difficulty == "hard":
            self.current_task = Task3()
        else:
            logger.warning(f"Unknown difficulty {difficulty}, defaulting to easy")
            self.current_task = Task1()
            
    def reset(self) -> Dict[str, Any]:
        self.action_history = []
        self.done = False
        self.reward = 0.0
        self.current_task.reset()
        self.state = self.current_task.get_initial_state()
        return self._get_observation()

    def step(self, action: Dict[str, Any]) -> Tuple[Dict[str, Any], float, bool, Dict[str, Any]]:
        self.action_history.append(action)
        
        if self.done:
            return self._get_observation(), 0.0, True, {"msg": "Episode already done."}
            
        step_reward, self.done, msg = self.current_task.step(action, self.state)
        
        info = {
            "msg": msg,
            "action_history_length": len(self.action_history),
            "difficulty": self.difficulty
        }
        
        self.reward += step_reward
        
        # Cap reward to standard 0.0 to 1.0 (though it shouldn't realistically exceed 1.0 per instructions)
        self.reward = max(0.0, min(1.0, self.reward))

        return self._get_observation(), step_reward, self.done, info

    def _get_observation(self) -> Dict[str, Any]:
        return {
            "ui_state": self.state,
            "task_description": self.current_task.description
        }
        
    def get_state(self) -> Dict[str, Any]:
        return {
            "observation": self._get_observation(),
            "reward": self.reward,
            "done": self.done,
            "action_history": self.action_history,
            "difficulty": self.difficulty
        }
