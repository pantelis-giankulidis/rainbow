from app.models.pydantic.FilterVariableType import FilterVariableType
from pydantic import BaseModel

class LeftOperand(BaseModel):
    filter_type: FilterVariableType 
    name: str