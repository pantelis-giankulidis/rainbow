import enum
from app.Database import Base 
from sqlalchemy import Column, Integer, String, Enum

class FrequencyMeasureUnit(enum.Enum):
    HOURLY = "hourly"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"
    OFTEN = "OFTEN"
    
class TbRfFrequency(Base):
    __tablename__ = "TB_RF_FREQUENCY"
    frequency_id = Column(Integer, primary_key = True, nullable = False)
    frequency_name = Column(String, nullable = False)
    measure = Column(Enum(FrequencyMeasureUnit, values_callable = lambda x: [e.value for e in x]), nullable = False)

    def to_dict(self):
        return {
            "frequency_id": self.frequency_id,
            "frequency_name": self.frequency_name,
            "measure": self.measure.value,
        }