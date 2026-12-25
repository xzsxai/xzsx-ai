# XZSX AI 常见问题（FAQ）

## Base URL 应该填什么？

- OpenAI 兼容工具（Chat、图片、音频、`/models`）：`https://xzsxai.com/v1`
- Anthropic 兼容工具（如 Claude Code，若工具自动追加 `/v1/messages`）：`https://xzsxai.com`
- Anthropic 完整端点：`POST https://xzsxai.com/v1/messages`

路径里出现 `/v1/v1/` 通常说明 Base URL 多写了一次 `/v1`。

## 如何获取 API Key 和可用模型？

在 https://xzsxai.com 控制台创建 API Key。用该 Key 请求 `GET https://xzsxai.com/v1/models`（请求头 `Authorization: Bearer sk-xxxx`，把 `sk-xxxx` 换成自己的 Key）可查看当前可用模型；计费与权限以控制台为准。

## 401 / 403 是什么原因？

常见原因：Key 复制不完整、已禁用或过期、环境变量未在当前终端/进程生效、余额或分组权限不足。先用 [curl 示例](../examples/curl.sh) 在终端验证，再检查工具里的配置是否覆盖了环境变量。

## 404 或模型不存在？

先检查 Base URL 的 `/v1` 是否重复/缺失，再核对模型 ID 是否与 `/v1/models` 返回完全一致。示例中的模型名仅为示例，不保证每个账号都有权限。

## 429 或请求太慢？

可能是并发/速率限制、上游繁忙或余额相关限制。降低并发、稍后重试，并到控制台查看用量与限制说明；不要通过公开分享 Key 来“分担”请求。

## 密钥应该怎么保管？

- 只通过环境变量或本地密钥管理工具注入，不要写进代码、前端页面、截图或 Git 仓库。
- 仓库和示例中只能出现 `sk-xxxx` 这类占位符。
- 一旦泄露，立即在控制台禁用/轮换旧 Key，并检查用量记录。
- 提交前检查 `.env`、配置文件和工具备份中是否混入真实 Key。

## 工具教程

- [Claude Code](claude-code.md)
- [CC Switch](cc-switch.md)
- [LiteLLM](litellm.md)
- [Cherry Studio](cherry-studio.md)
- 示例代码：[curl](../examples/curl.sh)、[Python](../examples/python_chat.py)、[JavaScript](../examples/javascript_chat.mjs)
