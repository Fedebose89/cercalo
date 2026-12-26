# Architecture

## Current repository

Static clickable mockup in `mockup/index.html`, documentation, prompts, examples and connector contracts. Demo data only.

## Target MVP

```text
Browser / self-hosted app
  ├─ Request intake and local photo handling
  ├─ BYOK AI provider adapter
  ├─ Intent and variant generation
  ├─ Portal connector registry
  ├─ Normalisation, translation and deduplication
  ├─ Landed-cost estimator with source and uncertainty
  ├─ Saved hunts and alert scheduler
  └─ Document generator
```

## Data contracts

- `SearchRequest`: free text, structured attributes, budget, condition, destination, exclusions.
- `PortalListing`: source portal, source URL, retrieved-at time, original title/language, translated title, price, currency, shipping, condition, seller signals, delivery estimate.
- `MatchAssessment`: score, evidence, mismatches, risks, questions for seller.
- `LandedCost`: item, shipping, duties/fees estimate, total, currency, confidence and assumptions.
- `Hunt`: request, frequency, thresholds, alert channels, status, public wanted visibility.

## Trust rules

Every real listing keeps source and retrieval time. AI scores must cite evidence from the listing. Estimates are labelled as estimates. Seller text is untrusted input and must be sanitised before display or model use.
