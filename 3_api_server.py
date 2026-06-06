from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Dict
from llama_cpp import Llama
from json import dumps
from app_context import ChatContextManager

app = FastAPI(title="LLM Chatbot API")

# Khởi tạo model dùng chung (Global)
llm = Llama(model_path="./qwen2.5-1.5b-instruct-q4_k_m.gguf", n_ctx=2048, n_threads=4)
context_manager = ChatContextManager()

# Định nghĩa cấu trúc dữ liệu đầu vào
class ChatRequest(BaseModel):
    history: List[Dict[str, str]] # Ví dụ: [{"role": "user", "content": "Hi"}]
    message: str

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    # 1. Biến đổi context vô trạng thái dựa vào history nhận được từ client
    full_prompt = context_manager.format_messages(request.history, request.message)
    
    # 2. Hàm generator để stream data về client
    def stream_generator():
        output_stream = llm(
            prompt=full_prompt,
            max_tokens=512,
            temperature=0.7,
            stream=True
        )
        for chunk in output_stream:
            token = chunk["choices"][0]["text"]
            # Gửi text thuần hoặc định dạng JSON tùy bạn, ở đây gửi text thuần
            yield token

    return StreamingResponse(stream_generator(), media_type="text/plain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)