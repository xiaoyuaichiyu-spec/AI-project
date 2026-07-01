from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

# 读取 HTML 模板文件
current_dir = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(current_dir, "templates", "index.html")
with open(html_path, 'r', encoding='utf-8') as f:
    HTML_TEMPLATE = f.read()

# ===== 配置区域 =====
API_KEY = "sk-c3aacddc99f54f30b5885239f7dca300"
BASE_URL = "https://ws-0soq31v3ynw95urh.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)

# 定义请求数据模型
class TranslateRequest(BaseModel):
    text: str

# 定义响应数据模型
class TranslateResponse(BaseModel):
    translated: str

@app.get("/", response_class=HTMLResponse)
async def index():
    return HTML_TEMPLATE

@app.post("/translate", response_model=TranslateResponse)
async def translate(req: TranslateRequest):
    try:
        if not req.text.strip():
            raise HTTPException(status_code=400, detail="请输入要翻译的内容")
        
        messages = [
            {"role": "system", "content": "你是一位专业的翻译官，请将用户输入的中文翻译为地道的英文，只输出翻译结果，不要额外解释。"},
            {"role": "user", "content": req.text}
        ]
        
        completion = client.chat.completions.create(
            model="qwen3.7-max",
            messages=messages,
            stream=False
        )
        
        translated_text = completion.choices[0].message.content
        return TranslateResponse(translated=translated_text)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
