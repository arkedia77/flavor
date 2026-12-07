"""사주 시각 검토(docs/research/saju_time_and_adoption_20261207.md) 실측 스크립트 — 엔진 무변경.

    .venv/bin/python -I scripts/saju_time_jieqi_cmp.py <saju-calendar-data/solar-terms-1900-2100.csv>
"""
import csv, sys, datetime as dt, collections
from lunar_python import Solar, Lunar
src = sys.argv[1]
NAME = {"입춘":"立春","경칩":"惊蛰","청명":"清明","입하":"立夏","망종":"芒种","소서":"小暑","입추":"立秋","백로":"白露","한로":"寒露","입동":"立冬","대설":"大雪","소한":"小寒"}
ref = {}
with open(src, encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        if r["kind"] != "section": continue
        u = dt.datetime.strptime(r["utc"][:16], "%Y-%m-%dT%H:%M")
        ref[(int(r["year"]), NAME[r["name"]])] = u
diffs = []
for y in range(1901, 2100):
    t = Lunar.fromYmd(y, 6, 1).getJieQiTable()
    for (yy, nm), u in ref.items():
        pass
    for nm in NAME.values():
        key = (y, nm)
        if key not in ref: continue
        # find lunar_python solar for that jieqi in Gregorian year y
        cands = []
        for k, s in t.items():
            if k.upper() == nm.upper() or k == nm:
                cands.append(s)
        t2 = Lunar.fromYmd(y + 1, 1, 15).getJieQiTable()
        for k, s in t2.items():
            if k == nm: cands.append(s)
        for s in cands:
            ls = dt.datetime(s.getYear(), s.getMonth(), s.getDay(), s.getHour(), s.getMinute(), s.getSecond())
            if ls.year != y: continue
            d = (ls - ref[key]).total_seconds() / 60  # minutes: lunar local - UTC
            diffs.append(d)
            break
c = collections.Counter(round(d) for d in diffs)
print("n", len(diffs))
import statistics
print("median offset (min) lunar_python time minus UTC:", statistics.median(diffs))
print("min/max:", min(diffs), max(diffs))
print("within 480±2 min:", sum(1 for d in diffs if abs(d-480)<=2), "within 540±2:", sum(1 for d in diffs if abs(d-540)<=2))
