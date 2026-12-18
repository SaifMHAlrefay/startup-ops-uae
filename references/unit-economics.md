# Unit economics

| Metric | Formula |
|---|---|
| Contribution margin (per unit) | Price − variable costs |
| Gross margin % (GM) | (Revenue − cost of goods/service) ÷ revenue |
| CAC | Sales and marketing spend ÷ new customers acquired |
| ARPU | Average revenue per user per month |
| LTV (simple subscription) | ARPU × GM ÷ monthly churn |
| LTV : CAC | LTV ÷ CAC (≥ 3 is a common target) |
| CAC payback (months) | CAC ÷ (ARPU × GM) |
| Break-even units | Fixed costs ÷ contribution margin per unit |

## Worked example
ARPU AED 200/month, GM 70%, churn 5%/month, CAC AED 700:
LTV = 200 × 0.7 ÷ 0.05 = **AED 2,800**; LTV:CAC = **4.0**; payback = 700 ÷ 140 = **5 months**.
(`scripts/unit_economics.py --arpu 200 --gm 0.7 --churn 0.05 --cac 700`)

The simple LTV formula overstates value when churn is very low or early data is thin; cap the
lifetime (e.g. 24–36 months) for decisions. For physical products and stores see `uae-ecommerce`.
