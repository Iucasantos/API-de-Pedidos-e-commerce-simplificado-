from sqlalchemy.orm import Session
from app.models import Item_pedido, Pedidos
from app.schemas import ItemCreate, ItemUpdate
from fastapi import HTTPException


#&================================|Operações repetitivas|================================# 
def get_all_itens(cliente_id:str,pedido_id:str,db:Session):
    itens = db.query(Item_pedido).join(Pedidos).filter(
        Pedidos.id == pedido_id,
        Pedidos.cliente_id == cliente_id,
    ).all() 
    if not itens:
        raise HTTPException(
            status_code=404,
            detail="Nenhum item encontrado"
        )
    return itens

def verify_item(cliente_id:str,pedido_id:str,db:Session):
    itens = db.query(Item_pedido).join(Pedidos).filter(
        Pedidos.id == pedido_id,
        Pedidos.cliente_id == cliente_id,
        Item_pedido.ativo == True
    ).first()
    return itens

def get_itens(cliente_id:str,pedido_id:str,db:Session):
    itens = db.query(Item_pedido).join(Pedidos).filter(
        Pedidos.id == pedido_id,
        Pedidos.cliente_id == cliente_id,
        Item_pedido.ativo == True
    ).all() 
    if not itens:
        raise HTTPException(
            status_code=404,
            detail="Nenhum item encontrado"
        )
    return itens

def get_item(item_id:str,cliente_id:str,pedido_id:str,db:Session):
    item = db.query(Item_pedido).join(Pedidos).filter(
        Pedidos.id == pedido_id,
        Pedidos.cliente_id == cliente_id,
        Item_pedido.id == item_id,
        Item_pedido.ativo == True
        
    ).first()
    if not item:
        raise HTTPException(
            status_code=404,
            detail="Nenhum item encontrado"
        )
    return item

#&================================|Serviços|================================# 

def criar_item(novo_item:ItemCreate,cliente_id:str,pedido_id:str,produto_id:str,db:Session):
    from app.Services.SPedidos import get_order
    from app.Services.SProdutos import get_product
    pedido = get_order(cliente_id,pedido_id,db)
    produto = get_product(produto_id,db)
    if produto.estoque >= novo_item.quantidade:
        valor = produto.preco * novo_item.quantidade

        item = Item_pedido(
            pedido_id = pedido.id,
            produto_id = produto.id,
            quantidade = novo_item.quantidade,
            valor_total = valor,
            preco_unit = produto.preco
        )
        produto.estoque-=novo_item.quantidade
        pedido.quantidade+=novo_item.quantidade
        pedido.valor_total+=valor
        
        db.add(item)
        db.commit()
        db.refresh(item)
        db.refresh(produto)
        db.refresh(pedido)
    else:
        raise HTTPException(
            status_code=400,
            detail="Quantidade pedida acima do estoque"
        )
    return item
        
def pegar_item(item_id:str,cliente_id:str,pedido_id:str,db:Session):
    return get_item(item_id,cliente_id,pedido_id,db)
#pega todos menos os "deletados"
def pegar_itens(cliente_id:str,pedido_id:str,db:Session):    
    return get_itens(cliente_id,pedido_id,db)
#pega até os "deletados"
def pegar_todo_item(cliente_id:str,pedido_id:str,db:Session):    
    return get_all_itens(cliente_id,pedido_id,db)

def atualizar_item(new_item:ItemUpdate,item_id:str,cliente_id:str,pedido_id:str,produto_id:str,db:Session):
    from app.Services.SPedidos import get_order
    from app.Services.SProdutos import get_product
    pedido = get_order(cliente_id,pedido_id,db)
    item = get_item(item_id,cliente_id,pedido_id,db)
    produto = get_product(produto_id,db)

    if new_item.quantidade <= produto.estoque:

        value = new_item.quantidade*produto.preco
        pedido.valor_total-=item.valor_total
        pedido.valor_total+=value
        pedido.quantidade-=item.quantidade
        pedido.quantidade+=new_item.quantidade

        produto.estoque+=item.quantidade
        item.quantidade = new_item.quantidade
        item.valor_total = value
        produto.estoque-=new_item.quantidade
        item.preco_unit=produto.preco
        
        db.commit()
        db.refresh(item)
        db.refresh(produto)
        db.refresh(pedido)
    else:
        raise HTTPException(
            status_code=400,
            detail="Quantidade pedida acima do estoque"
        )
    return item

def deletar_item(cliente_id:str,pedido_id:str,item_id:str,db:Session):
    from app.Services.SPedidos import get_order
    from app.Services.SProdutos import get_product
    item = get_item(item_id,cliente_id,pedido_id,db)
    produto_id = item.produto_id
    produto = get_product(produto_id,db)
    pedido = get_order(cliente_id,pedido_id,db)

    produto.estoque += item.quantidade
    pedido.quantidade-=item.quantidade
    pedido.valor_total-=item.valor_total
    item.ativo = False

    db.commit()
    db.refresh(item)
    db.refresh(produto)
    db.refresh(pedido)
    return item

def deletar_itens(cliente_id:str,pedido_id:str,db:Session):
    from app.Services.SPedidos import get_order
    from app.Services.SProdutos import get_product
    itens = get_itens(cliente_id,pedido_id,db )
    pedido = get_order(cliente_id,pedido_id,db)

    for item in itens:
        pedido.quantidade-=item.quantidade
        pedido.valor_total-=item.valor_total
        produto_id = item.produto_id
        produto = get_product(produto_id,db)
        produto.estoque+= item.quantidade
        item.ativo = False

    db.commit()
    return pedido