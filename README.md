# XZSX AI — One API for Chat, Image, Video and Audio Models

**One account. One unified balance. Many models — GPT, Claude, Gemini and more — for text, image, video and audio, through one API.**

XZSX AI is a commercially operating AI model aggregation and creation platform, already in use by multiple companies as well as individual creators and small teams. Instead of opening a separate account, balance and integration for every vendor and every step of a workflow, you register once, top up one balance, create one API key, and select models by ID.

Registration is free, and you can browse the model catalog before you spend anything. When you are ready, top up flexibly — small top-ups are supported — and pay as you go: usage is deducted from your unified balance per request, across chat, image, video and audio models alike.

- **Website:** https://xzsx.vv666.ai
- **API base URL:** `https://api.vv666.ai`
- **Backup API base URL:** `https://api.lk666.ai`
- **Model catalog & prices:** https://xzsx.vv666.ai/api/pricing
- **API documentation:** https://xzsx.vv666.ai/apidoc
- **WhatsApp:** +852 9490 3516
- **Telegram:** [@xzsxai](https://t.me/xzsxai)

## Why one API?

- **One account, one unified balance, many models.** GPT, Claude, Gemini, Grok, DeepSeek, Qwen, GLM, Kimi and other families sit behind the same key and the same balance — no switching tools, accounts or payment methods between steps.
- **Text, image, video and audio in one workflow.** Draft a script with a chat model, generate a keyframe image, animate it with a video model, and add generated music — four steps, one platform, one balance you can actually audit.
- **Flexible top-up, pay as you go.** Start small, top up as needed, and pay per request at the per-model, per-route price shown in the live catalog. No need to maintain a separate subscription for every tool in the chain.
- **Multiple protocol formats.** OpenAI-compatible, Anthropic-compatible and Gemini-compatible endpoints, plus media generation and a self-describing Skills endpoint — so existing SDKs and clients (Claude Code, LiteLLM, Cherry Studio, CC Switch, Dify and others) can point at one base host.
- **Multi-route routing per key.** Where a model is served by more than one route, per-key routing strategies — custom, balanced, price-first, speed-first and success-rate-first — let you choose the trade-off that fits the job instead of accepting a single fixed path.
- **Free to register and browse.** Create an account at https://xzsx.vv666.ai, explore the model plaza and documentation first, and only top up when you have picked the models you want to call.

## Models

The model plaza lists **220 enabled models** — 88 chat, 27 image, 92 video and 13 audio — including families such as GPT, Claude and Gemini. The catalog evolves and individual models may be under maintenance, so always copy the exact model ID from the live list instead of hard-coding an ID from an example:

```bash
curl https://api.vv666.ai/v1/models \
  -H "Authorization: Bearer sk-xxxx"
```

Replace the placeholder `sk-xxxx` with your own key. Live catalog and per-route prices: https://xzsx.vv666.ai/api/pricing

## Protocols and routing

| # | Protocol | Endpoint(s) | Typical clients |
|---|---|---|---|
| 1 | OpenAI-compatible | `/v1/chat/completions`, `/v1/responses`, `/v1/models` | OpenAI SDKs, most chat clients |
| 2 | Anthropic-compatible | `/v1/messages` | Claude Code, Anthropic SDKs |
| 3 | Gemini-compatible | `/v1beta/models/{model}:generateContent` | Gemini-format clients |
| 4 | Media generation | `/v1/images/generations`, `/v1/images/edits` (selected models), `/v1/media/generate` + `/v1/media/status` (async polling) | Image / video / audio generation |
| 5 | Skills (self-describing) | `/v1/skills` | Agents that discover capabilities at runtime |

Per-key routing strategies: custom, balanced, price-first, speed-first and success-rate-first. Prices differ by model **and by route**; the price that applies is the one for the route your key actually uses — check the live catalog before budgeting.

### Which base URL form should I use?

This is the most common integration mistake, so check it first:

- **OpenAI-compatible clients** usually need the `/v1` suffix: `https://api.vv666.ai/v1`
- **Anthropic-format clients** (including Claude Code) usually need the bare host, because the client appends `/v1/messages` itself: `https://api.vv666.ai`
- **Gemini-format clients** use the bare host and append `/v1beta/...`: `https://api.vv666.ai`

If a client returns 404, try the other form before changing anything else. If the primary host is unreachable, the documented backup host is `https://api.lk666.ai` with the same path layout and the same suffix rules.

## Quick start

1. Register for free at https://xzsx.vv666.ai and browse the model catalog.
2. Top up your unified balance (small top-ups supported) and open the API console to create an API key (keys look like `sk-...`).
3. Put the key in an environment variable — do not paste it into source code:

   ```bash
   export XZSX_API_KEY="sk-xxxx"   # replace sk-xxxx with your own key
   export XZSX_MODEL="<model-id-from-/v1/models>"
   ```

4. Run one of the examples in [`examples/`](examples/), starting with a small request, and confirm the charge in the console.

### cURL

```bash
curl https://api.vv666.ai/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "<model-id-from-/v1/models>",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

Full script: [`examples/curl.sh`](examples/curl.sh)

### Python

No third-party packages required (standard library only):

```bash
XZSX_API_KEY="sk-xxxx" XZSX_MODEL="<model-id>" python3 examples/python_chat.py
```

Full script: [`examples/python_chat.py`](examples/python_chat.py)

### JavaScript (Node.js 18+)

No third-party packages required (built-in `fetch`):

```bash
XZSX_API_KEY="sk-xxxx" XZSX_MODEL="<model-id>" node examples/javascript_chat.mjs
```

Full script: [`examples/javascript_chat.mjs`](examples/javascript_chat.mjs)

## Integration guides

- [Claude Code](docs/claude-code.md) — Anthropic-compatible endpoint via environment variables
- [CC Switch](docs/cc-switch.md) — add XZSX AI as a custom provider
- [LiteLLM](docs/litellm.md) — route through LiteLLM's OpenAI-compatible provider
- [Cherry Studio](docs/cherry-studio.md) — custom provider in the desktop client
- [FAQ & troubleshooting](docs/faq.md) — 401 / 404 / model-not-found, balance, async media jobs

Official documentation: https://xzsx.vv666.ai/apidoc · Model catalog & prices: https://xzsx.vv666.ai/api/pricing

## Pricing and billing

- Flexible top-up with one unified balance; usage is charged per request, pay as you go.
- Per-model, per-route prices and route success rates are published in the model plaza: https://xzsx.vv666.ai/api/pricing
- The value of a unified balance is the whole workflow — script, image, video and audio on one account — not any single model's unit price. This repository makes no "cheapest" claims; compare complete workflows at the same specification, and check the live catalog before budgeting.
- Failed-request charging, balance validity and refund rules are governed by the platform's published rules on https://xzsx.vv666.ai — confirm them there before bulk generation.

## Documentation and verification status

The capabilities, endpoints, protocol formats and routing strategies described in this repository are those documented in the official XZSX AI documentation (https://xzsx.vv666.ai/apidoc) and model plaza (https://xzsx.vv666.ai/api/pricing), which are the authoritative source if anything here disagrees with them. This repository's guides and examples are maintained as integration starting points based on that official documentation; they have not all been independently re-tested end-to-end by this repository's maintainers against every client, model and protocol combination, and this README does not claim otherwise. Availability of a specific model on a specific protocol, and feature behaviour such as streaming, tool calling and multimodal input, can vary by model and route — so start with one small, low-cost request, inspect the raw response and the console charge, and only then scale up. If you find a discrepancy, please report it (with keys redacted as `sk-xxxx`) via the contact channels below or a repository issue.

## Repository structure

```text
.
├── README.md              # This file: overview, quick start, protocol table
├── PUBLISH-CHECKLIST.md   # Maintainer checklist: repo description, topics, pre-publish gates
├── STRUCTURE.md           # File-by-file map of this repository
├── SECURITY.md            # Private reporting route and API-key safety
├── LICENSE                # License for this repository's docs and examples (see below)
├── .gitignore             # Keeps keys and local files out of Git
├── examples/
│   ├── curl.sh            # cURL: list models + chat; Anthropic/Gemini/Skills variants
│   ├── python_chat.py     # Python standard-library chat example (no packages needed)
│   └── javascript_chat.mjs# Node.js 18+ fetch chat example (no packages needed)
└── docs/
    ├── claude-code.md     # Claude Code via Anthropic-compatible endpoint
    ├── cc-switch.md       # CC Switch custom provider (Claude Code / Codex / Gemini CLI)
    ├── litellm.md         # LiteLLM Python SDK + proxy configuration
    ├── cherry-studio.md   # Cherry Studio custom provider (OpenAI / Anthropic format)
    └── faq.md             # FAQ and troubleshooting
```

## Security

- Never commit a real API key. Use environment variables; `.env` files are covered by [`.gitignore`](.gitignore). Every example here uses the placeholder `sk-xxxx`.
- If a key leaks, revoke/rotate it in the API console immediately.
- Report security issues privately — see [SECURITY.md](SECURITY.md). Do not open a public issue containing a key.

## Contact

- **Website:** https://xzsx.vv666.ai
- **WhatsApp:** +852 9490 3516
- **Telegram:** [@xzsxai](https://t.me/xzsxai)
- **API documentation:** https://xzsx.vv666.ai/apidoc
- **Model catalog & prices:** https://xzsx.vv666.ai/api/pricing

When contacting support about a request, include the timestamp, model ID, endpoint and redacted error — never your API key.

## License

See [LICENSE](LICENSE). The recommended license for this repository's example code and documentation is **MIT** (permissive, encourages adoption; Apache-2.0 is the alternative if an explicit patent grant is preferred, and CC BY 4.0 can cover documentation). The XZSX AI name, logo and the platform itself are not covered by this repository's license. Until the owner confirms the final license text in [LICENSE](LICENSE), no license grant should be assumed beyond what that file states.

## Disclaimer

XZSX AI is an aggregation platform; underlying models are provided by their respective vendors. Third-party names (OpenAI, Anthropic, Claude, Gemini, LiteLLM, Cherry Studio, CC Switch, Dify, etc.) belong to their owners and are used here only to describe compatibility formats and integration targets. Model availability, prices and platform rules are as published on https://xzsx.vv666.ai and may change.
