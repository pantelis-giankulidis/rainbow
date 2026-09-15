from app.services.DatasetService import get_dataset_service, DatasetService
from app.models.pydantic.Filter import Filter
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api") 

@router.post("/general")
def general_status(filter: Filter, datasetService: DatasetService = Depends(get_dataset_service)):
    datasets = datasetService.get_all_datasets()
    return JSONResponse(content={"general status": "UP", "result": datasets, "filter": filter.model_dump_json()}, status_code=200)