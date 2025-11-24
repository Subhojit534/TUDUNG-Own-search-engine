import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

from search import perform_search
from autocomplete import get_suggestions
from trending import update_trending, get_trending

app = FastAPI()

# Serve frontend static files (CSS, JS, images)
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def serve_frontend():
    return FileResponse(os.path.abspath("frontend/index.html"))

@app.get("/search")
def search(q: str):
    update_trending(q)
    return perform_search(q)

@app.get("/suggest")
def suggest(q: str):
    return get_suggestions(q)

@app.get("/trending")
def trending():
    return get_trending()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)

