#!/usr/bin/env python3
"""Transparent Dynamic Boxleiter & Steam Net Take-Home Estimator (Pure Python, Zero Dependencies).

Implements the open calibration formulas documented at https://gamedataly.com/en/wiki/boxleiter-model
and https://gamedataly.com/llms.txt for reproducible Steam indie revenue estimation.

Note: Valve does not disclose unit sales or revenue. Estimates are comparative intervals derived
from public review counts, release year, and base USD MSRP.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


def year_multiplier(release_year: int) -> float:
    if release_year <= 2019:
        return 46.0
    if release_year <= 2021:
        return 40.0
    if release_year <= 2023:
        return 35.0
    if release_year == 2024:
        return 32.0
    return 30.0


def price_adjustment(price_usd: float) -> float:
    if price_usd < 5.0:
        return 1.12
    if price_usd < 10.0:
        return 1.04
    if price_usd < 20.0:
        return 1.00
    return 0.92


@dataclass
class BoxleiterEstimate:
    units_low: int
    units_mid: int
    units_high: int
    gross_low_usd: float
    gross_mid_usd: float
    gross_high_usd: float
    net_mid_usd: float


def estimate_steam_revenue(
    reviews: int,
    price_usd: float,
    release_year: int = 2026,
    realized_price_factor: float = 0.72,
    refund_rate: float = 0.08,
    vat_rate: float = 0.09,
    steam_cut: float = 0.30,
    withholding_tax: float = 0.0,
) -> BoxleiterEstimate:
    """Compute low / mid / high Boxleiter gross interval and realistic developer net payout."""
    if reviews <= 0 or price_usd <= 0:
        return BoxleiterEstimate(0, 0, 0, 0.0, 0.0, 0.0, 0.0)

    mult = year_multiplier(release_year) * price_adjustment(price_usd)
    u_mid = round(reviews * mult)
    u_low = round(u_mid * 0.65)
    u_high = round(u_mid * 1.45)

    eff_price = price_usd * realized_price_factor
    g_low = round(u_low * eff_price, 2)
    g_mid = round(u_mid * eff_price, 2)
    g_high = round(u_high * eff_price, 2)

    after_refund_vat = g_mid * (1.0 - refund_rate) * (1.0 - vat_rate)
    after_steam = after_refund_vat * (1.0 - steam_cut)
    net_mid = round(after_steam * (1.0 - withholding_tax), 2)
    return BoxleiterEstimate(u_low, u_mid, u_high, g_low, g_mid, g_high, net_mid)


def main() -> None:
    ap = argparse.ArgumentParser(description="GameDataly Dynamic Boxleiter Revenue Estimator")
    ap.add_argument("--reviews", type=int, required=True, help="Total Steam user reviews")
    ap.add_argument("--price", type=float, required=True, help="Base USD MSRP (e.g. 14.99)")
    ap.add_argument("--year", type=int, default=2026, help="Release year (default: 2026)")
    ap.add_argument("--withholding", type=float, default=0.0, help="US tax withholding rate 0.0-0.30 (default: 0.0)")
    args = ap.parse_args()

    est = estimate_steam_revenue(
        reviews=args.reviews,
        price_usd=args.price,
        release_year=args.year,
        withholding_tax=args.withholding,
    )
    print(f"Input: {args.reviews:,} reviews | ${args.price:.2f} MSRP | {args.year}")
    print(f"Est. Units Sold : {est.units_low:,} – {est.units_high:,} (mid: {est.units_mid:,})")
    print(f"Est. Gross (USD): ${est.gross_low_usd:,.0f} – ${est.gross_high_usd:,.0f} (mid: ${est.gross_mid_usd:,.0f})")
    print(f"Est. Net Payout : ~${est.net_mid_usd:,.0f} (after avg refunds, VAT, 30% Steam fee)")
    print("Full live benchmarks & 12-language data: https://gamedataly.com")


if __name__ == "__main__":
    main()
