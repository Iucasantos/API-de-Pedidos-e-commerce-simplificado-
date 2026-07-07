from fastapi_mcp import FastApiMCP
from app.Routers import (clientes_router,produtos_router,pedidos_router,itens_router)
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
app = FastAPI()

app.include_router(clientes_router)
app.include_router(produtos_router)
app.include_router(pedidos_router)
app.include_router(itens_router)

def mount_mcp(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"], 
        allow_credentials=True,
        allow_methods=["*"],  
        allow_headers=["*"],  
    )
    mcp = FastApiMCP(app)
    mcp.mount(app)
