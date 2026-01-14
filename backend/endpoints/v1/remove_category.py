from fastapi.responses import JSONResponse
from fastapi import APIRouter

from pydantic import BaseModel, Field

class RemoveCategoryModel(BaseModel):
    category_id:    int = Field(ge=0)


router = APIRouter()

@router.delete("/v1/removeCategory")
async def remove_category( request: RemoveCategoryModel ):
    category_id = request.category_id

    return JSONResponse({ "success": False })

