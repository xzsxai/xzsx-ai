# 在 Cherry Studio 中使用 XZSX AI

Cherry Studio 支持添加 OpenAI 兼容的自定义供应商。界面字段随版本变化，本文给出 XZSX AI 侧需要填入的值，请同时参考 Cherry Studio 当前版本文档。

## 准备

1. 在 https://xzsxai.com 控制台创建 API Key，并确认可用模型、分组与余额。
2. 模型 ID 以控制台和 `GET https://xzsxai.com/v1/models` 返回为准，不要只照抄示例名称。

## 添加供应商

在 Cherry Studio 的模型/供应商设置中新增一个 OpenAI 兼容供应商：

| 字段 | 值 |
| --- | --- |
| 名称 | `XZSX AI`（可自定义） |
| API 地址 / Base URL | `https://xzsxai.com/v1` |
| API Key | `sk-xxxx`（替换为你自己的 Key，仅保存在本地） |
| 模型 | 添加控制台中可用的模型 ID，例如 `gpt-5.5`、`claude-opus-4-8`（以实际权限为准） |

保存后使用 Cherry Studio 的连接/模型检查功能验证；若它提供“获取模型列表”，应能从 `/v1/models` 拉取。随后新建对话并选择刚添加的模型发送一条短消息测试。

## 注意

- 若提示路径错误，检查 Base URL 是否误填为 `https://xzsxai.com`（少 `/v1`）或 `https://xzsxai.com/v1/v1`（重复）。
- Anthropic 兼容工具请看 [Claude Code 教程](claude-code.md)，不要把两种 Base URL 混用。
- 不要分享包含真实 Key 的 Cherry Studio 备份/配置文件；导出前先删除或打码 Key。
- **401**：Key 错误或已禁用；**模型不可用**：查控制台分组与余额。更多见 [FAQ](faq.md)。
