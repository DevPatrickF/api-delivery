

from fastapi import Depends, HTTPException
from models import db
from sqlalchemy.orm import sessionmaker
from models import Usuario
from jose import jwt, JWTError
from main import SECRETY_KEY, ALGORITHM, oauth2schema

def pegar_sessao():
    try:
        sessao = sessionmaker(bind=db) 
        sessao_criar = sessao() #criamos instancia do db
        yield sessao_criar
    finally:
        sessao_criar.close()



#funcao pra verificar token 
def verificar_token(token: str = Depends(oauth2schema), sessao_criar = Depends(pegar_sessao)): 
    print('Token recebido: ', token)
    try:
        dic_info = jwt.decode(token, SECRETY_KEY, ALGORITHM)
        id_usuario = int(dic_info.get('user_id'))
    except JWTError as erro:
        print(erro)
        raise HTTPException(status_code=401, detail='Acesso negado, verifique a validade do token.')
    
    usuario = sessao_criar.query(Usuario).filter(Usuario.id==id_usuario).first() #fazer uma consulta no db pra ver se o usuario existe, filtrar o usuario por id / primeiro usuario
    if not usuario:
        raise HTTPException(status_code=401, detail='Acesso inválido, usuario inexistete.')
    return usuario