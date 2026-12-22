"""Compare the predictions with what customers really bought.

Real July data:
    python check_july.py --orders data/july_orders.csv --items data/july_order_items.csv

Self-test on a past date where the answer is known (307 buyers, 134 in the top 1,000, 227 in the top 5,000):
    python check_july.py --orders data/Zouk_Candidate_Package/orders.csv --decisions outputs/validation/scores_2026-05-19.csv

The orders file needs the same columns as orders.csv. The items file is optional and needs the same columns as order_items.csv.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent
CONFIG = yaml.safe_load((ROOT / "config.yaml").read_text())
HORIZON = CONFIG["horizon_days"]
TOP_SIZES = [1000, CONFIG["week1_contact_cap"]]
BANDS = [0, 0.001, 0.01, 0.02, 0.05, 0.10, 0.25, 1]
BAND_NAMES = ["under 0.1%", "0.1-1%", "1-2%", "2-5%", "5-10%", "10-25%", "over 25%"]


def find(path):
    """Accept a path from where the command is run, or from the project folder."""
    for option in (Path(path), ROOT / path):
        if option.exists():
            return option
    sys.exit(f"File not found: {path}")


def read(path, columns):
    table = pd.read_csv(find(path), keep_default_na=False)
    missing = [c for c in columns if c not in table.columns]
    if missing:
        sys.exit(f"{path} is missing these columns: {', '.join(missing)}")
    return table


def pct(x):
    return f"{100 * x:.1f}%"


def main():
    parser = argparse.ArgumentParser(description="Compare the predictions with real orders.")
    parser.add_argument("--orders", required=True, help="orders file with the same columns as orders.csv")
    parser.add_argument("--items", help="optional order items file, to check the recommendations")
    parser.add_argument("--decisions", help="scores to check (default: outputs/customer_decisions.csv)")
    args = parser.parse_args()

    # 1. Load the scores and find the 30 days they predict
    scores = read(args.decisions or "outputs/customer_decisions.csv",
                  ["customer_id", "as_of_date", "days_since_last_purchase", "segment", "repeat_probability_30d"])
    as_of = pd.Timestamp(scores.as_of_date.iloc[0])
    start, end = as_of + pd.Timedelta(days=1), as_of + pd.Timedelta(days=HORIZON)

    # 2. Keep the orders placed in those 30 days. A buyer needs at least one delivered order.
    orders = read(args.orders, ["order_id", "customer_id", "order_date", "status"])
    orders["order_date"] = pd.to_datetime(orders.order_date)
    window = orders[orders.order_date.between(start, end)]
    if window.empty:
        sys.exit(f"No orders between {start.date()} and {end.date()} in {args.orders}.")
    delivered = window[window.status == "delivered"]
    scores["bought"] = scores.customer_id.isin(delivered.customer_id).astype(int)
    buyers, predicted = int(scores.bought.sum()), scores.repeat_probability_30d.sum()

    rows = []

    def save(section, item, customers, actual, expected=None):
        rows.append({"as_of_date": as_of.date(), "section": section, "item": item, "customers": customers, "predicted_buyers": None if expected is None else round(expected, 1),
                     "actual_buyers": actual, "predicted_rate": None if expected is None else round(expected / customers, 5), "actual_rate": round(actual / customers, 5) if customers else None})

    print(f"\nPredictions made on {as_of.date()}, checked on orders from {start.date()} to {end.date()}")
    print(f"Last order in the file: {orders.order_date.max().date()}")
    if orders.order_date.max() < end:
        print(f"WARNING: the file stops before {end.date()}, so some buyers are missing.")
    pending = window[(window.status == "pending") & window.customer_id.isin(scores.customer_id)]
    unknown = pending[~pending.customer_id.isin(delivered.customer_id)].customer_id.nunique()
    if len(pending):
        print(f"WARNING: {len(pending)} orders from scored customers are still pending. {unknown} customers could still become buyers.")

    # 3. Total buyers
    print(f"\nBUYERS\n  Real: {buyers:,} of {len(scores):,} customers ({100 * buyers / len(scores):.2f}%)\n  Predicted: {predicted:,.0f}")
    save("total", "all customers", len(scores), buyers, predicted)

    # 4. How many buyers are at the top of each list? Ties go to the lowest customer_id.
    model = scores.sort_values(["repeat_probability_30d", "customer_id"], ascending=[False, True])
    recency = scores.sort_values(["days_since_last_purchase", "customer_id"])
    print("\nBUYERS FOUND           Model   Most recent first")
    for size in TOP_SIZES:
        by_model, by_recency = int(model.head(size).bought.sum()), int(recency.head(size).bought.sum())
        print(f"  In the top {size:<10,}{by_model:>7,}{by_recency:>14,}")
        save("top of the list", f"model, top {size}", size, by_model, model.head(size).repeat_probability_30d.sum())
        save("top of the list", f"most recent first, top {size}", size, by_recency)

    # 5. Predicted against real, by group
    def compare(section, column, order=None):
        t = scores.groupby(column, observed=True).agg(customers=("bought", "size"), predicted=("repeat_probability_30d", "sum"), actual=("bought", "sum"))
        t = t.reindex([g for g in order if g in t.index]) if order else t.sort_values("predicted", ascending=False)
        print(f"\n{section.upper():<24}{'Customers':>10}{'Predicted':>11}{'Real':>7}{'Predicted %':>13}{'Real %':>9}")
        for g, r in t.iterrows():
            print(f"  {str(g):<22}{int(r.customers):>10,}{r.predicted:>11,.0f}{int(r.actual):>7,}{100 * r.predicted / r.customers:>12.1f}%{100 * r.actual / r.customers:>8.1f}%")
            save(section, g, int(r.customers), int(r.actual), r.predicted)

    scores["band"] = pd.cut(scores.repeat_probability_30d, BANDS, labels=BAND_NAMES, include_lowest=True).astype(str)
    compare("by predicted chance", "band", BAND_NAMES)
    compare("by segment", "segment")

    # 6. Decisions, only in the final decision file
    if "action" in scores.columns:
        compare("by action", "action")
        groups = scores[scores.action.isin(["Message", "Hold out"])].groupby("action").bought.agg(["mean", "size"])
        if len(groups) == 2:
            print(f"\nMESSAGE AGAINST HELD BACK (one-order customers)\n  Message {100 * groups['mean']['Message']:.2f}%, held back {100 * groups['mean']['Hold out']:.2f}%")
            print("  No messages were sent, so this is a balance check, not an effect.")

    # 7. Recommendations, only if the order items are given
    if args.items and "recommended_sku" in scores.columns:
        items = read(args.items, ["order_id", "sku_id"])
        category = read(f"{CONFIG['data_dir']}/product_master.csv", ["sku_id", "category"]).set_index("sku_id").category
        first = delivered[delivered.customer_id.isin(scores.customer_id)].sort_values(["customer_id", "order_date", "order_id"]).drop_duplicates("customer_id")
        basket = items.merge(first[["order_id", "customer_id"]], on="order_id").groupby("customer_id").sku_id.agg(set)
        picks = scores.set_index("customer_id").loc[basket.index]
        right_product = sum(p in b for p, b in zip(picks.recommended_sku, basket))
        right_category = sum(c in set(category.reindex(list(b))) for c, b in zip(picks.recommended_category, basket))
        print(f"\nRECOMMENDATIONS, for {len(basket):,} buyers with items in the file")
        if len(basket):
            print(f"  Right category: {right_category:,} ({pct(right_category / len(basket))})\n  Right product:  {right_product:,} ({pct(right_product / len(basket))})")
            save("recommendations", "right category", len(basket), right_category)
            save("recommendations", "right product", len(basket), right_product)

    # A check on other scores gets its own file, so a self-test never looks like the July result
    name = f"july_check_{as_of.date()}.csv" if args.decisions else "july_check.csv"
    (ROOT / "outputs").mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(ROOT / "outputs" / name, index=False)
    print(f"\nSaved to outputs/{name}\n")


if __name__ == "__main__":
    main()
