from app.Database import Base 
from sqlalchemy import Column, Integer, String, ForeignKey

class TbRfDepartment(Base):
    __tablename__ = "TB_RF_DEPARTMENT"
    department_id = Column(Integer, primary_key = True, nullable = False)
    department_name = Column(String, nullable = False)
    leader_contact_info_id = Column(Integer, ForeignKey("TB_RF_CONTACT_INFO.contact_info_id"))
    leader_name = Column(String, nullable = False)

    def to_dict(self):
        return {
            "department_id": self.department_id,
            "department_name": self.department_name,
            "leader_contact_info_id": self.leader_contact_info_id,
            "leader_name": self.leader_name
        }