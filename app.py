from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from typing import Dict
import logging
import os

from env import BrowserEnvironment
from models import ResetRequest, StepRequest, StepResponse, StateResponse

# Configure basic logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title="OpenEnv Browser RL Environment")

# CORS Middleware for external frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# In-memory session store
envs: Dict[str, BrowserEnvironment] = {}

@app.get("/")
def read_root():
    if not os.path.exists("static/index.html"):
        return {"error": "UI is building... refresh in a few seconds."}
    return FileResponse("static/index.html")

@app.post("/reset", response_model=StepResponse)
def reset(req: ResetRequest):
    logger.info(f"Resetting environment session: {req.session_id} with difficulty: {req.difficulty}")
    envs[req.session_id] = BrowserEnvironment(difficulty=req.difficulty)
    obs = envs[req.session_id].reset()
    return StepResponse(
        observation=obs,
        reward=0.0,
        done=False,
        info={"msg": "Environment reset successful.", "difficulty": req.difficulty, "action_history_length": 0}
    )

@app.post("/step", response_model=StepResponse)
def step(req: StepRequest):
    if req.session_id not in envs:
        raise HTTPException(status_code=404, detail="Session not found. Call /reset first.")
    
    # Dump the pydantic action to a dict
    action_dict = req.action.model_dump()
    logger.info(f"Stepping environment session: {req.session_id} with action: {action_dict}")
    
    obs, reward, done, info = envs[req.session_id].step(action_dict)
    return StepResponse(
        observation=obs,
        reward=reward,
        done=done,
        info=info
    )

@app.get("/state", response_model=StateResponse)
def state(session_id: str = "default"):
    if session_id not in envs:
        raise HTTPException(status_code=404, detail="Session not found.")
    return envs[session_id].get_state()
