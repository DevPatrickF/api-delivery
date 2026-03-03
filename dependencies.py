
from models import db
from sqlalchemy.orm import sessionmaker

def pegar_sessao():
    try:
        sessao = sessionmaker(bind=db) 
        sessao_criar = sessao()
        yield sessao_criar
    finally:
        sessao_criar.close()