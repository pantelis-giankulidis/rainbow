from app.models.pydantic.TbRfTimeZoneIn import TbRfTimeZoneIn
from app.models.pydantic.TbRfRowSetClassIn import TbRfRowSetClassIn
from app.models.pydantic.TbRfFrequencyIn import TbRfFrequencyIn
from app.models.pydantic.TbRfContactInfoIn import TbRfContactInfoIn
from app.models.pydantic.TbRfDepartmentIn import TbRfDepartmentIn
from app.models.pydantic.TbRfEntityIn import TbRfEntityIn
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.auth import PermissionChecker
from app.services.DesignTimeDataService import get_design_time_data_service, DesignTimeDataService

import json 
router = APIRouter(prefix="/metadata") 

@router.post("/setRowSetClass")
async def set_row_set_class(row_set_class: TbRfRowSetClassIn, design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service), current_user = Depends(PermissionChecker(["users.write"]))):
    design_time_data_service.insert_row_set_class(row_set_class, current_user.username)
    return JSONResponse(content={"status": "OK"}, status_code=200)

@router.get("/getRowSetClasses")
async def get_row_set_classes(design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service)):
    row_set_classes = design_time_data_service.get_row_set_classes()
    return JSONResponse(content={"result": [rsc.to_dict() for rsc in row_set_classes]}, status_code=200)


@router.post("/setTimezone")
async def set_time_zone(timezone: TbRfTimeZoneIn, design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service), dependencies=[Depends(PermissionChecker(["users.write"]))]):
    design_time_data_service.insert_timezone(timezone)
    return JSONResponse(content={"process": "EMPTY"}, status_code=200)


@router.get("/getTimezones")
async def get_timezones(design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service)):
    timezones = design_time_data_service.get_time_zones()
    return JSONResponse(content={"result": [tz.to_dict() for tz in timezones]}, status_code=200)
    
@router.post("/setFrequency")
async def set_frequency(frequency: TbRfFrequencyIn, design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service), dependencies=[Depends(PermissionChecker(["users:write"]))]):
    design_time_data_service.insert_frequency(frequency)
    return JSONResponse(content={"process": "EMPTY"}, status_code=200)
    
@router.get("/getFrequencies")
async def get_frequencies(design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service)):
    frequencies = design_time_data_service.get_frequencies()
    return JSONResponse(content={"result": [freq.to_dict() for freq in frequencies]}, status_code=200)

@router.post("/setContactInfo")
async def set_contact_info(contact_info: TbRfContactInfoIn, design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service), dependencies=[Depends(PermissionChecker(["users:write"]))]):
    design_time_data_service.insert_contact_info(contact_info)
    return JSONResponse(content={"process": "EMPTY"}, status_code=200)

@router.get("/getContactInfos")
async def get_contact_infos(design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service)):
    contact_infos = design_time_data_service.get_contact_infos()
    return JSONResponse(content={"result": [contact_info.to_dict() for contact_info in contact_infos]}, status_code=200)

@router.post("/setDepartment")
async def set_department(department: TbRfDepartmentIn, design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service), dependencies=[Depends(PermissionChecker(["users:write"]))]):
    design_time_data_service.insert_department(department)
    return JSONResponse(content={"process": "EMPTY"}, status_code=200)

@router.get("/getDepartments")
async def get_departments(design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service)):
    departments = design_time_data_service.get_departments()
    return JSONResponse(content={"result": [dept.to_dict() for dept in departments]}, status_code=200)

@router.post("/setEntity")
async def set_entity(entity: TbRfEntityIn, design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service), dependencies=[Depends(PermissionChecker(["users:write"]))]):
    design_time_data_service.insert_entity(entity)
    return JSONResponse(content={"process": "EMPTY"}, status_code=200)

@router.get("/getEntities")
async def get_entities(design_time_data_service: DesignTimeDataService = Depends(get_design_time_data_service)):
    entities = design_time_data_service.get_entities()
    return JSONResponse(content={"result": [entity.to_dict() for entity in entities]}, status_code=200)