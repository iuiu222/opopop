import argparse
import uvicorn
from assistant.config import init_langsmith
from assistant.chains import chat

def cli_chat():
    init_langsmith()
    session_id = "cli_session"
    print("欢迎使用 LangChain 对话助手！输入 'exit' 退出。")
    while True:
        user_input = input("你: ")
        if user_input.lower() == "exit":
            print("再见！")
            break
        response = chat(session_id, user_input)
        print(f"助手: {response}")

def run_server():
    init_langsmith()
    uvicorn.run("assistant.server:app", host="localhost", port=8000, reload=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LangChain 对话助手")
    parser.add_argument("--server", action="store_true", help="启动 LangServe 服务")
    args = parser.parse_args()
    
    if args.server:
        run_server()
    else:
        cli_chat()