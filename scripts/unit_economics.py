"""Subscription unit economics: LTV, LTV:CAC and CAC payback from ARPU, gross margin, churn and CAC."""
import argparse


def ue(arpu, gm, churn, cac, cap_months=None):
    monthly_margin = arpu * gm
    life = 1 / churn if churn > 0 else float("inf")
    if cap_months:
        life = min(life, cap_months)
    ltv = monthly_margin * life
    return monthly_margin, ltv, ltv / cac if cac else float("inf"), cac / monthly_margin if monthly_margin else float("inf"), life


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--arpu", type=float, help="average revenue per customer per month")
    ap.add_argument("--gm", type=float, help="gross margin as a fraction, e.g. 0.7")
    ap.add_argument("--churn", type=float, help="monthly churn as a fraction, e.g. 0.05")
    ap.add_argument("--cac", type=float, help="customer acquisition cost")
    ap.add_argument("--cap", type=float, help="optional cap on customer lifetime in months")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        m, ltv, ratio, pay, life = ue(200, 0.7, 0.05, 700)
        assert abs(ltv - 2800) < 1e-9 and abs(ratio - 4) < 1e-9 and abs(pay - 5) < 1e-9
        print("selftest ok: LTV 2800, LTV:CAC 4.0, payback 5 months"); return
    if None in (a.arpu, a.gm, a.churn, a.cac):
        ap.error("give --arpu --gm --churn --cac (or --selftest)")
    m, ltv, ratio, pay, life = ue(a.arpu, a.gm, a.churn, a.cac, a.cap)
    print(f"Monthly gross margin per customer: {m:,.2f}")
    print(f"Expected lifetime: {life:,.1f} months; LTV: {ltv:,.2f}")
    print(f"LTV:CAC = {ratio:.2f}; CAC payback = {pay:.1f} months")
    if ratio < 3 or pay > 12:
        print("Warning: below common targets (LTV:CAC >= 3, payback <= 12 months).")


if __name__ == "__main__":
    main()
