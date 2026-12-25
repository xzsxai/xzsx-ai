# 在 Claude Code 中使用 XZSX AI

XZSX AI 提供 Anthropic 兼容端点，可供 Claude Code 等支持 Anthropic Messages API 的工具使用。

- 官网/控制台：https://xzsx.vv666.ai
- 主 API：https://api.vv666.ai
- 备用 API：https://api.lk666.ai

## 准备

1. 打开 https://xzsx.vv666.ai ，注册/登录后在控制台创建 API Key。
2. 在控制台确认可用模型与计费；模型 ID 以控制台和 `GET https://api.vv666.ai/v1/models` 返回为准，不要照抄示例占位符。
3. 不要把真实密钥提交到 Git、截图或公开聊天中；泄露后立即在控制台轮换。

## 配置环境变量

```bash
export ANTHROPIC_BASE_URL="https://api.vv666.ai"
export ANTHROPIC_AUTH_TOKEN="sk-xxxx"   # 替换为你自己的 Key，仅保存在本地
# 备用线路可把 Base URL 换为 https://api.lk666.ai（同样不要带 /v1）
```

> 注意：Anthropic 兼容端点为 `POST https://api.vv666.ai/v1/messages`，请求头包含 `x-api-key` 与 `anthropic-version: 2023-06-01`。Claude Code 会自动追加 `/v1/messages`，因此 Base URL 填 bare host `https://api.vv666.ai`，不要带 `/v1`，否则会出现 `/v1/v1/messages`。

## 验证

先用 curl 验证密钥与端点（把模型占位符换成 `/v1/models` 中可用的模型 ID）：

```bash
export XZSX_MODEL="<model-id-from-/v1/models>"
curl -sS https://api.vv666.ai/v1/messages \
  -H "x-api-key: $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"$XZSX_MODEL\",\"max_tokens\":128,\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}]}"
```

验证成功后再启动 Claude Code。

## 常见问题

- **401**：密钥错误、已禁用或变量未在当前终端生效；重新导出后重启工具。
- **404**：Base URL 多写了 `/v1` 导致路径重复。
- **模型不存在/无权限**：先查 `/v1/models` 与控制台分组。
- 更多见 [FAQ](faq.md)，切换工具见 [CC Switch](cc-switch.md)。
