
from fastapi import APIRouter, Depends, HTTPException
from models import Usuario #fazer busca de um  usuario pra verificar pra criar uma conta
from dependencies import pegar_sessao, verificar_token
from main import bcrypt_context, ALGORITHM, ACESS_TOKEN_EXPIRE_MINUTES, SECRETY_KEY
from schema import usuario_schema, login_schema
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm

auth_router = APIRouter(prefix='/autenticacao', tags=['autenticacao'])


#funcao pra criar token
def criar_token(id_usuario, duracao_token=timedelta(minutes=(ACESS_TOKEN_EXPIRE_MINUTES))):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dicionario_info = {'user_id': str(id_usuario), 'exp':data_expiracao}
    jwt_codificado = jwt.encode(dicionario_info, SECRETY_KEY, ALGORITHM)
    return jwt_codificado




#funcao pra autenticar o usuario 
def autenticar_usuario(email, senha, sessao_criar):
    usuario = sessao_criar.query(Usuario).filter(Usuario.email==email).first()
    if not usuario:
        return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False
    return usuario


@auth_router.get('/')
async def autenticar():
    return {'mensagem':'Você acessou a rota de autenticação'} 


@auth_router.post('/criar_conta')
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
    

#criar rota de login
@auth_router.post('/login')
async def login(loginschema:login_schema, sessao_criar = Depends(pegar_sessao)):
    usuario = sessao_criar.query(Usuario).filter(Usuario.email==loginschema.email).first()
    if not usuario:
        raise HTTPException(status_code=400, detail= 'Usuario não encontrado ou credencias invalidas')
    else:
        access_token = criar_token(usuario.id)
        refresh_token = criar_token(usuario.id, duracao_token=timedelta(days=7)) #refresh de token dentro de 7 dias.
        return {
                'access_token': access_token,
                'refresh_token': refresh_token
                }
    

#rota pra oauth2 pra autenticação.
@auth_router.post('/login-form')
async def login_form(dados_form: OAuth2PasswordRequestForm = Depends(), sessao_criar = Depends(pegar_sessao)):
    usuario = autenticar_usuario(dados_form.username, dados_form.password, sessao_criar)
    if not usuario:
        raise HTTPException(status_code=400, detail= 'Usuario não encontrado ou credencias invalidas')
    else:
        access_token = criar_token(usuario.id)
        return {
                'access_token': access_token,
                'token_type': 'Bearer'
                }




#rota de refresh token 
@auth_router.get('/refresh')
async def use_refresh_token(usuario:Usuario = Depends(verificar_token)):
    access_token = criar_token(usuario.id)
    return {
        'access_token': access_token
    }
    
    
    








