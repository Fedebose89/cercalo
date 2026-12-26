# Security Policy

## Current status

CERCALO is currently a static clickable mockup with demo data. It does not request, save or send real API keys and does not search real portals.

## Reporting a vulnerability

Please open a GitHub issue with a clear description, affected file/area and reproduction steps. Do not include real API keys, tokens, passwords, personal addresses or private messages in the report. If the issue contains sensitive details, share only the minimum needed to identify the problem and ask maintainers for a safer channel.

## Security principles for the real MVP

- BYOK keys stay in the user's browser or self-hosted install.
- No project server should receive or log user API keys.
- Portal connectors use official APIs, feeds or agreements; respect rate limits and terms.
- Listing content is untrusted input: sanitise HTML, validate URLs and guard against prompt injection from seller descriptions.
- Payment stays on the original portal; CERCALO must not ask users to pay outside platform protections.
- Public wanted requests need abuse prevention, protected contact and clear anti-scam guidance.
