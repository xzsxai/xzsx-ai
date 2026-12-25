# 在 LiteLLM 中使用 XZSX AI

XZSX AI 提供 OpenAI 兼容接口，LiteLLM 可按 OpenAI 兼容供应商方式接入。LiteLLM 的配置字段随版本变化，本文给出通用写法，请同时参考其当前版本文档。

## 准备

```bash
pip install litellm
export XZSX_API_KEY="sk-xxxx"   # 替换为控制台创建的 Key，仅保存在本地环境
```

不要把真实密钥写进 YAML 并提交到 Git；用环境变量引用。

## Python 调用

```python
import os
from litellm import completion

response = completion(
    model="openai/gpt-5.5",  # 模型 ID 以控制台 / GET https://xzsxai.com/v1/models 为准
    api_base="https://xzsxai.com/v1",
    api_key=os.environ["XZSX_API_KEY"],
    messages=[{"role": "user", "content": "用一句话介绍 XZSX AI。"}],
)
print(response.choices[0].message.content)
```

## Proxy / config.yaml 示例

```yaml
model_list:
  - model_name: xzsx-chat
    litellm_params:
      model: openai/gpt-5.5
      api_base: https://xzsxai.com/v1
      api_key: os.environ/XZSX_API_KEY
```

按 LiteLLM 当前版本方式启动 Proxy 后，客户端把 Base URL 指向你自己的 LiteLLM Proxy，并使用 Proxy 自己的访问密钥（与 XZSX AI 的 Key 分开管理，不要混用或公开）。

## 排错

- **401**：`XZSX_API_KEY` 未注入运行进程，或 Key 已禁用。
- **404 / 路径重复**：`api_base` 应为 `https://xzsxai.com/v1`，不要再拼 `/v1/chat/completions`。
- **模型不存在**：先查 `GET https://xzsxai.com/v1/models` 与控制台权限，再改 `model`。
- 更多见 [FAQ](faq.md)。
