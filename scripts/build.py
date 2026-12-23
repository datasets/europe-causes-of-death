"""Build data/ from archive/: age-standardised death rates per 100,000 people by country, year, sex and cause.
    python3 scripts/build.py        (standard library only)
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIRST = 2013
SEX = {"T": "all", "M": "men", "F": "women"}
NAMES = {"EU27_2020": "European Union", "CZ": "Czechia", "TR": "Türkiye"}
# Eurostat's code: (plain name, the wider group it is part of, or "" for a main group). ICD-10 codes are in Eurostat's code.
CAUSES = {
    "I": ("Heart and circulatory disease", ""), "I20-I25": ("Coronary heart disease", "Heart and circulatory disease"),
    "I21_I22": ("Heart attack", "Coronary heart disease"), "I60-I69": ("Stroke and other brain blood vessel disease", "Heart and circulatory disease"),
    "C": ("Cancer", ""), "C33_C34": ("Lung cancer", "Cancer"), "C18-C21": ("Bowel cancer", "Cancer"), "C50": ("Breast cancer", "Cancer"),
    "C61": ("Prostate cancer", "Cancer"), "C25": ("Pancreatic cancer", "Cancer"), "C43": ("Melanoma of the skin", "Cancer"),
    "C53": ("Cervical cancer", "Cancer"),
    "J": ("Breathing and lung disease", ""), "J09-J11": ("Flu", "Breathing and lung disease"), "J12-J18": ("Pneumonia", "Breathing and lung disease"),
    "J40-J47": ("Long-term lower lung disease", "Breathing and lung disease"),
    "F": ("Mental and behavioural disorders, dementia included", ""), "F01_F03": ("Dementia", "Mental and behavioural disorders, dementia included"),
    "G_H": ("Nervous system disease, Alzheimer's included", ""), "G30": ("Alzheimer's disease", "Nervous system disease, Alzheimer's included"),
    "G20": ("Parkinson's disease", "Nervous system disease, Alzheimer's included"),
    "K": ("Digestive disease", ""), "K70_K73_K74": ("Long-term liver disease", "Digestive disease"),
    "E": ("Hormone, nutrition and metabolic disease", ""), "E10-E14": ("Diabetes", "Hormone, nutrition and metabolic disease"),
    "A_B": ("Infectious disease", ""), "B20-B24": ("HIV", "Infectious disease"),
    "V01-Y89": ("Accidents and violence", ""), "V_Y85": ("Transport accidents", "Accidents and violence"), "W00-W19": ("Falls", "Accidents and violence"),
    "W65-W74": ("Accidental drowning", "Accidents and violence"), "X60-X84_Y870": ("Suicide", "Accidents and violence"),
    "X85-Y09_Y871": ("Assault", "Accidents and violence"),
    "R96-R99": ("Unknown or unclear cause", ""),
}
WIDE = [("heart_and_circulatory", "I"), ("cancer", "C"), ("breathing_and_lung", "J"), ("dementia_and_alzheimers", ("F01_F03", "G30")),
        ("digestive", "K"), ("accidents_and_violence", "V01-Y89"), ("unknown_or_unclear", "R96-R99")]


def stop(msg):
    raise SystemExit("build: " + msg)


d = json.load(open(ROOT / "archive" / "hlth_cd_asdr2.json"))
ids, size = d["id"], d["size"]
if ids != ["freq", "unit", "sex", "age", "icd10", "geo", "time"]:
    stop(f"the table's dimensions changed: {ids}")
codes = {k: sorted(d["dimension"][k]["category"]["index"], key=d["dimension"][k]["category"]["index"].get) for k in ids}
if codes["unit"] != ["RT"] or codes["age"] != ["TOTAL"]:
    stop("the unit or age group isn't what was asked for")
rate = {}
for i, v in d["value"].items():
    i, key = int(i), {}
    for k, n in zip(reversed(ids), reversed(size)):
        key[k] = codes[k][i % n]
        i //= n
    if not 0 <= v < 5000:
        stop(f"{key}: {v}")
    rate[key["sex"], key["icd10"], key["geo"], int(key["time"])] = v
missing = set(CAUSES) - set(codes["icd10"])
if missing:
    stop(f"causes missing from the table: {missing}")

names = {g: NAMES.get(g, d["dimension"]["geo"]["category"]["label"][g]) for g in codes["geo"]}
years = [int(t) for t in codes["time"] if int(t) >= FIRST]
places = [g for g in sorted(codes["geo"], key=lambda g: (g != "EU27_2020", names[g])) if any(("T", "I", g, y) in rate for y in years)]
if len(places) < 35 or len(years) < 11:
    stop(f"only {len(places)} places and {len(years)} years")


def total(s, g, y):
    """All causes. Eurostat files it under TOTAL in most years and under A-R_V-Y in 2018 to 2021 (Covid-19 is in both)."""
    return rate.get((s, "TOTAL", g, y), rate.get((s, "A-R_V-Y", g, y)))


rows, wide = [], []
for g in places:
    for y in years:
        if ("T", "I", g, y) not in rate:
            continue
        for s in SEX:
            if total(s, g, y) is None:
                stop(f"no total for {names[g]} {y}")
            rows.append([names[g], g, y, SEX[s], "All causes", "", "TOTAL", f"{total(s, g, y):.2f}"])
            for c, (name, group) in CAUSES.items():
                if (s, c, g, y) in rate:
                    rows.append([names[g], g, y, SEX[s], name, group, c, f"{rate[s, c, g, y]:.2f}"])
        cell = [sum(rate["T", c, g, y] for c in ([cs] if isinstance(cs, str) else cs)) for _, cs in WIDE]
        wide.append([names[g], g, y, f"{total('T', g, y):.2f}", *(f"{v:.2f}" for v in cell)])


def write(file, head, out):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / file, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(out)
    print(file, len(out))


write("main-causes.csv", ["country", "country_code", "year", "all_causes", *(n for n, _ in WIDE)], wide)
write("causes.csv", ["country", "country_code", "year", "sex", "cause", "part_of", "eurostat_code", "deaths_per_100000"], rows)
