import datetime


def parse_line(line: str) -> dict | None:
    parts = [p.strip() for p in line.split(";")]
    if len(parts) != 5:
        return None

    date_str, category, name, price_str, qty_str = parts

    try:
        datetime.date.fromisoformat(date_str)
        price = float(price_str)
        qty = float(qty_str)
    except:
        return None

    if price < 0 or qty < 0:
        return None

    return {
        "date": date_str,
        "category": category,
        "name": name,
        "price": price,
        "qty": qty,
        "total": price * qty,
    }


def read_purchases(path: str) -> list[dict]:
    items = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            rec = parse_line(line.strip())
            if rec:
                items.append(rec)
    return items


def count_errors(path: str) -> int:
    errors = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not parse_line(line.strip()):
                errors += 1
    return errors


def total_spent(purchases: list[dict]) -> float:
    return sum(p["total"] for p in purchases)


def spent_by_category(purchases: list[dict]) -> dict:
    result = {}
    for p in purchases:
        cat = p["category"]
        result[cat] = result.get(cat, 0) + p["total"]
    return result


def top_n_expensive(purchases: list[dict], n=3) -> list[dict]:
    return sorted(purchases, key=lambda p: p["total"], reverse=True)[:n]


def write_report(purchases, errors, out_path):
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"VALID ITEMS: {len(purchases)}\n")
        f.write(f"ERRORS: {errors}\n\n")

        f.write(f"TOTAL SPENT: {total_spent(purchases):.2f}\n\n")

        f.write("BY CATEGORY:\n")
        for cat, amount in spent_by_category(purchases).items():
            f.write(f"{cat}: {amount:.2f}\n")

        f.write("\nTOP EXPENSIVE:\n")
        for p in top_n_expensive(purchases):
            f.write(f"{p['name']} ({p['category']}): {p['total']:.2f}\n")
