from app.services.DatasetService import get_dataset_service
from app.models.pydantic.Filter import Filter
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from app.services.DatasetService import DatasetService

router = APIRouter(prefix = "/api") 

@router.post("/datasets")
async def dataset_reporting(filter: Filter, datasetService:  DatasetService = Depends(get_dataset_service)):
    result = await datasetService.get_dataset_by_filter(filter)
    return JSONResponse(content={"status": "UP", "filter": filter.model_dump_json(), "result": result}, status_code=200)

@router.post("/feeds")
async def feeds_reporting(filter: Filter):
    return JSONResponse(content={"status": "UP"}, status_code=200)
