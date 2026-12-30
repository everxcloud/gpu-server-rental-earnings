#!/usr/bin/env python3
"""Monthly earnings of a GPU server rented out by the hour.

Inputs you know better than anyone: how many hours a month it is rented,
what your electricity costs, and the platform fee shown in your own account.
Renter prices default to what renters paid on EverXCloud on 30 Dec 2026.

    python3 earnings.py --gpu "RTX 4090" --count 2 --occupancy 0.6 --kwh 0.18 --fee 0.25
"""
import argparse

# Renter price per GPU-hour read on the EverXCloud public price feed (pricing.json) (updated 2026-12-30 00:11 UTC),
# board power from the NVIDIA product pages (watts at full load).
CARDS = {
    "RTX 4090":     {"price": 0.35, "watts": 450},
    "RTX 5090":     {"price": 0.90, "watts": 575},
    "RTX PRO 6000": {"price": 1.77, "watts": 600},
    "H100 PCIe":    {"price": 2.60, "watts": 350},
}
HOURS = 730  # average hours in a month


def month(gpu, count=1, occupancy=0.5, kwh=0.15, fee=0.25, idle_watts=60, price=None):
    c = CARDS[gpu]
    p = c["price"] if price is None else price
    rented = HOURS * occupancy
    gross = p * rented * count
    net_sales = gross * (1 - fee)
    power = (c["watts"] * rented + idle_watts * (HOURS - rented)) * count / 1000 * kwh
    return {"rented_h": rented, "gross": gross, "after_fee": net_sales, "power": power, "profit": net_sales - power}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--gpu", choices=CARDS, default="RTX 4090")
    a.add_argument("--count", type=int, default=1)
    a.add_argument("--occupancy", type=float, default=0.5, help="share of the month rented, 0 to 1")
    a.add_argument("--kwh", type=float, default=0.15, help="your electricity price in USD per kWh")
    a.add_argument("--fee", type=float, default=0.25, help="platform fee as a fraction: read yours in your account")
    a.add_argument("--price", type=float, help="override the renter price per GPU-hour")
    r = month(**{k: v for k, v in vars(a.parse_args()).items()})
    for k, v in r.items():
        print(f"{k:>10}: {v:,.2f}")


if __name__ == "__main__":
    main()
