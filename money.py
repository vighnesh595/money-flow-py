def summary(income, spends):
    """Total spent, what's left, and categories sorted highest first."""
    by_cat = {}
    for s in spends:
        by_cat[s["category"]] = by_cat.get(s["category"], 0) + s["amount"]
    spent = sum(by_cat.values())
    top = sorted(by_cat.items(), key=lambda x: x[1], reverse=True)
    return spent, income - spent, top
