# XZSX AI — 200+ AI Models, One API Key, One Balance

**Access 200+ AI models through one API key and one balance — chat, image, video and audio models from OpenAI, Google, Anthropic, ByteDance, Alibaba, DeepSeek, xAI and more, without opening a separate account, balance and integration for every vendor.**

> ✅ **Verified 200+:** the live [model catalog](https://xzsx.vv666.ai/api/pricing) showed **220 enabled models** on 2026-12-25 — 87 chat, 27 image, 93 video and 13 audio. Counts change as models are added or retired; the catalog is the source of truth.

## 🚀 Get started / 注册入口

| | |
|---|---|
| **Register & start (free)** | **[👉 https://xzsx.vv666.ai](https://xzsx.vv666.ai/?utm_source=github&utm_medium=readme&utm_campaign=four_jobs_20261227)** — register once, top up one balance, create one API key |
| **Model catalog & prices** | **[👉 https://xzsx.vv666.ai/api/pricing](https://xzsx.vv666.ai/api/pricing?utm_source=github&utm_medium=readme&utm_campaign=four_jobs_20261227)** — browse all 220 models, brands, categories and prices before you spend anything |
| **API base URL** | `https://api.vv666.ai/v1` |

Registration is free. Small top-ups are supported, and usage is deducted from your unified balance per request — across chat, image, video and audio models alike. Pay as you go; no separate subscription per vendor.

## 📚 Model catalog by category

| Category | Enabled models | Examples |
|---|---:|---|
| 💬 Chat / text | 87 | GPT-5.6, Claude Opus 5, Gemini 3.8 Flash, DeepSeek V4 Flash, Grok 4.6, Qwen3.8 Max, GLM-5.3, Kimi K3 |
| 🖼️ Image | 27 | GPT Image 2, Gemini 3.1 Flash Image, Seedream 5.0, Qwen Image 3.0, Wan2.7 Image |
| 🎬 Video | 93 | Seedance 2.0, Kling 3.0, Veo 3.1, HappyHorse 1.1, Wan2.7, MiniMax H3 |
| 🔊 Audio | 13 | Speech and audio models — see the catalog for the current list |
| **Total** | **220** | |

## 🏷️ Model catalog by brand

Enabled models per brand in the live catalog (2026-12-25):

| Brand | Models | Brand | Models |
|---|---:|---|---:|
| OpenAI | 42 | Moonshot AI | 6 |
| Google | 30 | Zhipu AI | 6 |
| ByteDance | 28 | xAI | 5 |
| Alibaba | 23 | MiniMax | 5 |
| Anthropic | 17 | Kuaishou | 3 |
| Tencent | 14 | Black Forest Labs | 3 |
| DeepSeek | 14 | Baidu | 2 |
| HappyHorse | 9 | Xiaomi / StepFun / Xinghe / Midjourney / Sand AI | 1 each |
| SenseTime | 7 | Uncategorized | 1 |

## 💰 Prices

Prices are listed per model in the [model catalog](https://xzsx.vv666.ai/api/pricing) — filter by brand, category, protocol or billing type, and sort by price. Billing types include per-token, per-request, per-second, per-image and per-minute pricing, depending on the model.

Examples from the catalog on 2026-12-25 (input / output, per 1M tokens, as displayed in the catalog):

| Model | Input | Output |
|---|---:|---:|
| deepseek-v4-flash | 0.966 | 4.83 |
| gemini-3.8-flash | 1.035 | 5.175 |
| gpt-5.6-sol | 5.175 | 31.05 |
| claude-opus-5 | 6.21 | 31.05 |

Prices and availability change over time — always check the catalog for the current price before integrating.

## ⚡ Quick start

The API is OpenAI-compatible. Point your existing OpenAI client at the base URL, use your XZSX API key, and pick a model by ID:

```bash
curl https://api.vv666.ai/v1/chat/completions \
  -H "Authorization: Bearer YOUR_XZSX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "YOUR_MODEL_ID",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

Copy exact model IDs from the [model catalog](https://xzsx.vv666.ai/api/pricing). Image, video and audio models are available through the same account and balance; see the catalog and the platform documentation for each model's protocol (OpenAI-compatible, Anthropic-compatible, Gemini-compatible and others are supported) and billing type.

## Why XZSX AI

- **One API key, one balance** — instead of a separate account, balance and integration for every vendor and every step of a workflow.
- **200+ models in one catalog** — chat, image, video and audio, from frontier labs and Chinese model providers alike.
- **Transparent per-model pricing** — every model's price, brand, category and billing type is public in the catalog before you register or top up.
- **Built for real workflows** — already in use by multiple companies, individual creators and small teams; mix models in one pipeline (e.g. chat → image → video → voice) on a single balance.

## Links

- **Register / website:** https://xzsx.vv666.ai
- **Model catalog & prices:** https://xzsx.vv666.ai/api/pricing
- **API base URL:** `https://api.vv666.ai/v1`

## 🎬 Demo: AI Manju (Animated Comic Drama) — English Video

Watch a short English-language AI manju demo made with video models available through XZSX AI

▶️ [Watch / download the manju English demo video](assets/manju-english-final.mp4)


## Case Study: From One Product Photo to a Cinematic Ad

> **Disclosure:** This case is published by the XZSX AI operator team. It documents our own example (`1076`, an insulated tumbler / thermos cup video) and links to our service; it is not an independent review.

▶️ [Watch the finished vertical ad on YouTube Shorts](https://youtube.com/shorts/0iI7BQmaDus) — “Hot Coffee, Cold Commute? This Insulated Tumbler Keeps Up”.

The idea is simple: start from one clear product photo, keep the product recognizable in every scene, and build a short cinematic story around a real use moment — here, hot coffee on a cold commute. A reusable workflow is:

1. **Lock the product identity first.** Use a clean hero photo and write down the non-negotiables: silhouette, lid, color, logo placement and proportions. Check every generated frame against that list.
2. **Storyboard before generating.** Plan a hook, one or two use scenes, a close-up detail shot and an end card. Vertical 9:16 framing leaves room for captions and platform UI.
3. **Generate scenes, then edit.** Create image/video variations through one API key and one balance, select the takes that preserve the product, and assemble them with captions and sound in your editor.
4. **Review claims like an advertiser.** Do not state temperature-retention hours, leak-proof performance, materials or prices unless the product specification supports them. This chapter makes no claim about generation time, cost, model used or conversion results.

<table><thead><tr><th>Stage</th><th>Input material</th><th>Tool</th><th>Output material</th></tr></thead><tbody><tr><td>1. Lock the product identity</td><td>One product photo + brand colors</td><td>Image model (gpt-image-2)</td><td>Consistent lifestyle hero still</td></tr><tr><td>2. Storyboard the story</td><td>Product brief + target audience</td><td>Chat model</td><td>Shot list + ad script</td></tr><tr><td>3. Generate motion and voice</td><td>Hero still + script</td><td>Image-to-video (veo-3-1) + speech (speech-2-8-hd)</td><td>Product clip + voiceover track</td></tr><tr><td>4. Review claims</td><td>Clip + voiceover + product claims</td><td>Human review + captions/cover</td><td><a href="https://youtube.com/shorts/0iI7BQmaDus">Published YouTube Short</a></td></tr></tbody></table> Browse current chat, image, video and audio models in the [XZSX AI catalog](https://xzsx.vv666.ai/api/pricing?utm_source=github&utm_medium=readme&utm_campaign=four_jobs_20261227), or start at [xzsx.vv666.ai](https://xzsx.vv666.ai/?utm_source=github&utm_medium=readme&utm_campaign=four_jobs_20261227).

## Case Study: Dify + LiteLLM Real Integration Test

> Disclosure: This is the operator's own test, not an independent evaluation.（运营方自有测试，非独立评测。）

- Platform: Dify Cloud, using the official LiteLLM plugin, version 0.0.4
- Proxy URL: `https://api.vv666.ai/v1`
- Model: `gpt-5.5`
- Prompt: "In one sentence, explain what LiteLLM does in Dify."
- Full answer: "LiteLLM in Dify acts as a unified proxy that lets Dify access many different LLM providers through a single OpenAI-compatible API."
- Recorded usage: the first batch comprised 4 charges totaling ⚡0.0135; including the recorded run, the cumulative total was 6 charges totaling ⚡0.033.

This test does not claim complete streaming support, compatibility with all models, or high-concurrency performance.（不宣称完整流式、全部模型兼容或高并发。）

**200+ AI models. One API key. One balance. Pay as you go.** [Try XZSX AI](https://xzsx.vv666.ai/?utm_source=github&utm_medium=readme&utm_campaign=dify_litellm_20261228)
