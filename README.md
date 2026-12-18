# Startup Ops (UAE)

**Validate ideas, price, run unit economics and cash flow, pitch, and set up and stay compliant in the UAE (licences, corporate tax, VAT, e-invoicing).**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Business). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Educational, not tax or legal advice. UAE rules are dated inside the files (checked December 2026).

## What's inside

```
startup-ops-uae/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/cash-flow-13-week.md` | Cash flow and bookkeeping |
| `references/lean-canvas.md` | Lean canvas (Ash Maurya) |
| `references/pitch-deck.md` | Pitch deck (10–12 slides) |
| `references/pricing.md` | Pricing |
| `references/sources.md` | Sources |
| `references/structures-setup.md` | Setting up in the UAE (verify with the licensing authority) |
| `references/uae-tax-volatile.md` | UAE business tax — VOLATILE (checked December 2026; verify on mof.gov.ae and tax.gov.ae) |
| `references/unit-economics.md` | Unit economics |
| `references/validation.md` | Validation |

| Script | What it does |
|---|---|
| `scripts/runway.py` | Cash runway: months until cash runs out, with optional monthly growth in net burn. |
| `scripts/unit_economics.py` | Subscription unit economics: LTV, LTV:CAC and CAC payback from ARPU, gross margin, churn and CAC. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/startup-ops-uae ~/.claude/skills/startup-ops-uae
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/startup-ops-uae .claude/skills/startup-ops-uae
```

**Claude.ai / Claude desktop app**: download [`dist/startup-ops-uae.skill`](dist/startup-ops-uae.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Will this subscription idea make money?

> Mainland or free zone for my consultancy?

> How long will my cash last?

> Do I need to register for VAT yet?

> Outline my pitch deck.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
