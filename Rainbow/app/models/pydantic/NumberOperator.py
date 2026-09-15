import enum
from app.models.pydantic.Operator import Operator

class NumberOperator(enum.Enum):
    EQUAL = Operator.EQUAL
    NOT_EQUAL = Operator.NOT_EQUAL 
    LESS_THAN = "<"
    LESS_THAN_OR_EQUAL = "<="
    GREATER_THAN = ">"
    GREATER_THAN_OR_EQUAL = ">="
    