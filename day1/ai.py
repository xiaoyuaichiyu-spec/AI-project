from openai import OpenAI

# ===== 配置区域（请替换成你的真实密钥） =====
API_KEY = "sk-c3aacddc99f54f30b5885239f7dca300"
BASE_URL = "https://ws-0soq31v3ynw95urh.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
# ==========================================

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)

def translate_to_english(chinese_text):
    """
    这个函数负责把输入的中文翻译成英文
    """
    messages = [
        {"role": "system", "content": "你是一位专业的翻译官，请将用户输入的中文翻译为地道的英文，只输出翻译结果，不要额外解释。"},
        {"role": "user", "content": chinese_text}
    ]
    
    completion = client.chat.completions.create(
        model="qwen3.7-max",
        messages=messages,
        stream=False
    )
    
    return completion.choices[0].message.content

# ===== 程序的入口：让用户输入并展示结果 =====
if __name__ == "__main__":
    print("AI翻译助手已启动（输入 'exit' 可退出）")
    while True:
        user_input = input("\n请输入中文: ")
        if user_input.lower() == 'exit':
            break
        translated = translate_to_english(user_input)
        print(f"翻译结果: {translated}")
