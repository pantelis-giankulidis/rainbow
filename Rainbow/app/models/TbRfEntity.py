import enum
from app.Database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Enum

class EntityType(enum.Enum):
    APPLICATION = "Application"
    BUSINESS_FUNCTION = "Business Function"
    BRANCH = "Branch"
    PROJECT = "Project"
    ALL = "ALL"
    

class TbRfEntity(Base):
    __tablename__ = "TB_RF_ENTITY"
    entity_id = Column(Integer, primary_key=True, nullable=False)
    entity_name = Column(String, nullable = False)
    department_id = Column(Integer, ForeignKey("TB_RF_DEPARTMENT.department_id"))
    entity_type = Column(Enum(EntityType, values_callable=lambda x: [e.value for e in x]))

    def to_dict(self):
        return {
            "entity_id": self.entity_id,
            "entity_name": self.entity_name,
            "department_id": self.department_id,
            "entity_type": self.entity_type.value
        }

    