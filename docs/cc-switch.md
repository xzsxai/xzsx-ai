# 在 CC Switch 中使用 XZSX AI

CC Switch 用于在多个 Claude Code / Codex 等工具的供应商配置之间切换。本文只说明 XZSX AI 侧需要填入的值；CC Switch 界面字段名称随版本变化，请以其当前版本文档为准。

## 准备

1. 在 https://xzsxai.com 控制台创建 API Key，并确认模型权限与余额。
2. 先按 [Claude Code 教程](claude-code.md) 用 curl 验证端点，再导入切换工具，便于区分是密钥、路径还是工具配置问题。

## 新增供应商（Claude / Anthropic 兼容）

| 字段 | 值 |
| --- | --- |
| 名称 | `XZSX AI`（可自定义） |
| Base URL | `https://xzsxai.com` |
| API Key / Auth Token | `sk-xxxx`（替换为你自己的 Key，仅保存在本地） |
| 模型 | 控制台 / `GET https://xzsxai.com/v1/models` 中可用的模型 ID |

说明：Anthropic 兼容端点为 `POST https://xzsxai.com/v1/messages`。若 CC Switch 会自动追加 `/v1/messages`，Base URL 不要再带 `/v1`；若它要求完整端点，则填完整地址。保存后启用该供应商，并重启正在运行的 Claude Code 会话使配置生效。

## 新增供应商（OpenAI 兼容，如 Codex 类工具）

| 字段 | 值 |
| --- | --- |
| Base URL | `https://xzsxai.com/v1` |
| API Key | `sk-xxxx`（替换为你自己的 Key） |
| 模型 | 控制台中可用的模型 ID，例如示例中的 `gpt-5.5`（以实际权限为准） |

## 安全与排错

- 不要导出或分享包含真实密钥的 CC Switch 配置文件；分享前删除 Key 字段。
- **401**：检查 Key 是否完整、是否被禁用，以及启用的是不是刚保存的供应商。
- **404**：多半是 Base URL 的 `/v1` 重复或缺失。
- **切换后仍走旧配置**：关闭并重新打开终端/工具，检查环境变量是否覆盖了工具配置。
- 更多见 [FAQ](faq.md)。
