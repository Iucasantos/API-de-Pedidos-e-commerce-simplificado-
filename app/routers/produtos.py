from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import ProdutoCreate, ProdutoUpdate, ProdutoResponse
from app.Services import SProdutos

router = APIRouter(prefix="/produtos",tags=["Produtos"])

@router.post("/", response_model= ProdutoResponse)
def router_criar_produto(novo_produto:ProdutoCreate, db:Session = Depends(get_db)):
    return SProdutos.criar_produto(novo_produto,db)

@router.get("/{produto_id}",response_model=ProdutoResponse)
def router_pegar_produto(produto_id:str,db:Session = Depends(get_db)):
    return SProdutos.pegar_produto(produto_id,db)

@router.get("/",response_model=list[ProdutoResponse])
def router_pegar_produtos(db:Session = Depends(get_db)):
    return SProdutos.pegar_produtos(db)
    
@router.put("/{produto_id}",response_model=ProdutoResponse)
def router_atualizar_produto(
    produto_update:ProdutoUpdate,
    produto_id:str,
    db:Session = Depends(get_db)
    ):
    return SProdutos.atualizar_produto(produto_update, produto_id, db)

@router.delete("/{produto_id}")
def router_deletar_produto(produto_id:str, db:Session = Depends(get_db)):
    return SProdutos.deletar_produto(produto_id,db)