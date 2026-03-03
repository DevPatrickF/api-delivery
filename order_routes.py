from fastapi import APIRouter, Depends
from dependencies import pegar_sessao
from models import Pedido
from schema import pedido_schema


order_router = APIRouter(prefix='/pedidos', tags=['pedidos'])


@order_router.get('/')
async def pedidos():
    return {'mensagem':'Voce acessou a rota de pedidos'}



@order_router.post('/pedido')
async def criar_pedido(pedidoschema: pedido_schema, sessao_criar = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario = pedidoschema.id_usuario)
    sessao_criar.add(novo_pedido)
    sessao_criar.commit()
    return {'Mensagem': f'Pedido criado com sucesso, agradecemos a preferencia! ID do pedido: {novo_pedido.id}'}