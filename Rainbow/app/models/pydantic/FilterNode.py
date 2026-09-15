from app.models.pydantic.NumberOperator import NumberOperator
from app.models.pydantic.StringOperator import StringOperator
from app.models.pydantic.FilterCompareType import FilterCompareType
from app.models.pydantic.LeftOperand import LeftOperand
from app.models.pydantic.Operator import Operator
from app.models.pydantic.RightOperand import RightOperand
from pydantic import BaseModel
from typing import Literal, Union

class FilterNode(BaseModel):
    node_type: Literal["leaf"]
    filter_type: FilterCompareType
    left: LeftOperand
    operator: Union[Operator, StringOperator, NumberOperator] 
    right: RightOperand