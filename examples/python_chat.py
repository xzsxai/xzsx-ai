"""XZSX AI API 接入案例（仅使用 Python 标准库）。

用法：
    export XZSX_API_KEY="your-api-key"
    python examples/python_chat.py "Hello"

可选：通过 --model 或环境变量 XZSX_MODEL 指定模型，默认 gpt-5.5。
模型 ID 以模型广场为准。切勿把真实 API Key 写进代码。
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = "https://api.vv666.ai/v1"


def main() -> int:
    parser = argparse.ArgumentParser(description="Call the XZSX AI chat API.")
    parser.add_argument("prompt", nargs="?", default="Hello", help="Message to send")
    parser.add_argument(
        "--model",
        default=os.environ.get("XZSX_MODEL", "gpt-5.5"),
        help="Model ID (default: XZSX_MODEL or gpt-5.5)",
    )
    args = parser.parse_args()

    api_key = os.environ.get("XZSX_API_KEY")
    if not api_key:
        print("错误：请先设置环境变量 XZSX_API_KEY。", file=sys.stderr)
        return 1

    payload = {
        "model": args.model,
        "messages": [{"role": "user", "content": args.prompt}],
        "max_tokens": 200,
    }
    request = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        print(f"请求失败：HTTP {error.code}", file=sys.stderr)
        print(body[:1000], file=sys.stderr)
        return 1
    except urllib.error.URLError as error:
        print(f"请求失败：{error.reason}", file=sys.stderr)
        return 1

    try:
        print(data["choices"][0]["message"]["content"])
    except (KeyError, IndexError, TypeError):
        print("响应格式异常：", file=sys.stderr)
        print(json.dumps(data, ensure_ascii=False)[:1000], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
