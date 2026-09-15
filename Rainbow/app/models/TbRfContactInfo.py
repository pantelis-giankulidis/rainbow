from app.Database import Base 
from sqlalchemy import Column, Integer, String

class TbRfContactInfo(Base):
    __tablename__ = "TB_RF_CONTACT_INFO"
    contact_info_id = Column(Integer, primary_key = True, nullable = False)
    email = Column(String)
    phone_number = Column(String, nullable = False)
    secondary_phone_number = Column(String)
    url = Column(String)

    def to_dict(self):
        return {
            "contact_info_id": self.contact_info_id,
            "email": self.email,
            "phone_number": self.phone_number,
            "secondary_phone_number": self.secondary_phone_number,
            "url": self.url
        }