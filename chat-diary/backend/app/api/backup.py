from fastapi import APIRouter

from app.services.backup import dump, restore

router = APIRouter(prefix="/backups", tags=["backups"])


@router.post("/run")
def run() -> dict[str, str]:
    return {"path": dump()}


@router.post("/restore")
def run_restore() -> dict[str, str]:
    return {"path": restore()}
