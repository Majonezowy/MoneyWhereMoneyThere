from fastapi.responses import JSONResponse
from fastapi import APIRouter

from pydantic import BaseModel, Field, model_validator
from typing import Optional, NoReturn

def atLeastOneValue( data: dict, exclude: list[str] ) -> Optional[NoReturn]:
    dcp = data.copy()

    for item in exclude:
        dcp.pop(item)

    if not any(dcp.values()):
        raise ValueError("At least one field must be provided")
    

class AddCategoryModel(BaseModel):
    title:          str = Field(min_length=1, max_length=30)
    description:    str = Field(min_length=1, max_length=200)

class PutCategoryModel(BaseModel):
    title:          Optional[str] = Field(default=None, min_length=1, max_length=30)
    description:    Optional[str] = Field(default=None, min_length=1, max_length=200)

    @model_validator(mode="after")
    def validate_fields(self):
        atLeastOneValue(self.__dict__, [])
        
        return self

router = APIRouter(tags=["Categories"])


@router.post("/v2/category")
async def add_category( request: AddCategoryModel ):
    title = request.title.strip()
    description = request.description.strip()

    return JSONResponse({  })


@router.get("/v2/categories")
async def get_categories( limit: int = 1 ):

    return JSONResponse({  })


@router.get("/v2/category/{id}")
async def get_category( id: int ):

    return JSONResponse({  })


@router.patch("/v2/category/{id}")
async def update_category( request: PutCategoryModel, id: int ):
    items = request.model_dump(exclude_unset=True).keys()

    for item in items:
        ...

    return JSONResponse({  })


@router.delete("/v2/category/{id}")
async def remove_category( id: int ):

    return JSONResponse({  })



@router.put("/v2/category/{id}/budget")
async def change_category_budget( id: int ):

    return JSONResponse({  })


@router.get("/v2/category/{id}/budget")
async def get_category_budget( id: int ):

    return JSONResponse({  })