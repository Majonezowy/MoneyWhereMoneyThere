from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, model_validator
from datetime import date

class AddPurchaseModel(BaseModel):
    year:           int = Field(ge=1970, multiple_of=1)
    month:          int = Field(ge=1, le=12, multiple_of=1)
    day:            int = Field(ge=1, le=31)
    price:          int = Field(ge=0, multiple_of=1)
    category_id:    int = Field(ge=0)

    @model_validator(mode="after")
    def check_date(self):
        try:
            date(self.year, self.month, self.day)
        except ValueError:
            raise ValueError("Invalid date")
        return self

router = APIRouter()

@router.post("/v1/addPurchase")
async def add_purchase( request: AddPurchaseModel ):
    year, month, day, price, category_id = request.model_dump().values()

    return JSONResponse({ "year": year, "month": month, "day": day, "price": price, "category_id": category_id })

