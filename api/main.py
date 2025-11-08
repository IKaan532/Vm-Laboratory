from fastapi import FastAPI, Header, HTTPException
from datetime import datetime
from pymongo import MongoClient, ASCENDING
import settings

app = FastAPI(title="VM Observability API")
client = MongoClient(settings.MONGO_URI)
db = client[settings.MONGO_DB]

def _auth(token):
    if token != settings.AUTH_TOKEN:
        raise HTTPException(status_code=401, detail="unauthorized")

@app.on_event("startup")
def _init():
    db.machines.create_index("hostname", unique=True)
    db.machines.create_index("tags")
    db.machines.create_index([("lastSeen", ASCENDING)])
    try:
        db.create_collection("metrics", timeseries={
            "timeField": "ts", "metaField": "vmId", "granularity": "minutes"
        })
    except Exception:
        pass

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/inventory")
def upsert_inventory(payload: dict, x_api_token: str | None = Header(default=None)):
    _auth(x_api_token)
    doc = {
        "_id": payload["vmId"],
        "hostname": payload["hostname"],
        "provider": payload["provider"],
        "os": payload["os"],
        "cpu": {"cores": payload["cpu_cores"]},
        "memory": {"total_mb": payload["memory_mb"]},
        "disks": payload.get("disks", []),
        "ips": payload.get("ips", []),
        "tags": payload.get("tags", []),
        "lastSeen": datetime.utcnow()
    }
    db.machines.update_one({"_id": payload["vmId"]}, {"$set": doc}, upsert=True)
    return {"ok": True}

@app.post("/metrics")
def insert_metrics(payload: dict, x_api_token: str | None = Header(default=None)):
    _auth(x_api_token)
    doc = {
        "vmId": payload["vmId"],
        "ts": payload["ts"],
        "cpu": {"usage_pct": payload["cpu_usage_pct"]},
        "mem": {"used_pct": payload["mem_used_pct"]},
        "disk": {"root_used_pct": payload.get("root_used_pct")},
        "net": {"in_kbps": payload.get("net_in_kbps"), "out_kbps": payload.get("net_out_kbps")}
    }
    db.metrics.insert_one(doc)
    return {"ok": True}

