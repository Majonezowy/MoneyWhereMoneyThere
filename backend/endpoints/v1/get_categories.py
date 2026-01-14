from fastapi.responses import JSONResponse
from fastapi import APIRouter

router = APIRouter()

@router.get("/v1/getCategories")
async def get_categories( limit: int = 1 ):

    return JSONResponse({ "success": False })

