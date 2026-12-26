# CERCALO — Product specification

## One sentence

Tell CERCALO what you are looking for; your own AI engine searches sales portals around the world, compares total landed cost, and keeps hunting until it appears.

## Users

- Readers and collectors seeking a specific edition or out-of-print item.
- Makers and professionals seeking a used tool or spare part.
- Anyone who would rather describe an object once than repeat searches everywhere.

## Core flow

1. Connect AI engine (BYOK): OpenRouter, OpenAI-compatible endpoint, Ollama/LM Studio, or demo.
2. Describe or photograph the object; set budget, condition, destination and search area.
3. AI interprets intent, variants, translations and exclusion rules.
4. Portal connectors retrieve listings through official APIs, feeds or agreements.
5. Results are translated, deduplicated and scored with explanations.
6. Landed cost is estimated: price + shipping + duties/fees, with uncertainty shown.
7. User opens the original portal to contact or buy.
8. If nothing fits, the hunt stays active with alerts and an optional public wanted request.

## Outputs

- Worldwide result comparison.
- Questions and translated seller message draft.
- Safe purchase plan with checks and anti-scam guidance.

## Non-goals for the MVP

- No checkout inside CERCALO.
- No automatic purchase or automatic seller messaging.
- No aggressive scraping.
- No invented listings, prices or availability.
