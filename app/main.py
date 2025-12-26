from fastapi import FastAPI
from app.api import router
from app.scheduler import start_scheduler

app = FastAPI(title="Domain Warmup Service")

app.include_router(router)

@app.on_event("startup")
def startup_event():
    start_scheduler()

@app.get("/")
def health():
    return {"status": "Domain Warmup Service Running"}
