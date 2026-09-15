from app.models.TbRfFrequency import FrequencyMeasureUnit
from pydantic import BaseModel 

class TbRfFrequencyIn(BaseModel):
    frequency_name: str
    measure: FrequencyMeasureUnit