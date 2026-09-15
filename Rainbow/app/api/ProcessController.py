from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/aws") 

@router.get("/process/{process_id}")
def process_status(process_id: int):
    return JSONResponse(content={"process": "EMPTY"}, status_code=200)