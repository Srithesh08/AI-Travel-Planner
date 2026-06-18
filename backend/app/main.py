from fastapi import FastAPI

app = FastAPI(
    title="AI Travel Planner",
    description="Backend APIs for AI Travel Planner",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "AI Travel Planner Backend Running"
    }