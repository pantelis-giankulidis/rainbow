from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter() 

@router.get("/historical_data")
def historical_data():
    return JSONResponse(content={"history": "EMPTY"}, status_code=200)