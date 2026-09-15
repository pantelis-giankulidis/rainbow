from app.models.pydantic.FilterValueType import FilterValueType
from pydantic import BaseModel 

class RightOperand(BaseModel):
    filter_type: FilterValueType 
    value: str | int | float | bool 