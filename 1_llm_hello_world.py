from llama_cpp import Llama

# 1. Khởi tạo Model với các tham số cấu hình phần cứng
llm = Llama(
    model_path="./qwen2.5-1.5b-instruct-q4_k_m.gguf",
    n_ctx=2048,      # Context window (độ dài ngữ cảnh tối đa)
    n_threads=4,     # Số luồng CPU sử dụng
)

# 2. Chuẩn bị Prompt và các tham số sinh văn bản (Inference Parameters)
prompt = "<|im_start|>user\nXin chào, bạn là ai?<|im_end|>\n<|im_start|>assistant\n"
max_tokens = 512
temperature = 0.7
top_p = 0.9

print("User: Xin chào, bạn là ai?")
print("AI: ", end="", flush=True)

# 3. Vòng lặp Inference (Stream output)
output_stream = llm(
    prompt=prompt,
    max_tokens=max_tokens,
    temperature=temperature,
    top_p=top_p,
    stream=True # Kích hoạt trạng thái stream từng token
)

for chunk in output_stream:
    token = chunk["choices"][0]["text"]
    print(token, end="", flush=True)
print("\n")