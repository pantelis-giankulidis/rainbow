from sqlalchemy import text 

dataset_query = "SELECT * FROM TB_RF_ROW_SET_CLASS"

dataset_query_where = "SELECT * FROM TB_RF_ROW_SET_CLASS WHERE "

dataset_query_filtered = """SELECT * FROM TB_RF_ROW_SET_CLASS
                                INNER JOIN TB_RF_ENTITY ON TB_RF_ROW_SET_CLASS.entity_id = TB_RF_ENTITY.entity_id
                                INNER JOIN TB_RF_FREQUENCY ON TB_RF_ROW_SET_CLASS.sla_frequency = TB_RF_FREQUENCY.frequency_id
                                INNER JOIN TB_RF_TIMEZONE ON TB_RF_ROW_SET_CLASS.time_zone = TB_RF_TIMEZONE.time_zone_id
                                WHERE TB_RF_ROW_SET_CLASS.entity_id = :entity_id
                                AND TB_RF_ROW_SET_CLASS.sla_frequency = :sla_frequency
                                AND TB_RF_ROW_SET_CLASS.time_zone = :time_zone"""

def get_dataset_query():
    return text(dataset_query)

def get_dataset_query_with_where(where: str):
    return text(dataset_query_where + where)