from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy_utils.types import ChoiceType
from dotenv import load_dotenv
import os

load_dotenv()
SQLALCHEMY_URL = os.getenv('SQLALCHEMY_URL')
# CONFIGURAÇÃO DO SQLITE SEGURO PARA FASTAPI
# Se a URL começar com sqlite, adicionamos o argumento necessário
if SQLALCHEMY_URL and SQLALCHEMY_URL.startswith("sqlite"):
    db = create_engine(SQLALCHEMY_URL, connect_args={"check_same_thread": False})
else:
    db = create_engine(SQLALCHEMY_URL)

base = declarative_base()

#criar as classes e tabelas do db
class Usuario(base):
    __tablename__='usuarios'

    id = Column('id', Integer, primary_key=True, autoincrement=True)
    nome = Column('nome', String(100), nullable=False)
    email = Column('email', String(100), nullable=False)
    telefone = Column('telefone', String(20))
    senha = Column('senha', String(100))
    ativo = Column('ativo', Boolean)
    admin = Column('admin', Boolean, default=False) 

    def __init__(self, nome, email, senha, telefone, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.telefone = telefone
        self.ativo = ativo
        self.admin = admin

#pedidos
class Pedido(base):
    __tablename__='pedidos'

    #status_pedidos = (
     #   ('Em preparo', 'Em preparo'),
      #  ('Cancelado', 'Cancelado'),
       # ('Finalizado', 'Finalizado')
    #)
    id = Column('id', Integer, primary_key=True, autoincrement=True)
    status = Column('status',String(50))
    usuario = Column('usuario', ForeignKey('usuarios.id'))
    preco =  Column('preco', Float)
    itens = relationship('ItemPedido', cascade='all, delete') #cascade exclui todos os itens relacionado ao pedido selecionado.
    
    def __init__(self, usuario, status='EM PREPARO', preco=0):
        self.usuario = usuario
        self.preco = preco
        self.status = status

    def calcular_preco(self):
        self.preco = sum(item.preco_unitario * item.quantidade for item in self.itens)
        


#itens do pedidos
class ItemPedido(base):
    __tablename__= 'itens_do_pedido'

    id = Column('id', Integer, primary_key=True, autoincrement=True)
    quantidade = Column('quantidade', Integer)
    sabor = Column('sabor', String(100))
    tamanho = Column('tamanho', String(20))
    preco_unitario = Column('preco_unitario', Float)
    pedido = Column('pedido', ForeignKey('pedidos.id'))

    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido):
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario
        self.pedido = pedido
       

