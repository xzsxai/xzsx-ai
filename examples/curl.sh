#!/usr/bin/env bash
# XZSX AI — curl 示例
# 官网/控制台：https://xzsx.vv666.ai  主 API：https://api.vv666.ai  备用 API：https://api.lk666.ai
# 使用前在控制台创建 API Key，并通过环境变量传入，不要把真实密钥写进代码或提交到 Git。
#   export XZSX_API_KEY="sk-xxxx"   # 替换为你自己的 Key，仅保存在本地环境
#   export XZSX_MODEL="<model-id-from-/v1/models>"
#   bash examples/curl.sh
set -euo pipefail

: "${XZSX_API_KEY:?请先设置环境变量 XZSX_API_KEY}"
: "${XZSX_MODEL:?请先设置 XZSX_MODEL，先从 /v1/models 查看可用模型}"
BASE_URL="${XZSX_BASE_URL:-https://api.vv666.ai/v1}"

echo "== 查询模型列表 =="
curl -sS "$BASE_URL/models" \
  -H "Authorization: Bearer $XZSX_API_KEY"
echo

echo "== Chat Completions（OpenAI 兼容）=="
curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $XZSX_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$XZSX_MODEL\",
    \"messages\": [
      {\"role\": \"system\", \"content\": \"You are a helpful assistant.\"},
      {\"role\": \"user\", \"content\": \"用一句话介绍 XZSX AI。\"}
    ]
  }"
echo

# Anthropic 兼容：POST https://api.vv666.ai/v1/messages
#   Header: x-api-key: $XZSX_API_KEY, anthropic-version: 2023-06-01
#   Body 含 model、max_tokens、messages；模型 ID 同样从 /v1/models 确认。
# Gemini 兼容：工具 Base URL 填 https://api.vv666.ai（bare host，不要带 /v1），
#   具体路径/请求头以控制台与工具当前文档为准。
# 媒体类为异步任务：先创建任务，再轮询结果；把同步聊天请求改成媒体请求前，
#   先在控制台确认端点与参数，见 docs/faq.md。
