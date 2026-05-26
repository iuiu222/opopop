import os
from dotenv import load_dotenv
from langsmith import traceable
from langchain.callbacks.manager import tracing_v2_enabled

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "langchain-assistant")

def init_langsmith():
    if os.getenv("LANGCHAIN_API_KEY"):
        print("✅ LangSmith 监控已启用")
    else:
        print("⚠️ LangSmith API Key 未设置，将使用本地跟踪")