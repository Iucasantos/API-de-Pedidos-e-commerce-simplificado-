from sqlalchemy.orm import Session
from app.models import Clientes,Pedidos
from app.schemas import ClientCreate, ClientUpdate
from fastapi import HTTPException

#&================================|Operações repetitivas|================================# 

def get_client(cliente_id:str,db:Session):
    cliente = db.query(Clientes).filter(
        Clientes.id == cliente_id,
        Clientes.ativo == True
    ).first()
    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Nenhum cliente encontrado"
        )
    return cliente

def get_clients(db:Session):
    clientes = db.query(Clientes).filter(
        Clientes.ativo == True
    ).all()
    if not clientes:
        raise HTTPException(
            status_code=404,
            detail="Nenhum cliente encontrado"
        )
    return clientes

#&================================|Serviços|================================# 

def criar_cliente(novo_cliente : ClientCreate,db:Session):
    cliente = Clientes(
        nome = novo_cliente.nome,
        email = novo_cliente.email,
        telefone = novo_cliente.telefone,
        endereco = novo_cliente.endereco
    )
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente

def pegar_clientes(db:Session):
    return get_clients(db)

def pegar_cliente(cliente_id:str,db:Session):
    return get_client(cliente_id,db)

def atualizar_cliente(novo_cliente : ClientUpdate,cliente_id:str,db:Session):
    cliente = get_client(cliente_id,db)

    cliente.nome = novo_cliente.nome
    cliente.email = novo_cliente.email
    cliente.telefone = novo_cliente.telefone
    cliente.endereco = novo_cliente.endereco

    db.commit()
    db.refresh(cliente)
    return cliente

def deletar_cliente(cliente_id:str,db:Session):
    from app.Services.SPedidos import deletar_pedidos,verify_orders
    cliente = get_client(cliente_id,db)
    orders = verify_orders(cliente_id,db)
    if orders:
        deletar_pedidos(cliente_id,db)

    cliente.ativo = False
    db.commit()
    db.refresh(cliente)
    return cliente
