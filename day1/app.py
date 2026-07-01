from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

# ===== 配置区域 =====
API_KEY = "sk-c3aacddc99f54f30b5885239f7dca300"
BASE_URL = "https://ws-0soq31v3ynw95urh.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    try:
        chinese_text = request.json.get('text', '')
        if not chinese_text:
            return jsonify({'error': '请输入要翻译的内容'}), 400
        
        messages = [
            {"role": "system", "content": "你是一位专业的翻译官，请将用户输入的中文翻译为地道的英文，只输出翻译结果，不要额外解释。"},
            {"role": "user", "content": chinese_text}
        ]
        
        completion = client.chat.completions.create(
            model="qwen3.7-max",
            messages=messages,
            stream=False
        )
        
        translated_text = completion.choices[0].message.content
        return jsonify({'translated': translated_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
