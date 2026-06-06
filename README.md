# 🤖 Ứng dụng Chatbot AI Vô Trạng Thái (Stateless Chatbot Application)

Dự án này minh họa cách xây dựng một ứng dụng Chatbot AI hoàn chỉnh từ tầng thấp nhất (Inference mô hình ngôn ngữ lớn - LLM trực tiếp trên phần cứng cục bộ) cho đến việc thiết kế API Server và xây dựng giao diện người dùng (UI) tương tác trực quan.

Ứng dụng được tối ưu hóa cấu hình để chạy trực tiếp trên các dòng máy cá nhân cấu hình vừa phải (đặc biệt hỗ trợ tăng tốc phần cứng cực tốt trên các dòng chip **Apple Silicon M1/M2/M3/M4** thông qua bộ tăng tốc đồ họa Metal).

---

## 🧭 Kiến Trúc & Cách Thức Hoạt Động

Ứng dụng được thiết kế theo mô hình **Stateless (Vô trạng thái)** ở phía Backend nhằm tối ưu hiệu năng và dễ dàng mở rộng.

1. **Client-Side (Frontend):** Người dùng nhập câu hỏi trên giao diện. Trình duyệt tự động quản lý và lưu giữ toàn bộ lịch sử cuộc trò chuyện (Chat History). Khi người dùng gửi tin nhắn mới, Frontend sẽ đóng gói _toàn bộ lịch sử + câu hỏi mới_ gửi lên Server.
2. **Server-Side (Backend API):** Nhận gói dữ liệu từ Client, sử dụng bộ quản lý ngữ cảnh (`ChatContextManager`) để format dữ liệu này thành cấu trúc `ChatML` (định dạng chuẩn mà mô hình hiểu được). Sau đó, Server nạp vào mô hình LLM.
3. **Inference Loop & Streaming:** Mô hình tiến hành tính toán và sinh ra câu trả lời theo dạng **Stream (Dòng chảy dữ liệu)**. Từng từ (Token) sau khi được tạo ra sẽ lập tức truyền về Client theo thời gian thực (Real-time), mang lại trải nghiệm mượt mà không cần chờ đợi toàn bộ câu trả lời hoàn thành.

---

## 🛠️ Công Cụ & Thư Viện Sử Dụng

### 1. Mô hình Ngôn ngữ (LLM Core)

- **Mô hình:** `Qwen2.5-1.5B-Instruct` (Định dạng `.gguf`).
- **Đặc điểm:** Đây là mô hình siêu nhỏ gọn (1.5 tỷ tham số), hiểu và xử lý tiếng Việt cực kỳ tốt, phản hồi nhanh và tiêu tốn rất ít RAM/GPU.
- **Thư viện xử lý:** `llama-cpp-python` - Thư viện ràng buộc (Binding) Python cho `llama.cpp`, cho phép chạy mô hình LLM trực tiếp bằng C/C++ trên CPU hoặc GPU cục bộ (Metal trên Mac, CUDA trên Nvidia).

### 2. Tầng API (Backend)

- **FastAPI:** Framework viết Web API hiệu năng cao cho Python. Tận dụng cơ chế `Asynchronous` (Bất đồng bộ) giúp xử lý đa luồng tốt.
- **Uvicorn:** Bộ thực thi ASGI server (Asynchronous Server Gateway Interface) giúp chạy ứng dụng FastAPI.
- **Pydantic:** Sử dụng để kiểm tra, định nghĩa cấu trúc dữ liệu đầu vào (Validation data) một cách chặt chẽ.

### 3. Tầng Giao diện (Frontend Client)

- **Streamlit:** Thư viện mã nguồn mở mạnh mẽ, cho phép biến các kịch bản Python thành giao diện web tương tác chỉ trong vài dòng code. Tự quản lý `Session State` để lưu lịch sử chat cục bộ.
- **Requests:** Thư viện gửi gói tin HTTP trong Python, cấu hình đặc biệt với cơ chế `stream=True` để nhận dữ liệu đổ về liên tục từ Server.

---

## 📂 Cấu Trúc Thư Mục Dự Án

```text
AI-for-DEV/
├── .venv/                          # Môi trường ảo Python (Virtual Environment)
├── qwen2.5-1.5b-instruct-q4_k_m.gguf # File trọng số mô hình LLM (Tải từ HuggingFace)
├── app_context.py                  # Module thiết kế cấu trúc Ngữ cảnh (Stateless Context)
├── 3_api_server.py                 # Backend Server (FastAPI) - Thực hiện Inference Loop
├── client_streamlit.py             # Giao diện Chatbot (Streamlit App Client)
└── README.md                       # Tài liệu hướng dẫn (File này)
```

### 🚀 Hướng Dẫn Cài Đặt & Chạy Ứng Dụng

## Bước 1: Chuẩn bị Mô hình

Tải file mô hình qwen2.5-1.5b-instruct-q4_k_m.gguf từ HuggingFace về máy và đặt vào thư mục gốc của dự án AI-for-DEV.

## Bước 2: Tạo môi trường ảo và Cài đặt Thư viện

Mở Terminal tại thư mục dự án và chạy các lệnh sau:

# 1. Tạo môi trường ảo Python

### Bước 1: Tải và Chuẩn bị Mô hình LLM (Quan trọng)

Vì file mô hình có dung lượng lớn (~1.1 GB) nên đã được cấu hình bỏ qua trong hệ thống Git (`.gitignore`). Để chạy được dự án, bạn cần tự tải mô hình này về máy theo hướng dẫn sau:

1. **Tải file mô hình:** Truy cập vào HuggingFace và tải phiên bản định dạng GGUF của Qwen:
   - **Link tải trực tiếp:** [Qwen2.5-1.5B-Instruct-Q4_K_M.gguf](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf)
   - _(Lưu ý: Bạn cũng có thể vào [Trang chủ Repository của Qwen2.5-GGUF](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF) nếu muốn chọn các phiên bản nén khác như Q4_0, Q8_0 hoặc các model dung lượng lớn hơn như 3B, 7B tùy cấu hình máy)._

2. **Cấu hình vị trí:** Sau khi tải xong, hãy copy file `qwen2.5-1.5b-instruct-q4_k_m.gguf` và đặt trực tiếp vào thư mục gốc của dự án này (nằm cùng cấp với các file `3_api_server.py` và `client_streamlit.py`).

3. **Kiểm tra đường dẫn:** Mở file `3_api_server.py`, đảm bảo tham số `model_path` đang trỏ đúng tên file bạn vừa tải:
   ```python
   llm = Llama(model_path="./qwen2.5-1.5b-instruct-q4_k_m.gguf", n_ctx=2048, n_threads=4)
   ```

```bash
python3 -m venv .venv
```

# 2. Kích hoạt môi trường ảo

```bash
source .venv/bin/activate
```

# 3. Cài đặt các thư viện cần thiết

```bash
pip install llama-cpp-python langchain-core fastapi uvicorn requests streamlit
```

## Bước 3: Khởi chạy Hệ thống (Cần mở 2 cửa sổ Terminal song song)

1. Khởi động Backend API Server (Terminal 1):

```bash
source .venv/bin/activate
python 3_api_server.py
```

```text
Hệ thống sẽ tải mô hình vào RAM/GPU. Khi bạn thấy dòng chữ INFO: Uvicorn server running on http://0.0.0.0:8000 xuất hiện nghĩa là Server đã sẵn sàng nhận yêu cầu từ Port 8000.
```

2. Khởi động Frontend Client (Terminal 2):

```bash
source .venv/bin/activate
streamlit run client_streamlit.py
```

Trình duyệt web sẽ tự động mở ra giao diện chat tại địa chỉ http://localhost:8501. Giờ đây bạn có thể nhập câu hỏi và theo dõi quá trình sinh chữ thời gian thực từ mô hình AI cục bộ của bạn!

### 🧠 Tóm Tắt Luồng Dữ Liệu Kỹ Thuật

[Người Dùng] ──(Gõ câu hỏi)──> [Giao diện Streamlit]
│ (Đóng gói câu hỏi + Toàn bộ Lịch sử chat)
▼
[Trình duyệt Web] <──(Stream từng từ)── [FastAPI Server (Port 8000)]
│ (Định dạng qua ChatContextManager)
▼
[Llama-Cpp-Python Core] ──(Vòng lặp Inference)──> [GPU / CPU]
