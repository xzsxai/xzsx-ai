# 在 CC Switch 中使用 XZSX AI

CC Switch 可为 Claude Code、Codex、Gemini 等工具保存并切换供应商配置。本文只说明 XZSX AI 侧需要填入的值；CC Switch 界面字段随版本变化，请以其当前版本文档为准。

- 官网/控制台：https://xzsx.vv666.ai
- 主 API：https://api.vv666.ai
- 备用 API：https://api.lk666.ai

## 准备

1. 在 https://xzsx.vv666.ai 控制台创建 API Key，并确认模型权限与余额。
2. 模型 ID 以控制台和 `GET https://api.vv666.ai/v1/models` 返回为准。
3. 先按 [Claude Code 教程](claude-code.md) 用 curl 验证，再导入切换工具。

## Claude Code（Anthropic 兼容）

| 字段 | 值 |
| --- | --- |
| 名称 | `XZSX AI`（可自定义） |
| Base URL | `https://api.vv666.ai`（bare host，不要带 `/v1`） |
| API Key / Auth Token | `sk-xxxx`（替换为你自己的 Key，仅保存在本地） |
| 模型 | `/v1/models` 中可用的模型 ID |

备用线路把 Base URL 换为 `https://api.lk666.ai`。保存后启用该供应商，并重启正在运行的会话。

## Codex（OpenAI 兼容）

| 字段 | 值 |
| --- | --- |
| Base URL | `https://api.vv666.ai/v1` |
| API Key | `sk-xxxx`（替换为你自己的 Key） |
| 模型 | `/v1/models` 中可用的模型 ID |

备用线路：`https://api.lk666.ai/v1`。

## Gemini 兼容

| 字段 | 值 |
| --- | --- |
| Base URL | `https://api.vv666.ai`（bare host，不要带 `/v1`） |
| API Key | `sk-xxxx`（替换为你自己的 Key） |
| 模型 | 控制台确认可用的模型 ID |

## 安全与排错

- 不要导出或分享包含真实密钥的 CC Switch 配置；分享前删除 Key 字段。
- **401**：检查 Key 是否完整、是否被禁用，以及启用的是不是刚保存的供应商。
- **404**：多半是 Base URL 的 `/v1` 重复或缺失——Anthropic/Gemini 用 bare host，OpenAI 用带 `/v1`。
- **切换后仍走旧配置**：关闭并重新打开终端/工具，检查环境变量是否覆盖了工具配置。
- 更多见 [FAQ](faq.md)。
