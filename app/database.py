from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

CONEXAO_POSTGRES = "postgresql://postgres:senhap0stgr&@localhost:5432/meu_sistema_pedidos"

engine = create_engine(CONEXAO_POSTGRES)
base = declarative_base()

Session = sessionmaker(bind=engine)
session = Session()
