# 在 Cherry Studio 中使用 XZSX AI

Cherry Studio 可添加 OpenAI 兼容或 Anthropic 兼容的自定义供应商。界面字段随版本变化，本文给出 XZSX AI 侧需要填入的值，请同时参考 Cherry Studio 当前版本文档。

- 官网/控制台：https://xzsx.vv666.ai
- 主 API：https://api.vv666.ai
- 备用 API：https://api.lk666.ai

## 准备

1. 在 https://xzsx.vv666.ai 控制台创建 API Key，并确认可用模型、分组与余额。
2. 模型 ID 以控制台和 `GET https://api.vv666.ai/v1/models` 返回为准，不要照抄占位符。

## 方式一：OpenAI 兼容供应商

| 字段 | 值 |
| --- | --- |
| 名称 | `XZSX AI`（可自定义） |
| API 地址 / Base URL | `https://api.vv666.ai/v1` |
| API Key | `sk-xxxx`（替换为你自己的 Key，仅保存在本地） |
| 模型 | 添加 `/v1/models` 中可用的模型 ID |

备用线路把 Base URL 换为 `https://api.lk666.ai/v1`。

## 方式二：Anthropic 兼容供应商

| 字段 | 值 |
| --- | --- |
| 名称 | `XZSX AI (Anthropic)`（可自定义） |
| API 地址 / Base URL | `https://api.vv666.ai`（bare host，不要带 `/v1`） |
| API Key | `sk-xxxx`（替换为你自己的 Key） |
| 模型 | 添加控制台确认可用的模型 ID |

保存后用 Cherry Studio 的连接/模型检查功能验证；若提供“获取模型列表”，应能从 `/v1/models` 拉取。随后新建对话发送一条短消息测试。

## 注意

- OpenAI 方式少写 `/v1`、或 Anthropic 方式多写 `/v1`，都会导致路径错误（如 `/v1/v1/...`）。
- 不要分享包含真实 Key 的 Cherry Studio 备份/配置文件；导出前先删除或打码 Key。
- **401**：Key 错误或已禁用；**模型不可用**：查控制台分组与余额。更多见 [FAQ](faq.md)。
