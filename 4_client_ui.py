import mesop as me
import mesop.labs as mel
import requests

# Cấu hình tiêu đề và giao diện trang
@me.page(path="/chat", title="LLM Chatbot")
def page():
    mel.chat(chat_handler, title="My LLM Chatbot", bot_user="AI Assistant")

def chat_handler(input: str, history: list[mel.ChatMessage]):
    """
    Hàm xử lý khi người dùng bấm gửi tin nhắn.
    history của Mesop tự động lưu trữ các tin nhắn trước đó trên UI.
    """
    # 1. Chuyển đổi format history của Mesop sang format API cần
    api_history = []
    for msg in history:
        # Mesop phân biệt bằng msg.role (là một object hoặc chuỗi tùy phiên bản, thường dựa trên thiết lập)
        role = "user" if msg.role == "user" else "assistant"
        api_history.append({"role": role, "content": msg.content})

    # Payload gửi lên API (Stateless)
    payload = {
        "history": api_history,
        "message": input
    }

    try:
        # 2. Gọi API streaming từ backend FastAPI
        response = requests.post(
            "http://localhost:8000/api/chat", 
            json=payload, 
            stream=True,
            timeout=60
        )
        
        # 3. Trả kết quả (yield) từng cụm từ về cho Mesop hiển thị real-time
        full_response = ""
        for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
            if chunk:
                full_response += chunk
                yield full_response

    except Exception as e:
        yield f"Lỗi kết nối đến Server API: {str(e)}"