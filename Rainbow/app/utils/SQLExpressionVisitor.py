from app.models.pydantic.Filter import Filter
from app.models.pydantic.FilterCompareType import FilterCompareType

def visit(filter: Filter) -> str:
    queryBuilder = ""
    if filter.node_type == "node":
        queryBuilder += "("
        queryBuilder += visit(filter.left)
        queryBuilder += " " + filter.filter_type.value + " "
        queryBuilder += visit(filter.right)
        queryBuilder += ")"
    elif filter.node_type == "leaf":
        match filter.filter_type:
            case FilterCompareType.COMPARE_STRING_LIKE:
                queryBuilder += filter.left.name + " " + filter.operator.value + " " + filter.right.value + " "
            case FilterCompareType.COMPARE_LOCAL_DATE:
                queryBuilder += filter.left.name + " " + filter.operator.value + " " + filter.right.value + " "
            case FilterCompareType.COMPARE_NUMBER:
                queryBuilder += filter.left.name + " " + filter.operator.value + " " + str(filter.right.value) + " "
            case FilterCompareType.COMPARE_ENUM:
                queryBuilder += filter.left.name + " " + filter.operator.value + " " + filter.right.value.value + " "
    
    return queryBuilder