from fastapi.responses import JSONResponse
from fastapi import APIRouter

from pydantic import BaseModel, Field, model_validator
from typing import Optional

class PutCategoryModel(BaseModel):
    title:          Optional[str] = Field(default=None, min_length=1, max_length=30)
    description:    Optional[str] = Field(default=None, min_length=1, max_length=200)
    category_id:    int = Field(ge=0)

    @model_validator(mode="after")
    def at_least_one_field(self):
        if self.title is None and self.description is None:
            raise ValueError("At least one field must be provided")
        return self

router = APIRouter()

@router.put("/v1/updateCategory")
async def update_category( request: PutCategoryModel ):
    category_id = request.category_id

    items = request.model_dump(exclude_unset=True, exclude={"category_id"}).keys()

    for item in items:
        ...

    return JSONResponse({ "success": False, "items_changed": list(items) })

