from pydantic import BaseModel, Field
from typing import Dict, Any, Optional, List

class AgentAction(BaseModel):
    type: str = Field(..., description="Action type: click_button, fill_form, navigate_page, search")
    target: str = Field(..., description="Target element ID or field")
    value: Optional[str] = Field(default=None, description="Value for typing actions")

class ResetRequest(BaseModel):
    session_id: str = "default"
    difficulty: str = "easy"

class StepRequest(BaseModel):
    session_id: str = "default"
    action: AgentAction

class DomElement(BaseModel):
    id: str
    type: str
    attributes: Dict[str, str] = {}

class UIState(BaseModel):
    dom_elements: List[DomElement]
    current_page: str
    form_data: Dict[str, str] = {}

class Observation(BaseModel):
    ui_state: UIState
    task_description: str

class StepResponse(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: Dict[str, Any]

class StateResponse(BaseModel):
    observation: Observation
    reward: float
    done: bool
    action_history: List[Dict[str, Any]]
    difficulty: str
