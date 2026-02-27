
from fastapi import APIRouter

auth_router = APIRouter(prefix='/autenticacao', tags=['autenticacao'])

@auth_router.get('/')
async def autenticar():
    return {'mensagem':'Você acessou a rota de autenticação'}


#criar banco de dados para salvar usuarios, pedidos, senha com SQLAlchemy e ORM..



