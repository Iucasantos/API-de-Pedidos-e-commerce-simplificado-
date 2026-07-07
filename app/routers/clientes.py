from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import ClientCreate, ClientResponse, ClientUpdate
from app.Services import SClientes

router = APIRouter(prefix="/clientes",tags=["Clientes"])

@router.post("/",response_model=ClientResponse,operation_id="criar_cliente")
def route_criar_cliente(novo_cliente: ClientCreate,db: Session = Depends(get_db)):
    return SClientes.criar_cliente(novo_cliente,db)

@router.get("/",response_model=list[ClientResponse],operation_id="pegar_clientes")
def route_pegar_clientes(db: Session = Depends(get_db)):
        return SClientes.pegar_clientes(db)

@router.get("/{cliente_id}",response_model=ClientResponse,operation_id="pegar_cliente"      )
def route_pegar_cliente(cliente_id : str,db: Session = Depends(get_db)):
    return SClientes.pegar_cliente(cliente_id,db)
    
@router.put("/{cliente_id}",response_model=ClientResponse,operation_id="atualizar_cliente")
def route_atualizar_cliente(
    novo_cliente : ClientUpdate,
    cliente_id : str,
    db: Session = Depends(get_db)):
    return SClientes.atualizar_cliente(novo_cliente,cliente_id,db)

@router.delete("/{cliente_id}",response_model=ClientResponse,operation_id="deletar_cliente")
def route_deletar_cliente(cliente_id:str,db:Session = Depends(get_db)):
     return SClientes.deletar_cliente(cliente_id,db)    