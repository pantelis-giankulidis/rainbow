import enum
from app.models.pydantic.Operator import Operator

class StringOperator(enum.Enum):
    EQUAL = Operator.EQUAL 
    NOT_EQUAL = Operator.NOT_EQUAL
    CONTAINS = "CONTAINS"
    STARTS_WITH = "STARTS_WITH"
    ENDS_WITH = "ENDS_WITH"