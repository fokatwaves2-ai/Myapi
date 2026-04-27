from fastapi import FastAPI

app = FastAPI()

API_KEY = "ITACHI"

@app.get("/api")
def get_data(key: str):
    if key != API_KEY:
        return {"status": "error", "message": "Invalid API key"}
    
    return {
        "status": "success",
        "data": "Hello from your API 🚀"
    }
