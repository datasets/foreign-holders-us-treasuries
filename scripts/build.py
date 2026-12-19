"""Build data/foreign-holders-us-treasuries.csv from the Treasury's TIC files in archive/raw/ (run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

mfhhis01.csv holds 2000 to the last December as yearly blocks (a "Country" row with the years, a row of month
names above it) and is used for every month it covers, since it lists every major holder; slt_table5.txt (latest 13
months, tab-separated, only the top 20 or so holders) is used only for later months. Footnote marks ("Belgium  5/") are removed; aggregate rows (All Other, Grand Total,
foreign official holdings, regional groups) are kept and marked, and months that start a new series are flagged.
Stops if a month or label repeats within a source.
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
MONTHS = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
AGG = {"all other": "All other", "grand total": "Grand total", "for. official": "Of which: foreign official",
       "of which: foreign official": "Of which: foreign official", "of which: foreign official treasury bills": "Of which: foreign official Treasury bills",
       "of which: foreign official t-bonds & notes": "Of which: foreign official Treasury bonds and notes",
       "treasury bills": "Of which: foreign official Treasury bills", "t-bonds & notes": "Of which: foreign official Treasury bonds and notes",
       "oil exporters": "Oil exporters (group)", "carib bnkng ctrs": "Caribbean banking centers (group)"}
# Treasury footnotes: each benchmark survey starts a new series. Before 2012 the history file shows the June of each
# survey year twice (left: on the new benchmark, kept here; right: the old one). December 2011 also starts a new series.
EXTRA_BREAKS = {"2011-12"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def label(s):
    s = re.sub(r"\s+\d+/\s*$", "", s.strip())
    s = re.sub(r"\s+", " ", s)
    return AGG.get(s.lower(), s)


hist, breaks = {}, set(EXTRA_BREAKS)
rows = list(csv.reader(open(RAW / "mfhhis01.csv", encoding="latin-1")))
for i, r in enumerate(rows):
    if r and r[0] == "Country":
        months = [f"{y.strip()}-{MONTHS[m.strip()]:02d}" for m, y in zip(rows[i - 1][1:], r[1:]) if y.strip() and m.strip() in MONTHS]
        breaks |= {m for m in months if months.count(m) > 1}
        for x in rows[i + 1:]:
            if x and x[0] == "Country":
                break
            name = label(x[0]) if x else ""
            if not name or name.startswith("-") or not any(v.strip() for v in x[1:len(months) + 1]):
                if x and x[0].strip().startswith(("1/", "Notes")):
                    break
                continue
            seen_here = set()
            for mo, v in zip(months, x[1:]):
                v = v.strip()
                if mo in seen_here:  # second (old-benchmark) column of a duplicated month
                    continue
                seen_here.add(mo)
                if v and re.fullmatch(r"-?[\d.]+", v):
                    if (mo, name) in hist:
                        fail(f"history repeats {mo} {name}")
                    hist[(mo, name)] = v
cur = {}
lines = (RAW / "slt_table5.txt").read_text(encoding="utf-8", errors="replace").splitlines()
hdr = next(i for i, l in enumerate(lines) if l.startswith("Country\t"))
months = lines[hdr].split("\t")[1:]
for l in lines[hdr + 1:]:
    p = l.split("\t")
    if not p[0].strip() or p[0].startswith("Notes"):
        if p[0].startswith("Notes"):
            break
        continue
    name = label(p[0])
    for mo, v in zip(months, p[1:]):
        if v.strip():
            cur[(mo.strip(), name)] = v.strip()
hist_months = {m for m, _ in hist}
merged = dict(hist)
merged.update({k: v for k, v in cur.items() if k[0] not in hist_months})
# Before June 2002 the "Belgium" line includes Luxembourg (Treasury footnote 5/).
merged = {((m, "Belgium-Luxembourg") if n == "Belgium" and m < "2002-06" else (m, n)): v for (m, n), v in merged.items()}
all_months = sorted({m for m, _ in merged})
y, mo = int(all_months[0][:4]), int(all_months[0][5:])
for m in all_months:
    if m != f"{y}-{mo:02d}":
        fail(f"month missing before {m}")
    y, mo = (y + 1, 1) if mo == 12 else (y, mo + 1)
aggs = set(AGG.values())
out = [{"month": m, "holder": n, "kind": "aggregate" if n in aggs else "country", "holdings_billion_usd": v,
        "series_break": "true" if m in breaks else ""} for (m, n), v in merged.items()]
out.sort(key=lambda r: (r["month"], r["kind"] == "aggregate", -float(r["holdings_billion_usd"])))
with open(ROOT / "data" / "foreign-holders-us-treasuries.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/foreign-holders-us-treasuries.csv: {len(out)} rows, {out[0]['month']} to {out[-1]['month']}, {len({r['holder'] for r in out})} holders")
