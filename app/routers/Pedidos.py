from fastapi import APIRouter,Depends
from app.database import get_db
from sqlalchemy.orm import Session
from app.schemas import PedidoCreate, PedidoResponse, PedidoUpdate
from app.Services import SPedidos

router = APIRouter(prefix="/clientes/{cliente_id}/pedidos",tags=["Pedidos"])

@router.post("/",response_model=PedidoResponse,operation_id="criar_pedido")
def router_criar_pedido(novo_pedido:PedidoCreate,cliente_id:str,db :Session = Depends(get_db)):
    return SPedidos.criar_pedido(novo_pedido,cliente_id,db)

@router.get("/",response_model=list[PedidoResponse],operation_id="pegar_pedidos")
def router_pegar_pedidos(cliente_id:str, db :Session = Depends(get_db)):
    return SPedidos.pegar_pedidos(cliente_id,db)

@router.get("/{pedido_id}",response_model=PedidoResponse,operation_id="pegar_pedido")
def router_pegar_pedido(cliente_id:str,pedido_id:str, db :Session = Depends(get_db)):
    return SPedidos.pegar_pedido(cliente_id,pedido_id,db)

@router.put("/{pedido_id}",response_model=PedidoResponse,operation_id="atualizar_pedido")
def router_atualizar_pedido(
    novo_pedido:PedidoUpdate,
    cliente_id:str,
    pedido_id:str,
    db:Session = Depends(get_db)):
    return SPedidos.atualizar_pedido(novo_pedido,cliente_id,pedido_id,db)

@router.delete("/{pedido_id}",response_model=PedidoResponse,operation_id="deletar_pedido")
def router_deletar_pedido(cliente_id:str,pedido_id:str,db :Session = Depends(get_db)):
    return SPedidos.deletar_pedido(cliente_id,pedido_id,db)

@router.delete("/",response_model=list[PedidoResponse],operation_id="deletar_pedidos")
def router_deletar_pedidos(cliente_id:str, db :Session = Depends(get_db)):
    return SPedidos.deletar_pedidos(cliente_id,db)