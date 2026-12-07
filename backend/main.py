from fastapi import FastAPI

app=FastAPI(
  title="RootLens AI",
  description="Agentic AI-Powered root cause analysis system",
  version="1.0.0"
)

@app.get("/")
def home():
  return {
    "message":"RootLens AI agent is running"
  }

@app.get("/api/health")
def health_check():
  return {
    "status":"Healthy"
  }
