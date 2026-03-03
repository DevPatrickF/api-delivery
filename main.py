
from fastapi import FastAPI
from passlib.context import CryptContext #criptografar senhas.
from dotenv import load_dotenv
import os

load_dotenv()
SECRETY_KEY = os.getenv('SECRETY_KEY')


app = FastAPI()

bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router) #incluir e usar os roteadores que vem do auth e order




