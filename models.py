from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types import ChoiceType


db = create_engine('mysql+pymysql://root:02041996@localhost/delivery') #criando o banco de dados com create_engine e conexao dele
base = declarative_base() #criando a base do db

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
    #itens = 
    
    def __init__(self, usuario, status='EM PREPARO', preco=0):
        self.usuario = usuario
        self.preco = preco
        self.status = status


#itens do pedidos

class itens_pedidos(base):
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
       

