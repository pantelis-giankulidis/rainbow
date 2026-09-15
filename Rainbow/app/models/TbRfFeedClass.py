from sqlalchemy import Column, Integer, Time, String, ForeignKey
from app.database import Base
from sqlalchemy.dialects.mssql import DATETIME2

class TbRfFeedClass(Base):
    __tablename__ = "TB_RF_FEED_CLASS"
    feed_class_id = Column(Integer, primary_key=True, nullable=False)
    feed_class_name = Column(String, nullable=False)
    ola_frequency = Column(Integer, ForeignKey("TB_RF_FREQUENCY.frequency_id"), nullable = False)
    ola_time = Column(Time, nullable = False)
    external_entity_id = Column(Integer, ForeignKey("TB_RF_EXTERNAL_ENTITY.external_entity_id"))
    time_zone = Column(Integer, ForeignKey("TB_RF_TIMEZONE.time_zone_id"))
    warning_period = Column(Integer)
    start_tstamp = Column(DATETIME2(precision=4), nullable = False)
    end_tstamp = Column(DATETIME2(precision=4), nullable = False)