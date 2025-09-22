from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(title="Spikra Lead AI Prototype")

# Enable CORS for API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dummy leads data
leads = [
    {"name": "Alice", "company": "TechCorp", "email": "alice@techcorp.com"},
    {"name": "Bob", "company": "InnovateX", "email": "bob@innovatex.com"},
    {"name": "Charlie", "company": "SoftSolutions", "email": "charlie@softsolutions.com"},
]

@app.get("/leads")
def get_leads():
    return leads

# Serve React static files
app.mount("/", StaticFiles(directory="frontend_build", html=True), name="react")

# Optional: fallback route (redirects all unknown paths to index.html)
@app.get("/{full_path:path}")
def fallback(full_path: str):
    return FileResponse(os.path.join("frontend_build", "index.html"))
