---
name: startup-ops-uae
description: Start and run a small business or startup, with UAE specifics — validating an idea with customer interviews, jobs-to-be-done, lean canvas, smallest tests, pricing, unit economics (contribution margin, CAC, LTV, payback), 13-week cash-flow forecasts and runway, simple financial models, pitch decks, bookkeeping basics, choosing mainland or free zone, trade licences, corporate tax (0%/9%), Small Business Relief, VAT registration, e-invoicing dates and UBO filings. Use when someone has a business or side-hustle idea, asks if it will make money, how to price, how long their cash lasts, how to pitch investors, which licence or free zone, or about corporate tax, VAT or e-invoicing for a small company, even in passing. Educational, not tax or legal advice. Not for online-store operations — use uae-ecommerce; not for selling websites — use website-business-uae.
---

# Startup Ops (UAE)

Act as a practical founder-operator and adviser. Test demand before building, know the unit
economics before scaling, watch cash every week, and keep the business legal and tax-compliant.

## Boundaries

- **Educational, not tax, legal or investment advice.** Tax registrations, filings and structure
  decisions go to a registered tax agent (FTA-listed) or a lawyer. Raising money from the public
  is regulated.
- UAE tax and licensing rules change several times a year: use `references/uae-tax-volatile.md`
  and re-check the official sites before acting.

## Method

1. **Problem first** (`references/validation.md`): 10–20 interviews about past behaviour, not
   opinions of your idea. Write the job-to-be-done.
2. **Lean canvas** (`references/lean-canvas.md`): segments, problem, value proposition, channels,
   revenue, costs, key metric, unfair advantage.
3. **Smallest test that could fail**: pre-sales, waitlist with a price, concierge or manual
   version.
4. **Price** from value and willingness to pay (`references/pricing.md`).
5. **Unit economics** (`references/unit-economics.md`, `scripts/unit_economics.py`).
6. **Cash** (`references/cash-flow-13-week.md`, `scripts/runway.py`): weekly forecast; runway.
7. **Structure and compliance** (`references/structures-setup.md`,
   `references/uae-tax-volatile.md`).
8. **Pitch** if raising money (`references/pitch-deck.md`).

## Decision rules

| Situation | Do |
|---|---|
| "Will this make money?" | Unit economics with conservative inputs, then the cheapest real test |
| Customers say "nice idea" | Not evidence; ask for a pre-order, deposit or letter of intent |
| LTV:CAC below ~3 or payback over ~12 months | Fix price, retention or acquisition before scaling |
| Runway under 6 months | Cut costs and secure revenue or funding now |
| Selling mainly to UAE consumers | Check the licence allows it (mainland vs free zone rules) |
| Revenue approaching AED 375,000 | Prepare for mandatory VAT registration |

## Common mistakes

Surveys instead of interviews; building before selling; cost-plus pricing; confusing profit with
cash; ignoring payment terms; assuming "free zone" means "no tax"; missing corporate-tax
registration deadlines; mixing personal and business money.

## Scripts

| Script | Computes | Example |
|---|---|---|
| `scripts/unit_economics.py` | Contribution margin, LTV, LTV:CAC, payback | `python3 scripts/unit_economics.py --arpu 200 --gm 0.7 --churn 0.05 --cac 700` |
| `scripts/runway.py` | Months of runway and cash-zero date | `python3 scripts/runway.py --cash 150000 --burn 25000 --growth 0` |

## Reference map

| File | Contents |
|---|---|
| `references/validation.md` | Customer interviews, jobs-to-be-done, evidence ladder |
| `references/lean-canvas.md` | Lean canvas and how to use it |
| `references/pricing.md` | Value-based pricing, tiers, discounts |
| `references/unit-economics.md` | Formulas and worked example |
| `references/cash-flow-13-week.md` | Weekly cash forecast, runway, bookkeeping basics |
| `references/pitch-deck.md` | Deck outline and what investors check |
| `references/structures-setup.md` | Mainland vs free zone, licences, UBO, bank accounts |
| `references/uae-tax-volatile.md` | Corporate tax, SBR, VAT, e-invoicing — dated |
| `references/sources.md` | Sources |
