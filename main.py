
from fastapi import FastAPI
from passlib.context import CryptContext #criptografar senhas.
from dotenv import load_dotenv
import os
from fastapi.security import OAuth2PasswordBearer



load_dotenv()
SECRETY_KEY = os.getenv('SECRETY_KEY')
ALGORITHM = os.getenv('ALGORITHM')
ACESS_TOKEN_EXPIRE_MINUTES = int(os.getenv('ACESS_TOKEN_EXPIRE_MINUTES', 40))
SQLALCHEMY_URL = os.getenv('SQLALCHEMY_URL')

app = FastAPI()

from models import db, base
base.metadata.create_all(bind=db)

bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2schema = OAuth2PasswordBearer(tokenUrl='autenticacao/login-form')

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router) #incluir e usar os roteadores que vem do auth e order




