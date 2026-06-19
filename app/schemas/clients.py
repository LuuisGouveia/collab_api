from pydantic import BaseModel, EmailStr

class ClientCreate(BaseModel):
    client_nome: str
    phone: str
    address: str
    email: EmailStr

class ClientResponse(BaseModel):
    id: int
    client_nome: str
    phone: str
    address: str
    email: EmailStr

    class Config:
        from_attributes = True
