from pydantic import BaseModel
from typing import Optional

class usuario_schema(BaseModel):
    nome: str
    email: str
    senha: str
    telefone:str
    ativo: Optional[bool]
    admin: Optional[bool]

    class Config:
        from_attributes = True   #para interpretar a class acima como um obj e nao um dicionario. pra saber que é o usuario models.


