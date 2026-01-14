from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

class SetCategoryBudgetModel(BaseModel):
    year:           int = Field(ge=1970, multiple_of=1)
    month:          int = Field(ge=1, le=12, multiple_of=1)
    amount:         int = Field(ge=0, multiple_of=1)
    category_id:    int = Field(ge=0)

router = APIRouter()

@router.post("/v1/setCategoryBudget")
async def set_budget( request: SetCategoryBudgetModel ):
    year, month, amount, category_id = request.model_dump().values()

    return JSONResponse({ "year": year, "month": month, "amount": amount, "category_id": category_id })

