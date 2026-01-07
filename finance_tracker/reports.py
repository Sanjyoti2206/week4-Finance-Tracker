from collections import defaultdict

def monthly_report(expenses, month):
    total = 0
    for e in expenses:
        if e["date"].startswith(month):
            total += e["amount"]
    return total

def category_report(expenses):
    result = defaultdict(float)
    for e in expenses:
        result[e["category"]] += e["amount"]
    return dict(result)
