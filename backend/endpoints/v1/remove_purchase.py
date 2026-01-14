from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, model_validator
from datetime import date

class RemovePurchaseModel(BaseModel):
    purchase_id: int = Field(ge=0)

router = APIRouter()

@router.delete("/v1/removePurchase")
async def remove_purchase( request: RemovePurchaseModel ):
    purchase_id = request.model_dump().values()

    return JSONResponse({ "purchase_id": purchase_id })

