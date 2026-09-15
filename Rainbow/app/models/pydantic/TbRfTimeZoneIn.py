from pydantic import BaseModel

class TbRfTimeZoneIn(BaseModel):
    time_zone_name: str 
    gmt_offset: int
