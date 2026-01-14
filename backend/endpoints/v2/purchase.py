from fastapi.responses import JSONResponse
from fastapi import APIRouter

from pydantic import BaseModel, Field, model_validator
from typing import Optional, NoReturn
from datetime import date

router = APIRouter(tags=["Purchase"])

def checkDate(year, month, day) -> Optional[NoReturn]:
    try:
        date(year, month, day)
    except ValueError:
        raise ValueError("Invalid date")

def atLeastOneValue( data: dict, exclude: list[str] ) -> Optional[NoReturn]:
    dcp = data.copy()

    for item in exclude:
        dcp.pop(item)

    if not any(dcp.values()):
        raise ValueError("At least one field must be provided")


class PatchPurchaseModel(BaseModel):
    year:           Optional[int] = Field(default=None, ge=1970)
    month:          Optional[int] = Field(default=None, ge=1, le=12)
    day:            Optional[int] = Field(default=None, ge=1, le=31)
    price:          Optional[int] = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_fields(self):
        atLeastOneValue(self.__dict__, [])
        
        if not all([ self.year, self.month, self.day ]):
            raise ValueError("year, month and day must be provided together")
    
        checkDate(self.year, self.month, self.day)

        return self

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
    

@router.get("/v2/purchases")
async def get_purchases( limit: int = 1 ):

    return JSONResponse({
        "success": True,
        "limit": limit
    })


@router.get("/v2/purchase/{id}")
async def get_purchase( id: int ):

    return JSONResponse({
        "success": True,
        "purchase_id": id
    })


@router.post("/v2/purchase")
async def add_purchase( request: AddPurchaseModel ):
    year, month, day, price, category_id = request.model_dump().values()

    return JSONResponse({ "year": year, "month": month, "day": day, "price": price, "category_id": category_id })


@router.patch("/v2/purchase/{id}")
async def update_purchase( request: PatchPurchaseModel, id: int ):
    purchase_id = id

    items = request.model_dump(exclude_unset=True).keys()

    for item in items:
        ...

    return JSONResponse({ "success": False, "items_changed": list(items) })


@router.delete("/v2/purchase/{id}")
async def remove_purchase( id: int ):

    return JSONResponse({ "purchase_id": id })