from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix = "/api2") 

@router.get("/branch/{branch_id}")
def branch_reporting(branch_id: int):
    return JSONResponse(content={"branch status": "UP"}, status_code=200)