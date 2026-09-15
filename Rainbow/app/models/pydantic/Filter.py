from app.models.pydantic.FilterNode import FilterNode
from app.models.pydantic.FilterType import FilterType
from pydantic import BaseModel, Field
from typing import Union, Literal

class Filter(BaseModel):
    node_type: Literal["node"]
    filter_type: FilterType 
    left: Union[FilterNode, Filter, None] = Field(default = None, discriminator="node_type")
    right: Union[FilterNode, Filter, None] = Field(default = None, discriminator="node_type")

Filter.model_rebuild()
FilterNode.model_rebuild()