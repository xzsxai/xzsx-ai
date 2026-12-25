// XZSX AI — JavaScript 示例（OpenAI 兼容接口，Node.js 18+，无需额外依赖）
// 运行前设置环境变量（不要把真实密钥写进代码或前端页面）：
//   export XZSX_API_KEY="sk-xxxx"  # 替换为控制台创建的 Key
//   node examples/javascript_chat.mjs

const apiKey = process.env.XZSX_API_KEY;
if (!apiKey) {
  console.error("请先设置环境变量 XZSX_API_KEY");
  process.exit(1);
}
const baseUrl = process.env.XZSX_BASE_URL ?? "https://xzsxai.com/v1";
const model = process.env.XZSX_MODEL ?? "gpt-5.5";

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

// 使用 OpenAI SDK 时：npm install openai
// import OpenAI from "openai";
// const client = new OpenAI({ apiKey, baseURL: baseUrl });
// const res = await client.chat.completions.create({ model, messages: [...] });
