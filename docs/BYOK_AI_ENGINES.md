# BYOK AI engines

CERCALO is free and open source, so the host does not pay for users' AI tokens. Each user connects their own engine.

## Options

- **OpenRouter:** personal account/key, many models, possible free models with limits.
- **OpenAI-compatible endpoint:** base URL, model and personal key from the user's provider.
- **Ollama / LM Studio:** local model, no token cost, maximum privacy.
- **Demo:** no key, invented data, only to try the mockup.

## Key handling

- Keys stay in the user's browser or self-hosted install.
- Never commit keys to GitHub or paste them into issues.
- Set provider spending caps and rotate keys if exposed.
- The mockup in this repository does not request, save or send real keys.

## Model tasks

Intent extraction, variant/translation generation, listing matching, deduplication support, risk notes, seller message drafting and document generation. Deterministic code should handle money, currency conversion, sorting and deduplication keys where possible; the model explains and interprets.
