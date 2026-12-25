# 在 Claude Code 中使用 XZSX AI

XZSX AI 提供 Anthropic 兼容端点，可供 Claude Code 等支持 Anthropic Messages API 的工具使用。

## 准备

1. 打开 https://xzsxai.com ，注册/登录后在控制台创建 API Key。
2. 在控制台确认可用模型与计费；模型名称以控制台和 `GET https://xzsxai.com/v1/models` 返回为准。
3. 不要把真实密钥提交到 Git、截图或公开聊天中；泄露后立即在控制台轮换。

## 配置环境变量

```bash
export ANTHROPIC_BASE_URL="https://xzsxai.com"
export ANTHROPIC_AUTH_TOKEN="sk-xxxx"   # 替换为你自己的 Key，仅保存在本地
# 如你的版本使用 ANTHROPIC_API_KEY，请按该版本文档二选一，不要同时混用来源不明的变量。
```

> 注意：Anthropic 兼容端点为 `POST https://xzsxai.com/v1/messages`，请求头包含 `x-api-key` 与 `anthropic-version: 2023-06-01`。部分工具会自动在 Base URL 后追加 `/v1/messages`，因此 Base URL 通常填 `https://xzsxai.com` 而不是带 `/v1` 的地址；若工具要求填写完整端点，则按其文档填写。

## 验证

先用 curl 验证密钥与端点（模型名换成控制台中可用的 Muse 模型）：

```bash
curl -sS https://xzsxai.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-opus-4-8","max_tokens":128,"messages":[{"role":"user","content":"hi"}]}'
```

验证成功后再启动 Claude Code，并在工具内选择与账号权限一致的模型。

## 常见问题

- **401**：密钥错误、已禁用或变量未在当前终端生效；重新导出后重启工具。
- **404**：Base URL 多写了 `/v1` 导致路径重复，或少写了路径；按上文区分。
- **模型不存在/无权限**：先查 `/v1/models` 与控制台分组，不要照抄示例模型名。
- 更多见 [FAQ](faq.md)，切换工具见 [CC Switch](cc-switch.md)。
