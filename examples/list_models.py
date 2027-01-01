"""列出 XZSX AI 可用模型（仅使用 Python 标准库）。

用法：
    export XZSX_API_KEY="your-api-key"
    python examples/list_models.py

本程序仅查询模型列表，不生成内容。切勿把真实 API Key 写进代码。
"""

import json
import os
import sys
import urllib.error
import urllib.request

MODELS_URL = "https://api.vv666.ai/v1/models"


def main() -> int:
    api_key = os.environ.get("XZSX_API_KEY")
    if not api_key:
        print("错误：请先设置环境变量 XZSX_API_KEY。", file=sys.stderr)
        return 1

    request = urllib.request.Request(
        MODELS_URL,
        headers={"Authorization": f"Bearer {api_key}"},
        method="GET",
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

    models = data.get("data") if isinstance(data, dict) else None
    if not isinstance(models, list):
        print("响应格式异常：", file=sys.stderr)
        print(json.dumps(data, ensure_ascii=False)[:1000], file=sys.stderr)
        return 1

    model_ids = [
        model["id"]
        for model in models
        if isinstance(model, dict) and isinstance(model.get("id"), str)
    ]
    for model_id in model_ids:
        print(model_id)
    print(f"共 {len(model_ids)} 个模型")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
