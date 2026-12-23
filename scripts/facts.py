"""Print the figures quoted in README.md and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"
wide = list(csv.DictReader(open(D / "main-causes.csv")))
last, first = max(r["year"] for r in wide), min(r["year"] for r in wide)
now = {r["country"]: r for r in wide if r["year"] == last}
then = {r["country"]: r for r in wide if r["year"] == first}
f = lambda r, k: float(r[k])
print(first, last, "countries now", len(now) - 1, "then", len(then) - 1)
for k in ("all_causes", "heart_and_circulatory", "cancer", "breathing_and_lung", "dementia_and_alzheimers", "accidents_and_violence", "unknown_or_unclear"):
    e = [r for r in wide if r["country"] == "European Union"]
    s = sorted(((f(r, k), c) for c, r in now.items()), reverse=True)
    print(k, "EU", [(r["year"], r[k]) for r in e], f"{100 * (f(e[-1], k) / f(e[0], k) - 1):.1f}%", "| top", s[:5], "| bottom", s[-5:])
print("cancer above heart:", first, [c for c in then if f(then[c], "cancer") > f(then[c], "heart_and_circulatory")], last, [c for c in now if f(now[c], "cancer") > f(now[c], "heart_and_circulatory")])
print("heart change", sorted((round(100 * (f(now[c], "heart_and_circulatory") / f(then[c], "heart_and_circulatory") - 1)), c) for c in then))
long = [r for r in csv.DictReader(open(D / "causes.csv")) if r["year"] == last]
for cause in ("Transport accidents", "Dementia", "Lung cancer", "Coronary heart disease"):
    s = sorted(((float(r["deaths_per_100000"]), r["country"]) for r in long if r["cause"] == cause and r["sex"] == "all"), reverse=True)
    print(cause, s[:4], s[-5:], [x for x in s if x[1] == "European Union"])
print("EU by sex", [(r["cause"], r["sex"], r["deaths_per_100000"]) for r in long if r["country"] == "European Union" and r["cause"] in ("All causes", "Heart and circulatory disease", "Cancer")])
