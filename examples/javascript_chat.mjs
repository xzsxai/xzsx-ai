// XZSX AI — JavaScript 示例（OpenAI 兼容接口，Node.js 18+，无需额外依赖）
// 官网/控制台：https://xzsx.vv666.ai  主 API：https://api.vv666.ai  备用 API：https://api.lk666.ai
// 运行前设置环境变量（不要把真实密钥写进代码或前端页面）：
//   export XZSX_API_KEY="sk-xxxx"  # 替换为控制台创建的 Key
//   export XZSX_MODEL="<model-id-from-/v1/models>"
//   node examples/javascript_chat.mjs

const apiKey = process.env.XZSX_API_KEY;
const model = process.env.XZSX_MODEL;
if (!apiKey || !model) {
  console.error("请先设置 XZSX_API_KEY 与 XZSX_MODEL（先从 /v1/models 查看可用模型）");
  process.exit(1);
}
const baseUrl = (process.env.XZSX_BASE_URL ?? "https://api.vv666.ai/v1").replace(/\/$/, "");

const response = await fetch(`${baseUrl}/chat/completions`, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model,
    messages: [
      { role: "system", content: "You are a helpful assistant." },
      { role: "user", content: "用一句话介绍 XZSX AI。" },
    ],
  }),
});

if (!response.ok) {
  console.error(`请求失败：${response.status}`, await response.text());
  process.exit(1);
}
const data = await response.json();
console.log(data.choices?.[0]?.message?.content ?? data);
