from sqlalchemy.orm import Session
class LineageChangeService:
    def __init__(self, db: Session):
        self.db = db
    
    def applyLocalChanges(self, metadata: int):
        self.loc = "Local" if int < 0 else "Global"