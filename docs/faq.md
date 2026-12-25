# XZSX AI 常见问题（FAQ）

- 官网/控制台：https://xzsx.vv666.ai
- 主 API：https://api.vv666.ai
- 备用 API：https://api.lk666.ai

## Base URL 应该填什么？

| 协议/工具 | Base URL |
| --- | --- |
| OpenAI 兼容（Chat、`/models` 等） | `https://api.vv666.ai/v1` |
| Anthropic 兼容（如 Claude Code） | `https://api.vv666.ai`（bare host，工具自动追加 `/v1/messages`） |
| Gemini 兼容 | `https://api.vv666.ai`（bare host） |

备用线路把 `api.vv666.ai` 换为 `api.lk666.ai`，`/v1` 规则不变。路径里出现 `/v1/v1/` 通常说明 Base URL 多写了一次 `/v1`。

## 如何获取 API Key 和可用模型？

在 https://xzsx.vv666.ai 控制台创建 API Key。用该 Key 请求 `GET https://api.vv666.ai/v1/models`（请求头 `Authorization: Bearer sk-xxxx`，把 `sk-xxxx` 换成自己的 Key）可查看当前可用模型；计费与权限以控制台为准。示例中的 `<model-id-from-/v1/models>` 必须替换为实际模型 ID。

## 401 / 403 是什么原因？

常见原因：Key 复制不完整、已禁用或过期、环境变量未在当前终端/进程生效、余额或分组权限不足。先用 [curl 示例](../examples/curl.sh) 在终端验证，再检查工具配置是否覆盖了环境变量。

## 404 或模型不存在？

先检查 Base URL 的 `/v1` 是否重复/缺失（见上表），再核对模型 ID 是否与 `/v1/models` 返回完全一致。

## 图片/视频/音频等媒体任务为什么没有立即返回结果？

媒体类接口通常是异步任务：先创建任务拿到任务标识，再按控制台文档轮询任务状态/结果，直到完成或失败。不要把同步聊天请求直接改成媒体请求；创建与轮询的端点、参数和间隔以控制台当前文档为准，并为轮询设置超时与退避，避免高频请求触发限流。

## 429 或请求太慢？

可能是并发/速率限制、上游繁忙或余额相关限制。降低并发、稍后重试，并到控制台查看用量与限制说明；可尝试备用线路 `https://api.lk666.ai`。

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
