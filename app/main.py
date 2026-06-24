from fastapi import FastAPI
import uvicorn
from app.Routers import (clientes_router,produtos_router,pedidos_router,itens_router)

app = FastAPI()

app.include_router(clientes_router)
app.include_router(produtos_router)
app.include_router(pedidos_router)
app.include_router(itens_router)

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )