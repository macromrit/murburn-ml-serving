from pydantic import BaseModel

class UserQuery(BaseModel):
    name: str
    phone: str
    email: str
    subject: str
    message: str
    