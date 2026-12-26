# Portal connectors

Real connectors are the hard part of CERCALO. They must be legal, reliable and respectful.

## Allowed sources

- Official public APIs.
- Partner/affiliate feeds with permission to display and link.
- Platform agreements.
- User-provided links or exports, where terms allow processing.

## Not allowed

- Aggressive scraping, evading rate limits, bypassing login walls or CAPTCHAs.
- Copying listing databases without permission.
- Hiding the source portal or preventing click-through.
- Automating purchases or seller messages without explicit platform support and user review.

## Connector contract

Each connector declares: platform, countries, categories, auth method, rate limits, query capabilities, listing fields, image rights, attribution, link-back rules, cache TTL, deletion handling and error behaviour.

## Normalised listing fields

Source, source URL, retrieved-at, title, language, description excerpt, images if permitted, price, currency, shipping options, condition, location, seller rating signals, auction end if any, delivery estimate and availability state.
