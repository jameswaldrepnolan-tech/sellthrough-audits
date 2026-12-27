#!/usr/bin/env python3
"""Simple unit-economics & margin calculator for SellThrough offers."""
import argparse, json

TIERS = {
    "rescue_50": {"price": 199.0, "listings": 50, "est_api_cost": 1.25, "est_hours": 0.5},
    "refresh_100": {"price": 299.0, "listings": 100, "est_api_cost": 2.50, "est_hours": 0.9},
    "retainer_monthly": {"price": 299.0, "listings": 100, "est_api_cost": 2.50, "est_hours": 1.0},
}

def compute_margin(price: float, api_cost: float, stripe_pct: float = 0.029, stripe_fixed: float = 0.30) -> dict:
    stripe_fee = round(price * stripe_pct + stripe_fixed, 2)
    net = round(price - stripe_fee - api_cost, 2)
    margin_pct = round((net / price) * 100.0, 2) if price > 0 else 0.0
    return {
        "price": price,
        "stripe_fee": stripe_fee,
        "api_cost": api_cost,
        "net_profit": net,
        "gross_margin_pct": margin_pct,
        "meets_80_pct_floor": margin_pct >= 80.0,
    }

def main():
    p = argparse.ArgumentParser(description="SellThrough margin calculator")
    p.add_argument("--json", action="store_true", help="Output JSON")
    args = p.parse_args()
    out = {k: compute_margin(v["price"], v["est_api_cost"]) for k, v in TIERS.items()}
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        for k, v in out.items():
            print(f"{k}: ${v['price']:.2f} -> net ${v['net_profit']:.2f} ({v['gross_margin_pct']}% margin)")

if __name__ == "__main__":
    main()
