import uuid
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import
from postgresql import base

#define os estatus dos pedidos
class status(str, Enum):
    ABERTO = "Aberto"
    PAGO = "Pago"
    ENVIADO = "Enviado"
    CANCELADO = "Cancelado"

#molde dos clientes
class clientes(base):
    __tablename__ = 'clientes'
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    nome = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    telefone = Column(String, nullable=False)
    endereço = Column(String, nullable=False)

#molde dos pedidos
class pedidos(base):
    __tablename__ = 'pedidos'
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    cliente_id = Column(String, ForeignKey('clientes.id'), nullable=False)
    quantidade = Column(Integer, nullable=False)
    valor_total = Column(Numeric(10, 2), default=0.00)
    status = Column(SQLEnum(status), default=status.ABERTO)

    