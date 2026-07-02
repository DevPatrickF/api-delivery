from pydantic import BaseModel
from typing import Optional


#schemas de usuario
class usuario_schema(BaseModel):
    nome: str
    email: str
    senha: str
    telefone:str
    ativo: Optional[bool]
    admin: Optional[bool]

    class Config:
        from_attributes = True   #para interpretar a class acima como um obj e nao um dicionario. pra saber que é o usuario models.



class pedido_schema(BaseModel):
    id_usuario: int

    class Config:
        from_attributes = True
    

class login_schema(BaseModel):
    email: str
    senha: str

    class Config:
        from_attributes = True


class ItemPedidoSchema(BaseModel):
    quantidade: int
    sabor: str
    tamanho: str
    preco_unitario: float
    
    class Config:
        from_attributes = True
