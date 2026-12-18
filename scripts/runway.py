"""Cash runway: months until cash runs out, with optional monthly growth in net burn."""
import argparse, datetime as dt


def runway(cash, burn, growth=0.0, max_months=600):
    if burn <= 0:
        return float("inf")
    months = 0.0
    b = burn
    while cash > 0 and months < max_months:
        if cash < b:
            return months + cash / b
        cash -= b; months += 1; b *= (1 + growth)
    return months


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cash", type=float, help="cash today")
    ap.add_argument("--burn", type=float, help="net monthly burn (costs minus cash receipts)")
    ap.add_argument("--growth", type=float, default=0.0, help="monthly growth of burn, e.g. 0.05")
    ap.add_argument("--start", help="YYYY-MM-DD (default today)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        assert abs(runway(150000, 25000) - 6) < 1e-9
        assert runway(150000, 25000, 0.1) < 6
        print("selftest ok: 6.0 months at flat burn"); return
    if a.cash is None or a.burn is None:
        ap.error("give --cash and --burn (or --selftest)")
    m = runway(a.cash, a.burn, a.growth)
    if m == float("inf"):
        print("Not burning cash (burn <= 0)."); return
    start = dt.date.fromisoformat(a.start) if a.start else dt.date.today()
    zero = start + dt.timedelta(days=round(m * 30.44))
    print(f"Runway ≈ {m:.1f} months; cash reaches zero around {zero:%d %b %Y}.")
    if m < 6:
        print("Under 6 months: act now on costs, revenue or funding.")


if __name__ == "__main__":
    main()
