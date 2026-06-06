from typing import List, Dict

class ChatContextManager:
    def __init__(self, system_prompt: str = "Bạn là một trợ lý AI hữu ích và lịch sự."):
        self.system_prompt = system_prompt

    def format_messages(self, history: List[Dict[str, str]], current_message: str) -> str:
        """
        Chuyển đổi list lịch sử chat thành định dạng ChatML của Qwen Model.
        history dạng: [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]
        """
        formatted_prompt = f"<|im_start|>system\n{self.system_prompt}<|im_end|>\n"
        
        # Thêm các câu thoại cũ vào ngữ cảnh
        for msg in history:
            formatted_prompt += f"<|im_start|>{msg['role']}\n{msg['content']}<|im_end|>\n"
            
        # Thêm câu hỏi hiện tại
        formatted_prompt += f"<|im_start|>user\n{current_message}<|im_end|>\n"
        formatted_prompt += "<|im_start|>assistant\n"
        
        return formatted_prompt