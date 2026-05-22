import asyncio
import json
import os
from datetime import datetime, timedelta
from typing import Optional

from fastapi import BackgroundTasks, Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sqlalchemy.orm import Session

from agents import MonitorAgent, ParserAgent, RouterAgent, ValidatorAgent
from database import AuditLog, MAP, Regulation, SessionLocal, get_db, init_db
from mock_data import SAMPLE_REGULATIONS

app = FastAPI(title="RegWise – Agentic Regulatory Compliance Platform", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Startup ──────────────────────────────────────────────────────────────────

@app.on_event("startup")
def startup():
    init_db()
    db = SessionLocal()
    try:
        if db.query(Regulation).count() == 0:
            for data in SAMPLE_REGULATIONS:
                db.add(Regulation(**data))
            db.commit()
    finally:
        db.close()


# ── Utilities ─────────────────────────────────────────────────────────────────

def add_log(db: Session, agent: str, action: str, entity_type: str, entity_id: int, details: str):
    db.add(AuditLog(agent=agent, action=action, entity_type=entity_type,
                    entity_id=entity_id, details=details))
    db.commit()


def mark_overdue(db: Session):
    now = datetime.now()
    db.query(MAP).filter(MAP.status == "pending", MAP.deadline < now).update(
        {"status": "overdue"}, synchronize_session=False
    )
    db.commit()


# ── Health ────────────────────────────────────────────────────────────────────

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "RegWise"}


# ── Regulations ───────────────────────────────────────────────────────────────

@app.get("/api/regulations")
def list_regulations(db: Session = Depends(get_db)):
    regs = db.query(Regulation).order_by(Regulation.date_issued.desc()).all()
    return [
        {
            "id": r.id,
            "title": r.title,
            "source": r.source,
            "circular_number": r.circular_number,
            "date_issued": r.date_issued.isoformat(),
            "status": r.status,
            "priority": r.priority,
            "summary": r.summary,
            "map_count": len(r.maps),
        }
        for r in regs
    ]


@app.post("/api/regulations/{regulation_id}/process")
async def process_regulation(
    regulation_id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    reg = db.query(Regulation).filter(Regulation.id == regulation_id).first()
    if not reg:
        raise HTTPException(status_code=404, detail="Regulation not found")
    if reg.status in ("processing", "processed"):
        raise HTTPException(status_code=400, detail=f"Regulation is already {reg.status}")

    reg.status = "processing"
    db.commit()
    background_tasks.add_task(_run_pipeline, regulation_id)
    return {"message": "Agent pipeline started", "regulation_id": regulation_id}


def _run_pipeline(regulation_id: int):
    """Full 4-agent pipeline: Monitor → Parse → Route → (Validate on demand)"""
    db = SessionLocal()
    try:
        reg = db.query(Regulation).filter(Regulation.id == regulation_id).first()
        if not reg:
            return

        # Agent 1 — Monitor confirms detection
        add_log(db, "MonitorAgent", "Regulation detected and queued",
                "regulation", regulation_id, f"Source: {reg.source} | {reg.title}")

        # Agent 2 — Parser generates MAPs via Claude
        add_log(db, "ParserAgent", "Parsing regulation with Claude AI",
                "regulation", regulation_id, "Sending to LLM for MAP extraction...")
        parser = ParserAgent()
        result = parser.parse_regulation(reg.title, reg.content)

        reg.summary = result.get("summary", "")
        reg.priority = result.get("priority", "medium")
        db.commit()

        maps_data = result.get("maps", [])
        add_log(db, "ParserAgent", f"Extracted {len(maps_data)} MAPs",
                "regulation", regulation_id,
                f"Priority: {reg.priority} | Deadline: {result.get('compliance_deadline_days', 90)} days")

        # Agent 3 — Router assigns departments
        router = RouterAgent()
        deadline_days = int(result.get("compliance_deadline_days", 90))

        for m in maps_data:
            dept = router.route(m["title"], m["description"], m.get("department_hint", ""))
            add_log(db, "RouterAgent", f"MAP routed to {dept}",
                    "regulation", regulation_id, f"MAP: {m['title']}")

            db.add(MAP(
                regulation_id=regulation_id,
                title=m["title"],
                description=m["description"],
                department=dept,
                deadline=datetime.now() + timedelta(days=deadline_days),
                priority=reg.priority,
                measurable_outcome=m.get("measurable_outcome", ""),
                estimated_effort_days=m.get("estimated_effort_days", 30),
                status="pending",
            ))

        reg.status = "processed"
        db.commit()
        add_log(db, "MonitorAgent", "Pipeline complete — MAPs assigned to departments",
                "regulation", regulation_id,
                f"Total MAPs created: {len(maps_data)}")

    except Exception as exc:
        reg = db.query(Regulation).filter(Regulation.id == regulation_id).first()
        if reg:
            reg.status = "error"
            db.commit()
        add_log(db, "System", f"Pipeline error: {exc}", "regulation", regulation_id, str(exc))
    finally:
        db.close()


# ── MAPs ──────────────────────────────────────────────────────────────────────

@app.get("/api/maps")
def list_maps(
    department: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
):
    mark_overdue(db)
    query = db.query(MAP)
    if department:
        query = query.filter(MAP.department == department)
    if status:
        query = query.filter(MAP.status == status)

    maps = query.order_by(MAP.deadline.asc()).all()
    return [_map_to_dict(m) for m in maps]


class StatusUpdate(BaseModel):
    status: str


@app.patch("/api/maps/{map_id}/status")
def update_map_status(map_id: int, body: StatusUpdate, db: Session = Depends(get_db)):
    m = db.query(MAP).filter(MAP.id == map_id).first()
    if not m:
        raise HTTPException(status_code=404, detail="MAP not found")
    m.status = body.status
    if body.status == "completed":
        m.completed_at = datetime.now()
    db.commit()
    add_log(db, "System", f"MAP status updated to {body.status}", "map", map_id, m.title)
    return {"success": True}


class ValidationRequest(BaseModel):
    evidence: str


@app.post("/api/maps/{map_id}/validate")
def validate_map(map_id: int, body: ValidationRequest, db: Session = Depends(get_db)):
    m = db.query(MAP).filter(MAP.id == map_id).first()
    if not m:
        raise HTTPException(status_code=404, detail="MAP not found")

    validator = ValidatorAgent()
    result = validator.validate(m.title, m.measurable_outcome or "", body.evidence)

    m.completion_evidence = body.evidence
    m.validated = result.get("is_valid", False)
    m.validation_confidence = result.get("confidence", 0.0)
    if result.get("is_valid"):
        m.status = "completed"
        m.completed_at = datetime.now()
    db.commit()

    add_log(db, "ValidatorAgent",
            "completed" if result.get("is_valid") else "rejected",
            "map", map_id,
            f"Confidence: {result.get('confidence', 0):.0%} | {result.get('reason', '')}")
    return result


# ── Dashboard ─────────────────────────────────────────────────────────────────

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    mark_overdue(db)

    all_maps = db.query(MAP).all()
    all_regs = db.query(Regulation).all()

    total = len(all_maps)
    completed = sum(1 for m in all_maps if m.status == "completed")
    overdue = sum(1 for m in all_maps if m.status == "overdue")
    in_progress = sum(1 for m in all_maps if m.status == "in_progress")
    pending = sum(1 for m in all_maps if m.status == "pending")

    compliance_score = round(completed / total * 100, 1) if total > 0 else 0.0

    dept_stats: dict[str, dict] = {}
    for m in all_maps:
        d = dept_stats.setdefault(m.department, {"total": 0, "completed": 0, "overdue": 0})
        d["total"] += 1
        if m.status == "completed":
            d["completed"] += 1
        if m.status == "overdue":
            d["overdue"] += 1

    dept_scores = []
    for dept, stats in dept_stats.items():
        raw = (stats["completed"] / stats["total"] * 100) if stats["total"] > 0 else 100.0
        penalty = (stats["overdue"] / stats["total"] * 20) if stats["total"] > 0 else 0
        dept_scores.append({
            "department": dept,
            "score": round(max(0.0, min(100.0, raw - penalty)), 1),
            **stats,
        })
    dept_scores.sort(key=lambda x: x["score"])

    logs = db.query(AuditLog).order_by(AuditLog.timestamp.desc()).limit(30).all()

    return {
        "compliance_score": compliance_score,
        "total_regulations": len(all_regs),
        "processed_regulations": sum(1 for r in all_regs if r.status == "processed"),
        "total_maps": total,
        "completed_maps": completed,
        "overdue_maps": overdue,
        "in_progress_maps": in_progress,
        "pending_maps": pending,
        "department_scores": dept_scores,
        "recent_logs": [
            {
                "id": l.id,
                "agent": l.agent,
                "action": l.action,
                "timestamp": l.timestamp.isoformat(),
                "details": l.details,
            }
            for l in logs
        ],
    }


# ── Helpers ───────────────────────────────────────────────────────────────────

def _map_to_dict(m: MAP) -> dict:
    return {
        "id": m.id,
        "regulation_id": m.regulation_id,
        "title": m.title,
        "description": m.description,
        "department": m.department,
        "deadline": m.deadline.isoformat() if m.deadline else None,
        "status": m.status,
        "priority": m.priority,
        "measurable_outcome": m.measurable_outcome,
        "estimated_effort_days": m.estimated_effort_days,
        "completion_evidence": m.completion_evidence,
        "validated": m.validated,
        "validation_confidence": m.validation_confidence,
        "created_at": m.created_at.isoformat() if m.created_at else None,
        "completed_at": m.completed_at.isoformat() if m.completed_at else None,
    }


STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
def index():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
