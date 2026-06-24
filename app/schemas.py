from pydantic import BaseModel,EmailStr,ConfigDict,Field
from app.models import Status
from decimal import Decimal


#&==============================|Clientes|==============================

class ClientBase(BaseModel):
    nome:str
    email:EmailStr
    telefone:str
    endereco : str

class ClientCreate(ClientBase):
    pass

class ClientUpdate(ClientBase):
    pass

class ClientResponse(ClientBase):
    id : str
    ativo : bool

    model_config = ConfigDict(
        from_attributes=True
    )

#&==============================|Produtos|==============================

class ProdutoBase(BaseModel):
    nome:str
    descricao:str
    preco: Decimal = Field(ge=0)
    estoque:int = Field(ge=0)

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoUpdate(ProdutoBase):
    pass

class ProdutoResponse(ProdutoBase):
    id:str
    ativo: bool

    model_config = ConfigDict(
        from_attributes=True
    )

#&==============================|Item_pedido|==============================

class ItemBase(BaseModel):
    quantidade:int = Field(ge=0)

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id:str
    valor_total: Decimal = Field(ge=0)
    preco_unit: Decimal = Field(ge=0)
    pedido_id:str
    produto_id:str
    ativo: bool

    model_config = ConfigDict(
        from_attributes=True
    )

#&==============================|Pedidos|==============================

class PedidoBase(BaseModel):
    pass
class PedidoCreate(PedidoBase):
    cliente_id:str

class PedidoUpdate(PedidoBase):
    status:Status

class PedidoResponse(PedidoBase):
    id:str
    cliente_id:str
    quantidade:int = Field(ge=0)
    valor_total: Decimal = Field(ge=0,)
    status:Status

    model_config = ConfigDict(
        from_attributes=True
    )