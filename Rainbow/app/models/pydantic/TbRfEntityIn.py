from app.models.TbRfEntity import EntityType
from pydantic import BaseModel
from typing import Optional

class TbRfEntityIn(BaseModel):
    entity_id: int
    entity_name: str
    department_id: int
    entity_type: EntityType