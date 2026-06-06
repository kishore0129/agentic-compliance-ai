from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Agentic Compliance AI Running"}