from typing import Dict, Any, Tuple

class Grader:
    """ Evaluates actions deterministicly returning float reward (0.0 to 1.0), done flag, and info """

    @staticmethod
    def evaluate_task1(action: Dict[str, Any], state_before: Dict[str, Any]) -> Tuple[float, bool, str]:
        action_type = action.get("type", "")
        target = action.get("target", "")
        
        if action_type == "click_button":
            if target == "submit_btn":
                return 1.0, True, "Success! Button clicked. Task complete."
            elif target == "cancel_btn":
                return 0.0, True, "Failed. Clicked wrong button. Task complete (failed)."
            else:
                return -0.1, False, "Button not found."
        
        return -0.1, False, "Invalid action or target."

    @staticmethod
    def evaluate_task2(action: Dict[str, Any], state_after: Dict[str, Any], expected_name: str, expected_email: str) -> Tuple[float, bool, str]:
        action_type = action.get("type", "")
        target = action.get("target", "")
        value = action.get("value", "")
        form_data = state_after.get("form_data", {})
        
        if action_type == "fill_form":
            if target == "name_input":
                if value == expected_name:
                    return 0.5, False, "Filled name correctly."
                return 0.0, False, "Filled name, but incorrect value."
            elif target == "email_input":
                if value == expected_email:
                    return 0.5, False, "Filled email correctly."
                return 0.0, False, "Filled email, but incorrect value."
            return -0.1, False, "Unknown form field."
                
        elif action_type == "click_button":
            if target == "submit_btn":
                if form_data.get("name") == expected_name and form_data.get("email") == expected_email:
                    return 1.0, True, "Success! Form submitted correctly."
                else:
                    return 0.0, True, f"Failed. Form submitted with incorrect data."
            return -0.1, False, "Button not found."
                
        return -0.1, False, "Invalid action."


    @staticmethod
    def evaluate_task3(action: Dict[str, Any], stage_after: str, target: str) -> Tuple[float, bool, str]:
        action_type = action.get("type", "")
        
        # We evaluate based on the NEW stage reached OR if they performed the final action
        if stage_after == "search" and action_type == "click_button" and target == "login_btn":
            return 0.33, False, "Login successful. Proceed to search."
            
        elif stage_after == "results" and action_type == "click_button" and target == "search_btn":
            return 0.33, False, "Search submitted. Proceed to click result."
            
        elif stage_after == "results":
            if action_type == "click_button" and target.startswith("result_"):
                if target == "result_1":
                    return 1.0, True, "Success! Clicked correct result."
                return 0.0, True, "Failed. Clicked wrong result."
            if action_type == "fill_form" and target == "search_box":
                return 0.1, False, "Search query modified."
            return -0.1, False, "Searching..."
            
        return -0.1, False, "Invalid action."
