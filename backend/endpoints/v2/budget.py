from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

class SetBudgetModel(BaseModel):
    year:   int = Field(ge=1970, multiple_of=1)
    month:  int = Field(ge=1, le=12, multiple_of=1)
    amount: int = Field(ge=0, multiple_of=1)

router = APIRouter(tags=["Budget"])

@router.put("/v2/budget")
async def set_budget( request: SetBudgetModel ):
    year, month, amount = request.model_dump().values()

    return JSONResponse({ "year": year, "month": month, "amount": amount })

@router.get("/v2/budget")
async def get_budget():
    return JSONResponse({ "success": True })