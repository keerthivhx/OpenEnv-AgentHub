# OpenEnv Browser Environment 🌐🤖

A complete, production-ready simulated web browser environment built with FastAPI. It follows OpenEnv standards, providing a visual playground and robust API for reinforcement learning agents.

## 🌟 Features
- **Strict OpenEnv Schema Compliance**: Implementations for `/reset`, `/step`, `/state`. 
- **Deterministic Grader Engine**: Clear multi-step reward calculations (0.0 to 1.0 logic).
- **Hugging Face Spaces Ready**: Containerized with Docker to run out of the box on port `7860`.
- **Aesthetic Premium UI**: Modern glassmorphic browser dashboard for manual actions and debugging state flows.

## 🚀 Quickstart

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Environment
```bash
uvicorn app:app --port 7860 --reload
```
Open `http://localhost:7860` in your browser to view the beautiful dashboard interface.

### 3. Test Agent Interaction
We include a mock interaction loop representing an agent successfully completing the hardest task:
```bash
python inference.py
```

## 🐳 Deployment to Hugging Face Spaces
This project is fully Dockerized and structured specifically for Hugging Face Spaces:
1. Create a new Space on HF.
2. Select **Docker** as the Space SDK.
3. Upload all files.
4. The space will automatically build via our Dockerfile and serve the API + Dashboard on `7860`.

## 📡 API Usage Example

**Resetting an Environment Session:**
```bash
curl -X POST "http://localhost:7860/reset" \
     -H "Content-Type: application/json" \
     -d '{"session_id": "test_1", "difficulty": "hard"}'
```

**Executing an Agent Step (Clicking Login):**
```bash
curl -X POST "http://localhost:7860/step" \
     -H "Content-Type: application/json" \
     -d '{"session_id": "test_1", "action": {"type": "click_button", "target": "login_btn"}}'
```
