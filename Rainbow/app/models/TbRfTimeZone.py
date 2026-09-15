from app.Database import Base
from sqlalchemy import Column, Integer, String

class TbRfTimeZone(Base):
    __tablename__ = "TB_RF_TIMEZONE"
    time_zone_id = Column(Integer, primary_key = True, nullable = False)
    time_zone_name = Column(String, nullable = False)
    gmt_offset = Column(Integer, nullable = False)


    def to_dict(self):
        return {
            "time_zone_id": self.time_zone_id,
            "time_zone_name": self.time_zone_name,
            "gmt_offset": self.gmt_offset,
        }