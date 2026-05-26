from fastapi import FastAPI
from langserve import add_routes
from .chains import create_chat_chain
from .config import init_langsmith

init_langsmith()

app = FastAPI(title="LangChain 对话助手", version="1.0")

add_routes(
    app,
    create_chat_chain(),
    path="/chat",
    enabled_endpoints=["invoke", "batch", "stream"],
)

@app.get("/")
def root():
    return {"message": "欢迎使用 LangChain 对话助手 API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)