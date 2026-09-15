import enum

class FilterType(enum.Enum):
    AND = "AND"
    OR = "OR"
    NOT = "NOT"
    