from fastapi import APIRouter, HTTPException, status
from app.store import DB
from app.schemas.cron import CronExpression, CronCreate, CronResponse
from app.services.parser import parse_cron, get_next_runs
import uuid

router = APIRouter(prefix="/cron", tags=["cron"])

@router.get("", response_model=list[CronExpression])
def list_cron():
    return list(DB.values())

@router.post("", status_code=status.HTTP_201_CREATED, response_model=CronExpression)
def create_cron(item: CronCreate):
    cron_id = str(uuid.uuid4())
    new_item = CronExpression(id=cron_id, **item.dict(), description=parse_cron(item.expression))
    DB[cron_id] = new_item
    return new_item

@router.get("/{id}/preview", response_model=CronResponse)
def get_preview(id: str):
    if id not in DB: raise HTTPException(status_code=404)
    item = DB[id]
    return {**item.dict(), "next_runs": get_next_runs(item.expression)}

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cron(id: str):
    if id not in DB: raise HTTPException(status_code=404)
    del DB[id]