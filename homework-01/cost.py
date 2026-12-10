"""Cost per image the way lesson 05 does it: cost per asset = F/N + c.

    python3 cost.py outputs/<run>/metrics.json --price 1.23

--price is the USD per hour your run paid: the spot (preemptible) price for your
GPU and region at the time of the run, or the regular price on a DevLab.
Check https://nebius.com/prices or:
    curl -s https://api.nebius.cloud/billing/v1alpha1/spot-price
"""

import argparse
import json


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("metrics")
    ap.add_argument("--price", type=float, required=True, help="USD per GPU hour")
    args = ap.parse_args()

    m = json.load(open(args.metrics))
    rate = args.price / 3600
    fixed_s = m["startup_s"] + m["load_s"]
    F = fixed_s * rate  # paid once per run
    c = m["median_s"] * rate  # paid once per image

    print(f"GPU {m['gpu']} at ${args.price}/h = ${rate:.6f}/s")
    print(f"Fixed time  {fixed_s:.1f} s (startup {m['startup_s']} + load {m['load_s']})  ->  F = ${F:.4f}")
    print(f"Median time {m['median_s']} s per image  ->  c = ${c:.6f}")
    for n in (1, 10, 100, 1000):
        print(f"  N = {n:>4}: ${F / n + c:.6f} per image")
    print(f"\nQ6 median seconds: {m['median_s']}")
    print(f"Q7 cost per image at N = 1000: ${F / 1000 + c:.6f}")


if __name__ == "__main__":
    main()
