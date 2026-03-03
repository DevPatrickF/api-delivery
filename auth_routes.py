
from fastapi import APIRouter, Depends, HTTPException
from models import Usuario #fazer busca de um  usuario pra verificar pra criar uma conta
from dependencies import pegar_sessao
from main import bcrypt_context
from schema import usuario_schema


auth_router = APIRouter(prefix='/autenticacao', tags=['autenticacao'])

@auth_router.get('/')
async def autenticar():
    return {'mensagem':'Você acessou a rota de autenticação'} 


@auth_router.post('/auth/criar_conta')
async def criar_conta(usuarioschema:usuario_schema, sessao_criar = Depends(pegar_sessao)):
    usuario = sessao_criar.query(Usuario).filter(Usuario.email==usuarioschema.email).first()
    if usuario:
       raise HTTPException(status_code=400, detail='Email existente')

    else:
        senha_criptografada = bcrypt_context.hash(usuarioschema.senha)
        novo_usuario = Usuario(usuarioschema.nome, usuarioschema.email, senha_criptografada, usuarioschema.telefone, usuarioschema.ativo, usuarioschema.admin)
        sessao_criar.add(novo_usuario)
        sessao_criar.commit()
        return {'Mensagem': f'Usuario cadastrado {usuarioschema.email}'}
    
    




#criar banco de dados para salvar usuarios, pedidos, senha com SQLAlchemy e ORM..


