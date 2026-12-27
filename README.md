# CERCALO

**Tell us what you are looking for. We search for it all over the world.**

[Live demo](https://fedebose89.github.io/cercalo/) · [Leggi in italiano](README.it.md) · [Product spec](docs/PRODUCT_SPEC.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

![CERCALO mockup: connect your own AI engine with BYOK](docs/assets/01-connect-ai-engine.png)

*Step 1: connect your own AI engine — OpenRouter, an OpenAI-compatible endpoint, a local Ollama/LM Studio model, or a no-key demo. The project does not pay for your tokens and your key never touches a project server.*

> **Honest status:** this repository currently contains a **clickable mockup with clearly labelled demo data**, open prompts, connector contracts, examples and documentation. It does **not** yet search real sales portals. Listings, prices, shipping and duties in the demo are invented. Real connectors must use APIs, feeds or agreements with each platform — no aggressive scraping. Contact and purchase happen on the original portal, under its protections.

## The problem

Finding a specific used book, tool, spare part or collectible often means repeating the same search on many portals, in several languages, with different spellings and incomplete seller descriptions. The cheapest listing may become expensive after shipping and duties. If nobody is selling it today, you have to remember to search again tomorrow.

## The idea

CERCALO starts from the seeker, not from the seller:

1. **Connect your AI engine (BYOK).** OpenRouter, your OpenAI-compatible endpoint, a local model, or demo mode.
2. **Describe or photograph what you seek.** A sentence is enough: object, edition/model, condition, budget and destination.
3. **Watch the AI work.** It interprets variants, generates translations and synonyms, queries portal connectors, deduplicates listings, translates them and estimates total landed cost.
4. **Compare worldwide results.** Item price, shipping, estimated duties/fees, total, delivery time, compatibility score and risks — explained, not hidden.
5. **Keep the hunt active.** Save the search and get alerted when a compatible listing appears. Publish a public “Wanted…” request so someone who owns the item, but has not listed it, can respond.

![CERCALO request step with a rare book example](docs/assets/02-search-request.png)

*Step 2: describe the object in plain language; the mockup also simulates attaching a photo.*

![The AI visibly working: translations, portals, deduplication and landed cost](docs/assets/03-ai-at-work-results.png)

*Step 3: the simulated AI work is visible in the middle and completes with eight demo results ready to compare by total cost.*

![CERCALO on mobile with active hunt and alerts](docs/assets/04-mobile-hunt.png)

*The mockup is responsive and includes an active hunt, simulated alerts and a public wanted request.*

## Why BYOK?

CERCALO is **free and open source**. Whoever hosts it should not pay for everyone else's AI tokens, so each user brings their own engine:

| Option | Cost | Notes |
| --- | --- | --- |
| OpenRouter | Your credits or available free models | Easiest start, many models |
| OpenAI-compatible endpoint | Your provider pricing | Base URL + model + personal key |
| Ollama / LM Studio | No token cost | Local model, maximum privacy |
| Demo mode | Free, no key | Invented data only |

Your key stays **in your browser or self-hosted install**. Set a spending cap on the key. Details: [docs/BYOK_AI_ENGINES.md](docs/BYOK_AI_ENGINES.md).

## Try the mockup

```bash
git clone https://github.com/Fedebose89/cercalo.git
cd cercalo
python3 -m http.server 8080 --directory mockup
# visit http://localhost:8080
# or: docker compose up
```

Try the rare book, used tool and spare-part examples. Every listing and price is labelled demo.

## Planned architecture

```text
Browser / self-hosted app
  ├─ Request intake: text, photo, budget, condition, destination
  ├─ Your AI engine (BYOK): intent, variants, translations, matching, risk notes
  ├─ Portal connectors: official APIs, feeds or platform agreements only
  ├─ Normalisation: currency, condition, seller, delivery, deduplication
  ├─ Landed cost: price + shipping + estimated duties/fees
  └─ Active hunt: saved search, alerts, public wanted request, documents
```

No invented listings in the real version: every result must link to its original portal and keep source and retrieval time. No automatic purchase and no automatic message without user review.

## Privacy and safety

Searches can reveal collections, addresses and budgets. The design keeps keys on the user's device, minimises personal data sent to cloud models, supports fully local models, lets users delete hunts, and keeps payment on the original portal. Read [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## Roadmap

- **Now:** clickable mockup, demo data, open prompts, connector contract, examples, docs.
- **MVP:** BYOK calls from the browser, first legal portal connectors, saved hunts and alerts.
- **Next:** more countries/languages, photo identification, public wanted requests with protected contact, self-host image, translations.

Details: [docs/ROADMAP.md](docs/ROADMAP.md).

## Contributing

Anyone may download, use, modify and redistribute CERCALO under the [MIT License](LICENSE). Contributions are welcome: connectors built on official APIs/feeds, translations, prompts, documentation, design and testing.

Start with [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Please do not contribute scrapers that violate platform terms, real API keys, or personal data.

## License

[MIT](LICENSE) © 2026 Federico Bosetti. Free as in freedom, and free as in price.
