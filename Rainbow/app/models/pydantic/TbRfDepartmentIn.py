from pydantic import BaseModel

class TbRfDepartmentIn(BaseModel):
    department_id: int
    department_name: str
    leader_contact_info_id: int
    leader_name: str