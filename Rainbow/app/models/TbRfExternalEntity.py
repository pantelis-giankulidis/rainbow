from app.database import Base 
from sqlalchemy import Column, Integer, String

class TbRfExternalEntity(Base):
    __tablename__ = "TB_RF_EXTERNAL_ENTITY"
    external_entity_id = Column(Integer, primary_key = True, nullable = False)
    external_entity_name = Column(String, nullable = False)
    provider_name = Column(String, nullable = False)