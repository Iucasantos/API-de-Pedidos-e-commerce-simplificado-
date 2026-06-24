
import uuid
from enum import Enum
from sqlalchemy import (Column,String,Integer,ForeignKey,Numeric,Boolean,Enum as SQLEnum)
from app.database import Base

class Status(str, Enum):
    ABERTO = "Aberto"
    PAGO = "Pago"
    ENVIADO = "Enviado"
    CANCELADO = "Cancelado"

class Clientes(Base):
    __tablename__ = "clientes"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    nome = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    telefone = Column(String, nullable=False)
    endereco = Column(String, nullable=False)
    ativo = Column(Boolean, default=True)

class Pedidos(Base):
    __tablename__ = "pedidos"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    cliente_id = Column(String,ForeignKey("clientes.id"),nullable=False)
    quantidade = Column(Integer)
    valor_total = Column(Numeric(10, 2),default=0.00)
    status = Column(SQLEnum(Status),default=Status.ABERTO)
    ativo = Column(Boolean, default=True)

class Produtos(Base):
    __tablename__ = "produtos"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    nome = Column(String, nullable=False)
    descricao = Column(String, nullable=False)
    preco = Column(Numeric(10, 2), nullable=False)
    estoque = Column(Integer, nullable=False)
    ativo = Column(Boolean, default=True)

class Item_pedido(Base):
    __tablename__ = "itens_pedido"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    pedido_id = Column(String,ForeignKey("pedidos.id"),nullable=False)
    produto_id = Column(String,ForeignKey("produtos.id"),nullable=False)
    quantidade = Column(Integer, nullable=False)
    valor_total = Column(Numeric(10, 2),default=0.00,nullable=False)
    preco_unit = Column(Numeric(10, 2),default=0.00,nullable=False)
    ativo = Column(Boolean, default=True)