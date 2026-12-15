import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).parent / "data"


def read(name):
    with (DATA / name).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def calculate():
    suppliers = {r["supplier_id"]: r["supplier"] for r in read("suppliers.csv")}
    orders = {}
    for row in read("orders.csv"):
        po = row["po_id"]
        if po in orders or int(row["ordered_qty"]) <= 0:
            raise ValueError(f"Invalid order {po}")
        due = date.fromisoformat(row["due_date"])
        orders[po] = dict(po_id=po, supplier=suppliers[row["supplier_id"]],
                          month=due.strftime("%Y-%m"), due_date=due,
                          ordered_qty=int(row["ordered_qty"]), by_due=0)

    seen = set()
    for receipt in read("shipments.csv"):
        key = receipt["shipment_id"]
        qty = int(receipt["qty"])
        if key in seen or qty <= 0:
            raise ValueError(f"Invalid shipment {key}")
        seen.add(key)
        order = orders[receipt["po_id"]]
        received = receipt["received_date"]
        if received and date.fromisoformat(received) <= order["due_date"]:
            order["by_due"] += qty

    for row in orders.values():
        row["on_time"] = int(row["by_due"] > 0)
        row["otif"] = int(row["by_due"] >= row["ordered_qty"])
    return list(orders.values())


def main():
    rows = calculate()
    with (DATA / "results.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    scores = []
    for name in sorted({row["supplier"] for row in rows}):
        group = [row for row in rows if row["supplier"] == name]
        on_time = sum(row["on_time"] for row in group)
        full = sum(row["otif"] for row in group)
        scores.append((name, len(group), on_time / len(group), full / len(group)))

    print("Rank  Supplier          Orders   On time      OTIF")
    rates = sorted({row[3] for row in scores}, reverse=True)
    for name, count, on_time, otif in sorted(scores, key=lambda s: -s[3]):
        rank = rates.index(otif) + 1
        print(f"{rank:>4}  {name:<17} {count:>6} {on_time:>9.1%} {otif:>9.1%}")


if __name__ == "__main__":
    main()
