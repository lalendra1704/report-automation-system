
from typing import Literal

from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy import update

from research_and_analyst.api.dependencies import (
    Database,
    CurrentUser
)
from research_and_analyst.api.models.request_models import (
    ResearchRequest,
    ApprovalRequest
)
from research_and_analyst.database.models import (
    ResearchRun,
    ResearchJob
)
from research_and_analyst.api.rate_limiter import limiter
from research_and_analyst.api.services.research_service import (
    get_research_state
)
from research_and_analyst.reporting.exporters import export_report
from research_and_analyst.guardrails.input_guard import validate_input

from research_and_analyst.logger.logging_config import get_logger

logger = get_logger(__name__)


router = APIRouter(prefix="/api/v1")


# Ownership validation
def get_owned_run(run_id, db, current_user):

    run = db.get(ResearchRun, run_id)

    if not run or run.user_id != current_user.id:
        raise HTTPException(404, "Research not found")

    return run


# 1. Research Status API
@router.get("/research/{run_id}")
@limiter.limit("60/minute")
def research_status(
    run_id: str,
    request: Request,
    db: Database,
    current_user: CurrentUser
):

    run = get_owned_run(run_id, db, current_user)

    state = get_research_state(run_id)

    return {
        "run_id": run.id,
        "topic": run.topic,
        "status": run.status,
        "analysts": state.get("analysts", []),
        "quality_score": state.get("quality_score", 0)
    }


# 2. Analyst Approval API
@router.post("/research/{run_id}/approve", status_code=202)
@limiter.limit("10/minute")
def approve_research(
    run_id: str,
    body: ApprovalRequest,
    request: Request,
    db: Database,
    current_user: CurrentUser
):

    run = get_owned_run(run_id, db, current_user)

    # Prevent duplicate approval requests
    changed = db.execute(
        update(ResearchRun)
        .where(
            ResearchRun.id == run_id,
            ResearchRun.status == "awaiting_approval",
            ResearchRun.user_id == current_user.id
        )
        .values(status="pending")
    )

    if changed.rowcount != 1:
        db.rollback()
        raise HTTPException(409, "Research not awaiting approval")

    job = ResearchJob(
        run_id=run_id,
        action="resume",
        approved=body.approved,
        status="pending"
    )

    db.add(job)
    db.commit()
    logger.info(f"Research approval recorded: {run_id}")
    

    request.app.state.worker.dispatch()

    return {
        "run_id": run_id,
        "status": "pending",
        "approved": body.approved
    }


# 3. Report Retrieval API
@router.get("/research/{run_id}/report")
@limiter.limit("10/minute")
def get_report(
    run_id: str,
    request: Request,
    db: Database,
    current_user: CurrentUser
):

    run = get_owned_run(run_id, db, current_user)

    if run.status != "completed":
        raise HTTPException(409, "Report not ready")

    state = get_research_state(run_id)

    return {
        "run_id": run_id,
        "report": state.get("final_report", ""),
        "quality_score": state.get("quality_score", 0),
        "quality_passed": state.get("quality_passed", False)
    }


# 4. Start Research API
@router.post("/research", status_code=202)
@limiter.limit("3/minute")
def start_research(
    body: ResearchRequest,
    db: Database,
    request: Request,
    current_user: CurrentUser
):

    # Input Guardrails
    if not validate_input(body.topic):
        raise HTTPException(
            status_code=400,
            detail="Research topic failed safety validation"
        )

    if body.instructions.strip():
        if not validate_input(body.instructions):
            raise HTTPException(
                status_code=400,
                detail="Instructions failed safety validation"
            )

    # Create Research Run
    run = ResearchRun(
        topic=body.topic,
        mode=body.mode,
        instructions=body.instructions,
        status="pending",
        user_id=current_user.id
    )

    db.add(run)
    db.flush()

    # Create first Job
    job = ResearchJob(
        run_id=run.id,
        action="start",
        status="pending"
    )

    db.add(job)
    db.commit()
    logger.info(f"Research created: {run.id}")

    # Wake background worker
    request.app.state.worker.dispatch()

    return {
        "run_id": run.id,
        "job_id": job.id,
        "status": run.status
    }


# 5. Report Download API
@router.get("/research/{run_id}/download")
@limiter.limit("10/minute")
def download_report(
    run_id: str,
    request: Request,
    db: Database,
    current_user: CurrentUser,
    format: Literal["md", "pdf", "docx"] = "pdf"
):

    run = get_owned_run(run_id, db, current_user)

    if run.status != "completed":
        raise HTTPException(409, "Report not ready")

    state = get_research_state(run_id)

    report = state.get("final_report", "")

    if not report.strip():
        raise HTTPException(404, "Report not found")

    path = export_report(report, run.id, format)

    media_types = {
        "md": "text/markdown",
        "pdf": "application/pdf",
        "docx": (
            "application/vnd.openxmlformats-"
            "officedocument.wordprocessingml.document"
        )
    }

    return FileResponse(
        path=str(path),
        filename=path.name,
        media_type=media_types[format]
    )
