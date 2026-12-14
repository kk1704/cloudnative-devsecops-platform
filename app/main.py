import os

from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel

app = FastAPI(title="OpsPilot API")
incidents: list[dict] = []


class Incident(BaseModel):
    title: str
    severity: str = "low"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    if os.getenv("FAIL_READY") == "true":
        raise HTTPException(503, "not ready")
    return {"status": "ready"}


@app.get("/incidents")
def list_incidents():
    return incidents


@app.post("/incidents", status_code=201)
def create_incident(incident: Incident):
    if incident.severity not in {"low", "medium", "high"}:
        raise HTTPException(422, "severity must be low, medium or high")
    item = {"id": len(incidents) + 1, **incident.model_dump()}
    incidents.append(item)
    return item


Instrumentator().instrument(app).expose(app)