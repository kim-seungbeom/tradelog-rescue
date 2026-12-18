"""월별·증권사별 매매 보고서."""


def build_monthly_report(trades):
    """(월, 증권사)별 매매 요약을 반환한다.
    """
    grouped = {}

    for trade in trades:
        key = (trade["date"][:7], trade["broker"])
        row = grouped.setdefault(key, {
            "month": key[0],
            "broker": key[1],
            "trade_count": 0,
            "buy_amount": 0,
            "sell_amount": 0,
            "fees": 0,
        })
        amount = trade["qty"] * trade["price"]
        row["trade_count"] += 1
        row["buy_amount" if trade["side"] == "BUY" else "sell_amount"] += amount
        row["fees"] += trade["fee"]

    return [grouped[key] for key in sorted(grouped)]
