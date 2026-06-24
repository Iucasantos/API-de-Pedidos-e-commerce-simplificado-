from sqlalchemy.orm import Session
from app.models import Pedidos, Clientes,Status
from app.schemas import PedidoCreate, PedidoUpdate
from fastapi import HTTPException

#&================================|Operações repetitivas|================================# 

def verify_orders(cliente_id:str,db:Session):
    pedidos = db.query(Pedidos).join(Clientes).filter(
        Pedidos.cliente_id == cliente_id,
        Clientes.ativo == True,
        Pedidos.ativo == True
    ).all()
    return pedidos

def get_order(cliente_id:str,pedido_id:str,db:Session):
    pedido = db.query(Pedidos).join(Clientes).filter(
        Pedidos.id == pedido_id,
        Pedidos.cliente_id == cliente_id,
        Clientes.ativo == True,
        Pedidos.ativo == True    
    ).first()
    if not pedido:
        raise HTTPException(
            status_code=404,
            detail="Nenhum pedido encontrado"
        )
    return pedido

def get_orders(cliente_id:str,db:Session):
    pedidos = db.query(Pedidos).join(Clientes).filter(
        Pedidos.cliente_id == cliente_id,
        Clientes.ativo == True,
        Pedidos.ativo == True
    ).all()
    if not pedidos:
        raise HTTPException(
            status_code=404,
            detail="Nenhum pedido encontrado"
        )
    return pedidos

#&===================================|Serviços|===================================

def criar_pedido(novo_pedido:PedidoCreate,cliente_id:str, db:Session):
    from app.Services.SClientes import get_client
    cliente = get_client(cliente_id,db)
    novo_pedido.cliente_id = cliente.id
    
    pedido = Pedidos(cliente_id = novo_pedido.cliente_id)
    
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    return pedido

def pegar_pedido(cliente_id:str,pedido_id:str,db:Session):
    return get_order(cliente_id,pedido_id,db)

def pegar_pedidos(cliente_id:str,db:Session):
    return get_orders(cliente_id,db)

def atualizar_pedido(novo_pedido:PedidoUpdate,cliente_id:str,pedido_id:str,db:Session):
    from app.Services.SItems_pedido import deletar_itens
    pedido = get_order(cliente_id,pedido_id,db)

    if pedido.status == Status.CANCELADO:
        raise HTTPException(
            status_code=409,
            detail="Pedidos cancelados não pdoem ser alterados"
        )
    elif pedido.status == Status.ENVIADO:
        raise HTTPException(
            status_code=409,
            detail="Pedidos cancelados não podem ser alterados"
        )
    elif pedido.status == Status.ABERTO:
        if novo_pedido.status == Status.CANCELADO:
            deletar_itens(cliente_id,pedido_id,db)

            pedido.status = novo_pedido.status

            db.commit()
            db.refresh(pedido)
            return pedido
        
        elif novo_pedido.status == Status.PAGO:
            pedido.status = novo_pedido.status
            
            db.commit()
            db.refresh(pedido)
            return pedido
        else:
            raise HTTPException(
            status_code=404,
            detail="Status inválido ou não encontrado"
        )
    elif pedido.status == Status.PAGO:
        if novo_pedido.status == Status.CANCELADO:
            deletar_itens(cliente_id,pedido_id,db)

            pedido.status = novo_pedido.status

            db.commit()
            db.refresh(pedido)
            return pedido
        elif novo_pedido.status == Status.ENVIADO:

            pedido.status = novo_pedido.status

            db.commit()
            db.refresh(pedido)
            return pedido
        else:
            raise HTTPException(
            status_code=404,
            detail="Status inválido ou não encontrado"
            )
    else:
        raise HTTPException(
            status_code=404,
            detail="Status inválido ou não encontrado"
        )
         
def deletar_pedido(cliente_id:str,pedido_id:str,db:Session):
    from app.Services.SItems_pedido import deletar_itens
    pedido = get_order(cliente_id,pedido_id,db)
    if pedido.status == Status.ABERTO:
        raise HTTPException(
            status_code=409,
            detail="Pedidos ABERTOs não podem ser excluidos"
        )
    
    deletar_itens(cliente_id,pedido_id,db)

    pedido.ativo = False

    db.commit()
    db.refresh(pedido)
    return pedido

def deletar_pedidos(cliente_id:str,db:Session):
    from app.Services.SItems_pedido import deletar_itens, verify_item

    pedidos = get_orders(cliente_id,db)
    for pedido in pedidos:
        pedido_id = pedido.id
        itens = verify_item(cliente_id,pedido_id,db)
        if itens:
            deletar_itens(cliente_id,pedido_id,db)
        pedido.ativo = False

    db.commit()
    return pedidos
