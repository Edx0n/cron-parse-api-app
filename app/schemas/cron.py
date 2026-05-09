from pydantic import BaseModel, Field
from typing import List, Optional

class CronExpression(BaseModel):
    id: str
    name: str
    expression: str = Field(..., description="Cron expression, e.g. * * * * *")
    description: str

class CronCreate(BaseModel):
    name: str
    expression: str

class CronResponse(CronExpression):
    next_runs: List[str]