from pydantic import BaseModel

class UserSchema(BaseModel):
    id:int
    firstName: str
    lastName: str
    email: str