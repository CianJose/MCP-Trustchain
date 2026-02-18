from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import json

from analyzer import analyze_config
from risk import calculate_risk
from integrity import generate_hash
from database import init_db, get_hash, store_hash

app = FastAPI()
init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    try:
        content = await file.read()
        config = json.loads(content.decode())

        tool_id = config.get("tool", {}).get("id", "unknown_tool")

        findings = analyze_config(config)
        score, severity = calculate_risk(findings)

        new_hash = generate_hash(config)
        old_hash = get_hash(tool_id)

        if old_hash is None:
            status = "NEW FILE"
            store_hash(tool_id, new_hash)
        elif old_hash == new_hash:
            status = "UNCHANGED"
        else:
            status = "TAMPERED"
            store_hash(tool_id, new_hash)

        return {
            "tool_id": tool_id,
            "risk_score": score,
            "severity": severity,
            "hash_status": status,
            "hash": new_hash,
            "issues": findings
        }

    except Exception as e:
        return {"error": str(e)}
