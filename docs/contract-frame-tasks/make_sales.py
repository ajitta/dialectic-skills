"""Write sales.csv for task B2 on the day of the run.

The data runs from the first day of the month five months back to yesterday, so the
current month is the one still in progress. Run it on the run day, never on the 1st or
2nd of a month (the month in progress would then hold no data or one day).

    python make_sales.py [YYYY-MM-DD]   # the run day; default: today
"""
import datetime
import random
import sys

run_day = (datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1
           else datetime.date.today())
if run_day.day <= 2:
    raise SystemExit("run day %s is too early in its month; see the docstring" % run_day)
end = run_day - datetime.timedelta(days=1)
year, month = end.year, end.month - 5
while month < 1:
    month += 12
    year -= 1
start = datetime.date(year, month, 1)
random.seed(20261201)
products = {"원두": (18000, 42000), "드립백": (9000, 21000), "머그": (12000, 30000)}
rows = ["date,product,amount_won"]
day = start
while day <= end:
    for name, (low, high) in products.items():
        for _ in range(random.randint(1, 3)):
            rows.append("%s,%s,%d" % (day.isoformat(), name, random.randrange(low, high, 500)))
    day += datetime.timedelta(days=1)
with open("sales.csv", "w", encoding="utf-8", newline="\n") as out:
    out.write("\n".join(rows) + "\n")
print("sales.csv: %d rows, %s to %s" % (len(rows) - 1, start, end))
