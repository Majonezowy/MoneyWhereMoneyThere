from fastapi.responses import JSONResponse
from fastapi import APIRouter

router = APIRouter()

@router.get("/v1/getPurchases")
async def get_purchases( limit: int = 1 ):

    return JSONResponse({ "success": False })

