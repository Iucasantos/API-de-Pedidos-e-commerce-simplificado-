from sqlalchemy.orm import Session
from app.models import Produtos
from app.schemas import ProdutoCreate, ProdutoUpdate
from fastapi import HTTPException

#&================================|Operações repetitivas|================================# 

def get_product(produto_id:str,db:Session):
    produto = db.query(Produtos).filter(
        Produtos.id == produto_id,
        Produtos.ativo == True
    ).first()
    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Nenhum produto encontrado"
        )
    return produto

def get_products(db:Session):
    produtos = db.query(Produtos).filter(
        Produtos.ativo == True
    ).all()
    if not produtos:
        raise HTTPException(
            status_code=404,
            detail="Nenhum produto encontrado"
        )
    return produtos

#&================================|Serviços|================================# 

def criar_produto(novo_produto:ProdutoCreate,db:Session):      
    produto = Produtos(
        nome = novo_produto.nome,
        descricao = novo_produto.descricao,
        preco = novo_produto.preco,
        estoque = novo_produto.estoque
    )
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto

def pegar_produto(produto_id:str,db:Session):
    return get_product(produto_id,db)

def pegar_produtos(db:Session):
    return get_products(db)

def atualizar_produto(produto_update:ProdutoUpdate,produto_id:str,db:Session):
    produto = get_product(produto_id,db)

    produto.nome = produto_update.nome
    produto.descricao = produto_update.descricao
    produto.preco = produto_update.preco
    produto.estoque = produto_update.estoque

    db.commit()
    db.refresh(produto)
    return produto

def deletar_produto(produto_id:str,db:Session):
    produto = db.query(Produtos).filter(
        Produtos.id == produto_id
    ).first()
    if not produto:
        return None
    else:
        produto.ativo = False
        db.commit()
        db.refresh(produto)
        return produto
    