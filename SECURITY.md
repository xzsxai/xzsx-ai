# Security Policy

## Reporting a vulnerability

Please report security issues **privately** through an official channel — do not open a public GitHub issue for a vulnerability, an exposed key, or anything containing credentials or personal data:

- Website: https://xzsx.vv666.ai
- WhatsApp: +852 9490 3516
- Telegram: [@xzsxai](https://t.me/xzsxai)

Include: what you found, steps to reproduce, affected endpoint/model if relevant, and the time you observed it.

**Never include a real API key** (`sk-...`), password, token, or session cookie in a report, issue, pull request, screenshot, or log excerpt. Redact keys as `sk-xxxx`.

## API key safety (for users of the examples)

- Keys look like `sk-...`. Every example in this repository uses the placeholder `sk-xxxx`; replace it locally, never in a commit.
- Store keys in environment variables (e.g. `XZSX_API_KEY`) or a secrets manager — not in source code, notebooks, screenshots, or chat logs.
- `.env` files and common secret files are covered by [`.gitignore`](.gitignore), but `.gitignore` is a safety net, not a guarantee: check `git status` before every commit.
- Never ship a key in browser-side JavaScript or a mobile app; call the API from your own server.
- Use separate keys per project/environment where the console allows it, and set spending/rate limits if available in the API console.
- If a key leaks or you suspect misuse: revoke/rotate it in the API console at https://xzsx.vv666.ai immediately, review recent usage, then issue a new key.

## Scope

This policy covers this repository's documentation and examples, and — for reporting purposes — the platform endpoints they describe (`api.vv666.ai`, backup `api.lk666.ai`). Underlying model vendors' infrastructure is out of scope; report issues there to the respective vendor.

Please do not test against other users' accounts or keys, do not attempt to access data that is not yours, and do not degrade the service for others while researching.

## Supported versions

This repository is documentation and examples; only the latest published version is supported.
