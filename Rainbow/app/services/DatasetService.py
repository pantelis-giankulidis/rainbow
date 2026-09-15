from app.models.pydantic.FilterCompareType import FilterCompareType
from app.Database import get_async_database_session
from fastapi import Depends 
from app.models.TbRfRowSetClass import TbRfRowSetClass
from app.models.pydantic.Filter import Filter
from app.utils.SqlBuildingBlocks import get_dataset_query_with_where
from sqlalchemy.ext.asyncio import AsyncSession
from app.utils.SQLExpressionVisitor import visit

class DatasetService:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_dataset_by_filter(self, filter: Filter):
        
        queryBuilder = visit(filter)            

        query = get_dataset_query_with_where(queryBuilder)
        result = await self.db.execute(query, {"active": True})
        rsc = result.mappings().all 
        return rsc

def get_dataset_service(db: AsyncSession = Depends(get_async_database_session)):
    return DatasetService(db)