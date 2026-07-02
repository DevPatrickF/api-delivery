from fastapi import APIRouter, Depends, HTTPException
from dependencies import pegar_sessao, verificar_token
from models import Pedido, Usuario, ItemPedido
from schema import pedido_schema, ItemPedidoSchema


order_router = APIRouter(prefix='/pedidos', tags=['pedidos'], dependencies=[Depends(verificar_token)])


@order_router.get('/')
async def pedidos():
    return {'mensagem':'Voce acessou a rota de pedidos'}


#rota para criar um pedido
@order_router.post('/pedido')
async def criar_pedido(pedidoschema: pedido_schema, sessao_criar = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario = pedidoschema.id_usuario)
    sessao_criar.add(novo_pedido)
    sessao_criar.commit()
    return {'Mensagem': f'Pedido criado com sucesso, agradecemos a preferencia! ID do pedido: {novo_pedido.id}'}


#rota para cancelar pedido
@order_router.post('/cancelar/{id_pedido}')
async def cancelar_pedido(id_pedido: int,  sessao_criar = Depends(pegar_sessao), usuario:Usuario = Depends(verificar_token)):
    pedido = sessao_criar.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado.")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail='Voce não tem autorização para fazer esse cancelamento.')
    pedido.status = 'Cancelado'
    sessao_criar.commit()
    return {
        'Mensagem':f'Pedido numero: {id_pedido}, cancelado com sucesso.'
    }


#rota pra listar todos os pedidos.
@order_router.get('/listar')
async def listar_pedidos(sessao_criar = Depends(pegar_sessao), usuario:Usuario = Depends(verificar_token)):
    if usuario.admin == False:
        raise HTTPException(status_code=401, detail='Você não tem autorização para fazer essa operação.')
    else: 
        pedidos = sessao_criar.query(Pedido).all()
        return {
            'pedidos': pedidos
        }
    


#rota pra adc item ao pedido.
@order_router.post('/pedido/adicionar-item/{id_pedido}')
async def adc_item_pedido(id_pedido: int, item_pedido_schema: ItemPedidoSchema, sessao_criar = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedido = sessao_criar.query(Pedido).filter(Pedido.id == id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail='Pedido não existe.')
    elif not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail='Voce nao tem autorização pra fazer essa operação.')
    item_pedido = ItemPedido(item_pedido_schema.quantidade, item_pedido_schema.sabor, item_pedido_schema.tamanho, item_pedido_schema.preco_unitario, id_pedido)
    sessao_criar.add(item_pedido)
    pedido.calcular_preco()
    sessao_criar.commit()
    return {
        'Mensagem': 'item criado com sucesso.',
        'item_id': item_pedido.id,
        'preco_pedido': pedido.preco
    }


#remover pedido
@order_router.post('/pedido/remover-item/{id_item_pedido}')
async def remover_item_pedido(id_item_pedido: int, item_pedido_schema: ItemPedidoSchema, sessao_criar = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    item_pedido = sessao_criar.query(ItemPedido).filter(ItemPedido.id == id_item_pedido).first()
    pedido = sessao_criar.query(Pedido).filter(Pedido.id == item_pedido.pedido).first()
    if not item_pedido:
        raise HTTPException(status_code=400, detail='Item no pedido não existe.')
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail='Voce nao tem autorização pra fazer essa operação.')
    sessao_criar.delete(item_pedido)
    pedido.calcular_preco()
    sessao_criar.commit()
    return {
        'Mensagem': 'item removido com sucesso.',
        'pedido': item_pedido.pedido
    }


#finalizar um pedido
@order_router.post('/finalizar/{id_pedido}')
async def finalizar_pedido(id_pedido: int,  sessao_criar = Depends(pegar_sessao), usuario:Usuario = Depends(verificar_token)):
    pedido = sessao_criar.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado.")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail='Voce não tem autorização para fazer esse cancelamento.')
    pedido.status = 'Finalizado'
    sessao_criar.commit()
    return {
        'Mensagem':f'Pedido numero: {id_pedido}, finalizado com sucesso.',
        'pedido': pedido
    }

#rota pra visualiar um pedido.
@order_router.get('pedido/{id_pedido}')
async def visualizar_pedido(id_pedido: int, sessao_criar = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedido = sessao_criar.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail='Pedido não encontrado!')
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail= 'Voce nao tem autorização pra acessar esse pedido.')
    return {
        'quantidade_itens_pedido': len(pedido.itens),
        'pedido': pedido
    }
    
#rota pra visualizar todos os pedidos de um unico usuario.
@order_router.get('pedido/listar-pedidos-usuario/')
async def listar_pedido_usuario(sessao_criar = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedidos = sessao_criar.query(Pedido).filter(Pedido.usuario == usuario.id).all()
    return {
        'pedidos': pedidos
    }
















#visualizar um pedido

#visualizar todos os pedidos de um usuario.