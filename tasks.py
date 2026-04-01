from typing import Dict, Any, Tuple
from grader import Grader

class BaseTask:
    def __init__(self):
        self.description = ""
        
    def reset(self):
        pass
        
    def get_initial_state(self) -> Dict[str, Any]:
        return {}
        
    def step(self, action: Dict[str, Any], state: Dict[str, Any]) -> Tuple[float, bool, str]:
        return 0.0, False, ""

class Task1(BaseTask):
    def __init__(self):
        super().__init__()
        self.description = "Task 1: Click the 'submit_btn'."
        
    def get_initial_state(self) -> Dict[str, Any]:
        return {
            "dom_elements": [
                {"id": "submit_btn", "type": "button", "attributes": {"text": "Submit", "class": "primary"}},
                {"id": "cancel_btn", "type": "button", "attributes": {"text": "Cancel", "class": "secondary"}}
            ],
            "current_page": "home",
            "form_data": {}
        }
        
    def step(self, action: Dict[str, Any], state: Dict[str, Any]) -> Tuple[float, bool, str]:
        return Grader.evaluate_task1(action, state)


class Task2(BaseTask):
    def __init__(self):
        super().__init__()
        self.description = "Task 2: Fill name and email correctly and submit. Expected name: 'test_user', Expected email: 'user@test.com'"
        self.expected_name = "test_user"
        self.expected_email = "user@test.com"
        self.form_data = {"name": "", "email": ""}
        
    def reset(self):
        self.form_data = {"name": "", "email": ""}
        
    def get_initial_state(self) -> Dict[str, Any]:
        return {
            "dom_elements": [
                {"id": "name_input", "type": "input", "attributes": {"placeholder": "Enter Name...", "value": self.form_data.get("name", "")}},
                {"id": "email_input", "type": "input", "attributes": {"placeholder": "Enter Email...", "value": self.form_data.get("email", ""), "type": "email"}},
                {"id": "submit_btn", "type": "button", "attributes": {"text": "Submit Form", "class": "primary"}}
            ],
            "current_page": "form_page",
            "form_data": self.form_data
        }
        
    def step(self, action: Dict[str, Any], state: Dict[str, Any]) -> Tuple[float, bool, str]:
        action_type = action.get("type", "")
        target = action.get("target", "")
        value = action.get("value", "")
        
        # State transitions
        if action_type == "fill_form":
            if target == "name_input":
                self.form_data["name"] = value
                state["form_data"] = self.form_data
            elif target == "email_input":
                self.form_data["email"] = value
                state["form_data"] = self.form_data
                
        return Grader.evaluate_task2(action, state, self.expected_name, self.expected_email)


class Task3(BaseTask):
    def __init__(self):
        super().__init__()
        self.description = "Task 3: Login -> Search -> Click result (result_1)."
        self.stage = "login"
        
    def reset(self):
        self.stage = "login"
        
    def get_initial_state(self) -> Dict[str, Any]:
        return self._get_state_for_stage()
        
    def _get_state_for_stage(self) -> Dict[str, Any]:
        if self.stage == "login":
            return {
                "dom_elements": [
                    {"id": "login_btn", "type": "button", "attributes": {"text": "Login to Portal", "class": "primary"}}
                ], 
                "current_page": "login",
                "form_data": {}
            }
        elif self.stage == "search":
            return {
                "dom_elements": [
                    {"id": "search_box", "type": "input", "attributes": {"placeholder": "Search queries..."}},
                    {"id": "search_btn", "type": "button", "attributes": {"text": "Search", "class": "primary"}}
                ], 
                "current_page": "search",
                "form_data": {}
            }
        elif self.stage == "results":
            return {
                "dom_elements": [
                    {"id": "result_1", "type": "button", "attributes": {"text": "Result #1 (Correct)", "class": "secondary"}},
                    {"id": "result_2", "type": "button", "attributes": {"text": "Result #2 (Wrong)", "class": "secondary"}},
                    {"id": "result_3", "type": "button", "attributes": {"text": "Result #3 (Wrong)", "class": "secondary"}}
                ], 
                "current_page": "results",
                "form_data": {}
            }
        return {"dom_elements": [], "current_page": "error", "form_data": {}}

    def step(self, action: Dict[str, Any], state: Dict[str, Any]) -> Tuple[float, bool, str]:
        action_type = action.get("type", "")
        target = action.get("target", "")
        
        # State transitions
        if self.stage == "login" and action_type == "click_button" and target == "login_btn":
            self.stage = "search"
            state.update(self._get_state_for_stage())
            
        elif self.stage == "search" and action_type == "click_button" and target == "search_btn":
            self.stage = "results"
            state.update(self._get_state_for_stage())
            
        return Grader.evaluate_task3(action, self.stage, target)
