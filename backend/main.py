from fastapi import FastAPI

app = FastAPI(
    title="Twiggy Genie API",
    description="AI-powered food ordering system using MCP",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "Twiggy Genie",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "backend"
    }

@app.get("/api/v1")
def api_info():
    return {
        "message": "Twiggy Genie Commerce API",
        "version": "1.0.0"
    }
