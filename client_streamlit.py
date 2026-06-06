import streamlit as st
import requests

st.title("My LLM Chatbot (Streamlit)")

# Khởi tạo lịch sử chat trong session state của Streamlit nếu chưa có
if "messages" not in st.session_state:
    st.session_state.messages = []

# Hiển thị các tin nhắn cũ
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Nhận câu hỏi mới từ người dùng
if prompt := st.chat_input("Bạn muốn hỏi gì?"):
    with st.chat_message("user"):
        st.markdown(prompt)

    # Chuẩn bị payload gửi lên FastAPI (Stateless)
    # Lấy lịch sử cũ chuyển đổi sang format API cần
    api_history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]

    # Lưu câu hỏi hiện tại vào lịch sử local trước
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Gọi API backend và hiển thị kết quả stream
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""

        response = requests.post(
            "http://localhost:8001/api/chat",
            json={"history": api_history, "message": prompt},
            stream=True
        )

        for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
            if chunk:
                full_response += chunk
                response_placeholder.markdown(full_response + "▌")

        response_placeholder.markdown(full_response)

    # Lưu câu trả lời của trợ lý vào lịch sử local
    st.session_state.messages.append({"role": "assistant", "content": full_response})