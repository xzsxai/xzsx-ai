# XZSX AI API 接入案例

本目录提供可直接运行的 API 接入案例。[`python_chat.py`](python_chat.py) 仅使用 Python 标准库，无需安装第三方依赖。

## 快速开始

1. 前往 [https://xzsx.vv666.ai](https://xzsx.vv666.ai) 注册账号。
2. 登录后创建 API Key。
3. 设置环境变量（请勿把真实 Key 写进代码或提交到仓库）：

   ```bash
   export XZSX_API_KEY="your-api-key"
   ```

   Windows PowerShell：

   ```powershell
   $env:XZSX_API_KEY = "your-api-key"
   ```

4. 在仓库根目录运行：

   ```bash
   python examples/python_chat.py "Hello"
   ```

程序会向 `https://api.vv666.ai/v1/chat/completions` 发送请求，并打印模型回复。请求失败时，程序会打印 HTTP 状态和响应摘要。

## 模型选择

默认模型为 `gpt-5.5`。可以通过环境变量 `XZSX_MODEL` 或命令行参数 `--model` 指定其他模型：

```bash
export XZSX_MODEL="gpt-5.5"
python examples/python_chat.py "Hello"

# 或
python examples/python_chat.py "Hello" --model gpt-5.5
```

模型 ID 以模型广场为准。

## 计费说明

一个 API Key、一个余额，即可调用 200+ 模型，并按实际使用扣费。

## 查询可用模型

设置好 `XZSX_API_KEY` 后，在仓库根目录运行：

```bash
python examples/list_models.py
```

[`list_models.py`](list_models.py) 仅使用 Python 标准库，会请求 `GET https://api.vv666.ai/v1/models`，打印模型 ID 列表和总数；请求失败时打印 HTTP 状态和响应摘要。该程序仅查询模型，不生成内容。
