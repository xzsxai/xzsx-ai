"""XZSX AI — Python 示例（OpenAI 兼容接口）

安装：pip install openai
运行前设置环境变量（不要把真实密钥写进代码）：
    export XZSX_API_KEY="sk-xxxx"  # 替换为控制台创建的 Key
    python examples/python_chat.py
"""
import os
import sys

from openai import OpenAI

api_key = os.environ.get("XZSX_API_KEY")
if not api_key:
    sys.exit("请先设置环境变量 XZSX_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url=os.environ.get("XZSX_BASE_URL", "https://xzsxai.com/v1"),
)

# 查看可用模型（以控制台/接口返回为准）
# for model in client.models.list().data:
#     print(model.id)

response = client.chat.completions.create(
    model=os.environ.get("XZSX_MODEL", "gpt-5.5"),
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "用一句话介绍 XZSX AI。"},
    ],
)
print(response.choices[0].message.content)

# 流式输出示例：
# stream = client.chat.completions.create(
#     model="gpt-5.5",
#     messages=[{"role": "user", "content": "你好"}],
#     stream=True,
# )
# for chunk in stream:
#     print(chunk.choices[0].delta.content or "", end="", flush=True)
