# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/foreign-holders-us-treasuries.csv')))
g=lambda h,m: float(next(x['holdings_billion_usd'] for x in r if x['holder']==h and x['month']==m))
print(max((float(x['holdings_billion_usd']), x['month']) for x in r if x['holder']=='China, Mainland'))
for h in ('China, Mainland','Japan','United Kingdom','Grand total','Of which: foreign official'): print(h, g(h,'2026-10'))
print(g('United Kingdom','2019-06'), round(g('Of which: foreign official','2013-11')/g('Grand total','2013-11'),3), round(g('Of which: foreign official','2026-10')/g('Grand total','2026-10'),3))
PY
```

Expected: China peak 1,316.7 (2013-11); Oct 2026: China 558.7, Japan 1,094.0, UK 944.9, total 9,326.0, official 3,700.7 (39.7%); UK June 2019 341.1 (x2.77); official share 2013-11 71.3%. China largest holder 2008-09 to 2019-05 except nine months (Japan: 2015-02, 2016-10 to 2017-05). Countries + groups + All other = Grand total every month.
