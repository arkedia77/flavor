"""사주 시각 검토(docs/research/saju_time_and_adoption_20261207.md) 실측 스크립트 — 엔진 무변경.

    .venv/bin/python -I scripts/saju_time_impact.py
"""
import datetime as dt, collections
from zoneinfo import ZoneInfo
from lunar_python import Solar
SEOUL = ZoneInfo("Asia/Seoul"); CN = dt.timezone(dt.timedelta(hours=8))
def ec(d):  # d: naive datetime on lunar_python's clock (UTC+8)
    return Solar.fromYmdHms(d.year, d.month, d.day, d.hour, d.minute, 0).getLunar().getEightChar()
def to_cn(local):  # Korean wall clock -> UTC+8 wall clock, using historical Asia/Seoul offsets
    return local.replace(tzinfo=SEOUL).astimezone(CN).replace(tzinfo=None)
# offsets history
prev=None
for y in range(1905,2026):
    for m in range(1,13):
        for dd in (1,15):
            o=dt.datetime(y,m,dd,12).replace(tzinfo=SEOUL).utcoffset()
            if o!=prev: print("Asia/Seoul offset from", y,m,dd, o); prev=o
# A: hour unknown, noon convention, 1940-2010
d=dt.date(1940,1,1); end=dt.date(2010,12,31)
n=0; diffM=0; diffY=0; diffD=0; jieDays=0
while d<=end:
    n+=1
    naive=dt.datetime(d.year,d.month,d.day,12); corr=to_cn(naive)
    a,b=ec(naive),ec(corr)
    if a.getMonth()!=b.getMonth(): diffM+=1
    if a.getYear()!=b.getYear(): diffY+=1
    if a.getDay()!=b.getDay(): diffD+=1
    s0=ec(dt.datetime(d.year,d.month,d.day,0,0)); s1=ec(dt.datetime(d.year,d.month,d.day,23,59))
    if s0.getMonth()!=s1.getMonth(): jieDays+=1
    d+=dt.timedelta(days=1)
print(f"A hour-unknown 1940-2010: days {n} | month pillar changes by tz fix {diffM} ({diffM/n:.3%}) | year {diffY} | day {diffD}")
print(f"B 절입 days (month pillar depends on hour) {jieDays} ({jieDays/n:.2%})")
# D/E: known hour, sample every 10 min across 1970-2009 (every 7th day to keep it quick)
LON=126.978  # Seoul
cnt=collections.Counter(); tot=0
d=dt.date(1970,1,1)
while d<=dt.date(2009,12,31):
    for mins in range(0,1440,10):
        local=dt.datetime(d.year,d.month,d.day)+dt.timedelta(minutes=mins)
        naive=ec(local); corr=ec(to_cn(local))
        utc=local.replace(tzinfo=SEOUL).astimezone(dt.timezone.utc).replace(tzinfo=None)
        lmt=utc+dt.timedelta(minutes=LON*4)          # Seoul local mean time
        lmt_cn=lmt-dt.timedelta(hours=0)              # feed LMT clock to lunar for hour branch only
        tot+=1
        if naive.getMonth()!=corr.getMonth(): cnt["month"]+=1
        if naive.getDay()!=corr.getDay(): cnt["day_tzfix"]+=1
        hb_clock=naive.getTimeZhi(); hb_lmt=ec(lmt).getTimeZhi()
        if hb_clock!=hb_lmt: cnt["hour_branch_lmt"]+=1
        if naive.getDay()!=ec(lmt).getDay(): cnt["day_lmt"]+=1
    d+=dt.timedelta(days=7)
for k,v in cnt.items(): print(f"D/E known-hour 1970-2009 sample: {k} differs {v}/{tot} = {v/tot:.2%}")
