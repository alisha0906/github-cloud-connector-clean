import uvicorn
from fastapi import FastAPI
from routes import github

app = FastAPI(
    title="GitHub Cloud Connector",
    description="A FastAPI backend service to interact with the GitHub API.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "GitHub Cloud Connector is running. Use /repos to interact with repositories."}

app.include_router(github.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
