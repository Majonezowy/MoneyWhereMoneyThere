from fastapi.responses import JSONResponse
from fastapi import APIRouter

from pydantic import BaseModel, Field

class AddCategoryModel(BaseModel):
    title:          str = Field(min_length=1, max_length=30)
    description:    str = Field(min_length=1, max_length=200)

router = APIRouter()

@router.post("/v1/addCategory")
async def add_category( request: AddCategoryModel ):
    title = request.title.strip()
    description = request.description.strip()

    return JSONResponse({ "success": False })

