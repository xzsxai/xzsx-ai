"""XZSX AI — Python 示例（OpenAI 兼容接口，仅标准库，无需第三方依赖）

官网/控制台：https://xzsx.vv666.ai  主 API：https://api.vv666.ai  备用 API：https://api.lk666.ai
运行前设置环境变量（不要把真实密钥写进代码）：
    export XZSX_API_KEY="sk-xxxx"  # 替换为控制台创建的 Key
    export XZSX_MODEL="<model-id-from-/v1/models>"
    python3 examples/python_chat.py
"""
import json
import os
import sys
import urllib.error
import urllib.request

api_key = os.environ.get("XZSX_API_KEY")
model = os.environ.get("XZSX_MODEL")
if not api_key or not model:
    sys.exit("请先设置 XZSX_API_KEY 与 XZSX_MODEL（先从 /v1/models 查看可用模型）")
base_url = os.environ.get("XZSX_BASE_URL", "https://api.vv666.ai/v1").rstrip("/")

payload = {
    "model": model,
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "用一句话介绍 XZSX AI。"},
    ],
}
request = urllib.request.Request(
    f"{base_url}/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    },
    method="POST",
)
try:
    with urllib.request.urlopen(request, timeout=120) as response:
        data = json.load(response)
except urllib.error.HTTPError as error:
    sys.exit(f"请求失败：{error.code} {error.read().decode('utf-8', 'replace')}")
print(data["choices"][0]["message"]["content"])
