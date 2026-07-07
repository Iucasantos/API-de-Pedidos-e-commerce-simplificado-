from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import ItemCreate, ItemUpdate, ItemResponse
from app.Services import SItems_pedido

router = APIRouter(prefix="/clientes/{cliente_id}/pedidos/{pedido_id}",tags=["Items"])

@router.post("/item/produto/{produto_id}",response_model=ItemResponse,operation_id="criar_item")
def router_criar_item(
    novo_item:ItemCreate,
    cliente_id:str,
    pedido_id:str,
    produto_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.criar_item(novo_item,cliente_id,pedido_id,produto_id,db)

@router.get("/item/{item_id}",response_model=ItemResponse,operation_id="pegar_item")
def router_pegar_item(
    item_id:str,
    cliente_id:str,
    pedido_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.pegar_item(item_id,cliente_id,pedido_id,db)

@router.get("/item",response_model=list[ItemResponse],operation_id="pegar_itens")
def router_pegar_itens(
    cliente_id:str,
    pedido_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.pegar_itens(cliente_id,pedido_id,db)

@router.get("/todoitem",response_model=list[ItemResponse],operation_id="pegar_todo_item")
def router_pegar_todo_item(
    cliente_id:str,
    pedido_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.pegar_todo_item(cliente_id,pedido_id,db)
    
@router.put("/item/{item_id}",response_model=ItemResponse,operation_id="atualizar_item")
def router_atualizar_item(
    new_item:ItemUpdate,
    item_id:str,
    cliente_id:str,
    pedido_id:str,
    produto_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.atualizar_item(new_item,item_id,cliente_id,pedido_id,produto_id,db)

@router.delete("/item/{item_id}",response_model=ItemResponse,operation_id="deletar_item")
def router_deletar_item(
    item_id:str,
    cliente_id:str,
    pedido_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.deletar_item(cliente_id,pedido_id,item_id,db)

@router.delete("/item",response_model=ItemResponse,operation_id="deletar_itens")
def router_deletar_itens(
    cliente_id:str,
    pedido_id:str,
    db:Session = Depends(get_db)):
    return SItems_pedido.deletar_itens(cliente_id,pedido_id,db)