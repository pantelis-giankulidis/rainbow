import enum
from sqlalchemy import Column, Integer, String, Enum, ForeignKey, Time
from sqlalchemy.dialects.mssql import DATETIME2
from app.Database import Base


class ReportType(enum.Enum):
    GENERIC_INGESTION = "Generic Ingestion"
    CLUSTER_INGESTION = "Cluster Ingestion"
    BRANCH_EXPORTION = "Branch Exportion"
    PROJECT = "Project"
    NOTHING = "Nothing"

class TbRfRowSetClass(Base):
    __tablename__ = "TB_RF_ROW_SET_CLASS"
    row_set_class_id = Column(Integer, primary_key = True, index = True, autoincrement = True)
    row_set_class_name = Column(String, nullable = False)
    start_tstamp = Column(DATETIME2(precision=4), nullable = False)
    end_tstamp = Column(DATETIME2(precision=4), nullable = False)
    row_set_class_type = Column(Enum(ReportType, values_callable=lambda x: [e.value for e in x]))
    inserted_by = Column(String, nullable = False)
    entity_id = Column(Integer, ForeignKey("TB_RF_ENTITY.entity_id"), nullable = False)
    sla_frequency = Column(Integer, ForeignKey("TB_RF_FREQUENCY.frequency_id"), nullable = False)
    sla_time = Column(Time, nullable = False)
    time_zone = Column(Integer, ForeignKey("TB_RF_TIMEZONE.time_zone_id"))

    def to_dict(self):
        return {
            "row_set_class_id": self.row_set_class_id,
            "row_set_class_name": self.row_set_class_name,
            "start_tstamp": self.start_tstamp.strftime("%Y-%m-%d %H:%M:%S"),
            "end_tstamp": self.end_tstamp.strftime("%Y-%m-%d %H:%M:%S"),
            "row_set_class_type": self.row_set_class_type.value,
            "inserted_by": self.inserted_by,
            "entity_id": self.entity_id,
            "sla_frequency": self.sla_frequency,
            "sla_time": self.sla_time.strftime("%H:%M:%S"),
            "time_zone": self.time_zone
        }
