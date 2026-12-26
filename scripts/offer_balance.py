#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic monthly/annual take-home balance comparison for job offers (stdlib only).

Usage:
  python scripts/offer_balance.py \
    --offer "老家国企,5500,12,800" \
    --offer "杭州运营,6000,13,2800"

Each --offer is: 名称,月基数,年发月数(默认12),每月固定开销(含房租,不含此项请保持一致)
Note: 月基数请统一用「估算到手」或统一用「税前名义」——本脚本不猜税率与社保城市，只负责摊月、加减和对比。
"""
import sys
import json
import argparse
from decimal import Decimal, ROUND_HALF_UP


def d2(x: Decimal) -> str:
    return str(x.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def calc(spec: str) -> dict:
    parts = [p.strip() for p in spec.split(",")]
    if len(parts) not in (3, 4):
        raise ValueError(f"格式应为 名称,月基数,月开销 或 名称,月基数,年发月数,月开销，收到: {spec}")
    name = parts[0]
    base = Decimal(parts[1])
    if len(parts) == 4:
        months = Decimal(parts[2])
        cost = Decimal(parts[3])
    else:
        months = Decimal("12")
        cost = Decimal(parts[2])
    if months <= 0:
        raise ValueError("年发月数必须大于 0")
    monthly_avg = base * months / Decimal("12")
    monthly_net = monthly_avg - cost
    return {
        "名称": name,
        "月基数": str(base),
        "年发月数": str(months),
        "折算月均基数": d2(monthly_avg),
        "月固定开销": str(cost),
        "月均结余": d2(monthly_net),
        "年结余": d2(monthly_net * Decimal("12")),
    }


def main():
    ap = argparse.ArgumentParser(description="多 offer 月结余对比（不猜税率，只算摊月与收支差）")
    ap.add_argument("--offer", action="append", required=True, help="名称,月基数,年发月数,月固定开销（可多次传入）")
    args = ap.parse_args()
    results = [calc(s) for s in args.offer]
    ranked = sorted(results, key=lambda r: Decimal(r["月均结余"]), reverse=True)
    out = {
        "口径提醒": "月基数口径需一致（全为估算到手或全为税前名义）；未核实的房租与生活开销属于估算",
        "结果": results,
        "仅按月均结余排序": [r["名称"] for r in ranked],
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
