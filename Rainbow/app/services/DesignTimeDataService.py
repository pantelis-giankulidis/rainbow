from app.models.pydantic.TbRfDepartmentIn import TbRfDepartmentIn
from ast import stmt
from app.models.TbRfTimeZone import TbRfTimeZone
from app.models.TbRfFrequency import TbRfFrequency
from app.models.TbRfEntity import TbRfEntity
from app.models.pydantic.TbRfTimeZoneIn import TbRfTimeZoneIn
from app.models.pydantic.TbRfRowSetClassIn import TbRfRowSetClassIn
from app.models.pydantic.TbRfFrequencyIn import TbRfFrequencyIn
from app.models.pydantic.TbRfContactInfoIn import TbRfContactInfoIn
from app.models.pydantic.TbRfEntityIn import TbRfEntityIn
from app.models.TbRfRowSetClass import TbRfRowSetClass
from app.models.TbRfContactInfo import TbRfContactInfo
from app.models.TbRfDepartment import TbRfDepartment
from sqlalchemy.orm import Session
from sqlalchemy import select, Sequence
from fastapi import Depends 
from datetime import datetime
from app.Database import get_database_session

class DesignTimeDataService:
    def __init__(self, db: Session):
        self.db = db

    def insert_row_set_class(self, rsc: TbRfRowSetClassIn, user: str):
        try:
            rsc_db = TbRfRowSetClass(**rsc.model_dump())
            rsc_db.start_tstamp = datetime.now()
            rsc_db.end_tstamp = datetime(3000, 1, 1, 0, 0, 0)
            rsc_db.inserted_by = user
            self.db.add(rsc_db)
            self.db.commit()
            self.db.refresh(rsc_db)
        except Exception as e:
            self.db.rollback()
            raise e
        return rsc_db

    def insert_timezone(self, tz: TbRfTimeZoneIn):
        tz_db = TbRfTimeZone(**tz.model_dump())
        self.db.add(tz_db)
        self.db.commit()
        self.db.refresh(tz_db)
        return tz_db

    def insert_frequency(self, fr: TbRfFrequencyIn):
        fr_db = TbRfFrequency(**fr.model_dump())
        self.db.add(fr_db)
        self.db.commit()
        self.db.refresh(fr_db)
        return fr_db

    def insert_contact_info(self, contact_info: TbRfContactInfoIn):
        contact_info_db = TbRfContactInfo(**contact_info.model_dump())
        self.db.add(contact_info_db)
        self.db.commit()
        self.db.refresh(contact_info_db)
        return contact_info_db

    def insert_department(self, dept: TbRfDepartmentIn):
        dept_db = TbRfDepartment(**dept.model_dump())
        self.db.add(dept_db)
        self.db.commit()
        self.db.refresh(dept_db)
        return dept_db

    def insert_entity(self, entity: TbRfEntityIn):
        entity_db = TbRfEntity(**entity.model_dump())
        self.db.add(entity_db)
        self.db.commit()
        self.db.refresh(entity_db)
        return entity_db

    def get_row_set_classes(self) -> Sequence[TbRfRowSetClass]:
        stmt = select(TbRfRowSetClass)
        result = self.db.execute(stmt)
        row_set_classes = result.scalars().all()
        return row_set_classes

    def get_time_zones(self) -> Sequence[TbRfTimeZone]:
        stmt = select(TbRfTimeZone)
        result = self.db.execute(stmt)
        timezones = result.scalars().all()
        return timezones

    def get_frequencies(self) -> Sequence[TbRfFrequency]:
        stmt = select(TbRfFrequency)
        result = self.db.execute(stmt)
        frequencies = result.scalars().all()
        return frequencies
    
    def get_contact_infos(self) -> Sequence[TbRfContactInfo]:
        stmt = select(TbRfContactInfo)
        result = self.db.execute(stmt)
        contact_infos = result.scalars().all()
        return contact_infos

    def get_departments(self) -> Sequence[TbRfDepartment]:
        stmt = select(TbRfDepartment)
        result = self.db.execute(stmt)
        departments = result.scalars().all()
        return departments

    def get_entities(self) -> Sequence[TbRfEntity]:
        stmt = select(TbRfEntity)
        result = self.db.execute(stmt)
        entities = result.scalars().all()
        return entities
        
def get_design_time_data_service(db: Session = Depends(get_database_session)):
    return DesignTimeDataService(db)
