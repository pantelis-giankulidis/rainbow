from pydantic import BaseModel
from typing import Optional

class TbRfContactInfoIn(BaseModel):
    contact_info_id: int
    email: Optional[str] = None
    phone_number:str
    secondary_phone_number: Optional[str] = None
    url: Optional[str] = None

        