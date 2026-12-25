#!/usr/bin/env bash
# XZSX AI — curl 示例
# 使用前先在控制台创建 API Key，并通过环境变量传入，不要把真实密钥写进代码或提交到 Git。
#   export XZSX_API_KEY="sk-xxxx"   # 替换为你自己的 Key，仅保存在本地环境
#   bash examples/curl.sh
set -euo pipefail

: "${XZSX_API_KEY:?请先设置环境变量 XZSX_API_KEY}"
BASE_URL="${XZSX_BASE_URL:-https://xzsxai.com/v1}"
MODEL="${XZSX_MODEL:-gpt-5.5}"

echo "== 查询模型列表 =="
curl -sS "$BASE_URL/models" \
  -H "Authorization: Bearer $XZSX_API_KEY"
echo

echo "== Chat Completions =="
curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $XZSX_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"messages\": [
      {\"role\": \"system\", \"content\": \"You are a helpful assistant.\"},
      {\"role\": \"user\", \"content\": \"用一句话介绍 XZSX AI。\"}
    ]
  }"
echo

# 其他 OpenAI 兼容端点（参数以控制台/在线文档为准）：
#   POST $BASE_URL/images/generations   图片生成
#   POST $BASE_URL/audio/speech         语音合成
#   POST $BASE_URL/audio/transcriptions 语音转写（multipart/form-data）
# Anthropic 兼容端点：POST https://xzsxai.com/v1/messages
#   Header: x-api-key: $XZSX_API_KEY, anthropic-version: 2023-06-01
