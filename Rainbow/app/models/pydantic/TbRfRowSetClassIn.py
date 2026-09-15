from app.models.TbRfRowSetClass import ReportType
from pydantic import BaseModel 
from datetime import time 

class TbRfRowSetClassIn(BaseModel):
    row_set_class_id: int
    row_set_class_name: str
    row_set_class_type: ReportType
    entity_id: int 
    sla_frequency: int
    sla_time: time 
    time_zone: int