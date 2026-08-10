from fastapi import FastAPI

app = FastAPI(title="AI Adaptive Mock Interviewer")


@app.get("/")
def root():
    return {"message": "AI Adaptive Mock Interviewer API is running!"}