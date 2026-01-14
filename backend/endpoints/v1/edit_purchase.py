from fastapi.responses import JSONResponse
from fastapi import APIRouter

from pydantic import BaseModel, Field, model_validator
from typing import Optional, NoReturn
from datetime import date

def checkDate(year, month, day) -> Optional[NoReturn]:
    try:
        date(year, month, day)
    except ValueError:
        raise ValueError("Invalid date")


class PutPurchaseModel(BaseModel):
    purchase_id:    int = Field(ge=0)

    category_id:    Optional[int] = Field(default=None, ge=0)
    year:           Optional[int] = Field(default=None, ge=1970)
    month:          Optional[int] = Field(default=None, ge=1, le=12)
    day:            Optional[int] = Field(default=None, ge=1, le=31)
    price:          Optional[int] = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_fields(self):
        dcp = self.__dict__.copy()
        dcp.pop("category_id", None)

        if not any(dcp.values()):
            raise ValueError("At least one field must be provided")
        
        if not all([ self.year, self.month, self.day ]):
            raise ValueError("year, month and day must be provided together")
    
        checkDate(self.year, self.month, self.day)

        return self

router = APIRouter()

"""
POST    → add
GET     → list
PUT     → change
PATCH   → update
DELETE  → remove

POST   /v1/category       ✅
GET    /v1/categories     ✅
GET    /v1/category/{id   ✅
PATCH  /v1/category/{id}  ✅
DELETE /v1/category/{id}  ✅

POST   /v1/purchase         ✅
GET    /v1/purchases        ✅
GET    /v1/purchase/{id}    ✅
PATCH  /v1/purchase/{id}    ✅
DELETE /v1/purchase/{id}    ✅

PUT /v1/budget ✅
GET /v1/budget ✅

PUT /v1/category/{id}/budget
GET /v1/category/{id}/budget


"""


@router.put("/v1/updatePurchase")
async def update_purchase( request: PutPurchaseModel ):
    purchase_id = request.purchase_id

    items = request.model_dump(exclude_unset=True, exclude={"category_id"}).keys()

    for item in items:
        ...

    return JSONResponse({ "success": False, "items_changed": list(items) })

