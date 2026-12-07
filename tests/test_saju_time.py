"""사주 시각 처리 시험 — 공개 정답지(saju-calendar-data, CC BY 4.0) 대조.

근거: docs/research/saju_time_and_adoption_20261207.md
- 년·월주는 출생 순간 기준(한국 벽시계 → 과거 표준시·서머타임 반영 → UTC+8 시계로 lunar_python에)
- 일·시주는 출생지 벽시계 그대로
- 시 모름 + 그날 절입 → pillars_uncertain에 두 후보
"""
import csv
import datetime as dt
import os
import unittest
from zoneinfo import ZoneInfo

from engines.saju_features import extract_features
from engines.sipsin import eight_chars, _to_kr

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "saju_calendar_data")
SEOUL = ZoneInfo("Asia/Seoul")
BRANCHES = "자축인묘진사오미신유술해"


def _rows(name):
    with open(os.path.join(FIX, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class TestJeolBoundaries(unittest.TestCase):
    """절입 2,412건: 한국 벽시계로 절입 2분 전·후의 월지가 정답지대로 바뀌는가."""

    def test_month_branch_flips_at_jeol(self):
        bad = []
        for r in _rows("jeol.csv"):
            if not 1902 <= int(r["year"]) <= 2099:
                continue
            utc = dt.datetime.strptime(r["utc"][:16], "%Y-%m-%dT%H:%M").replace(tzinfo=dt.timezone.utc)
            for delta, want_after in ((-2, False), (2, True)):
                local = (utc + dt.timedelta(minutes=delta)).astimezone(SEOUL).replace(tzinfo=None)
                ym, _ = eight_chars(local.year, local.month, local.day, local.hour, local.minute)
                got = _to_kr(ym.getMonthZhi())
                want = r["month_branch"] if want_after else BRANCHES[(BRANCHES.index(r["month_branch"]) - 1) % 12]
                if got != want:
                    bad.append((r["year"], r["name"], delta, got, want))
        self.assertEqual(bad, [])

    def test_legacy_mode_misses_boundary(self):
        """양성 통제: tz=None(sf-3 동작)은 절입 직전 1시간 안 한국 출생을 다음 달로 둔다."""
        r = next(x for x in _rows("jeol.csv") if x["year"] == "2000" and x["name"] == "입춘")
        utc = dt.datetime.strptime(r["utc"][:16], "%Y-%m-%dT%H:%M").replace(tzinfo=dt.timezone.utc)
        local = (utc - dt.timedelta(minutes=20)).astimezone(SEOUL).replace(tzinfo=None)
        new, _ = eight_chars(local.year, local.month, local.day, local.hour, local.minute)
        old, _ = eight_chars(local.year, local.month, local.day, local.hour, local.minute, tz=None)
        self.assertEqual(_to_kr(new.getMonthZhi()), "축")
        self.assertEqual(_to_kr(old.getMonthZhi()), "인")


class TestDailyGanji(unittest.TestCase):
    """일진 1,985일(37일마다): 양력 → 일주는 정답지와 같은가 + 음력 차이 경고."""

    def test_day_pillar(self):
        bad = []
        for r in _rows("daily_sample.csv"):
            y, m, d = (int(x) for x in r["date"].split("-"))
            if y < 1902:
                continue
            p = extract_features(y, m, d, None)["pillars"]["일주"]
            if p != r["ganji"]:
                bad.append((r["date"], p, r["ganji"]))
        self.assertEqual(bad, [])

    def test_lunar_python_is_not_korean_lunar_calendar(self):
        """경고 고정: lunar_python의 음력은 중국 음력이라 한국(KASI) 음력과 일부 달이 하루씩 어긋난다.
        (전체 1902–2049 실측: 54,057일 중 1,948일 = 3.6%, 58개 해 — docs/research/saju_time_and_adoption_20261207.md)
        ⇒ 카카오 음력 생일 → 양력 변환에 lunar_python을 쓰면 안 된다(일주가 하루 틀어짐). KASI 표로 바꾼다.
        이 시험이 실패하면(어긋남 0) 라이브러리가 바뀐 것이니 문서를 다시 본다."""
        from lunar_python import Solar
        mismatch = 0
        for r in _rows("daily_sample.csv"):
            y, m, d = (int(x) for x in r["date"].split("-"))
            if not 1902 <= y <= 2049:
                continue
            L = Solar.fromYmd(y, m, d).getLunar()
            got = f"{L.getYear():04d}-{abs(L.getMonth()):02d}-{L.getDay():02d}"
            if got != r["lunar"] or ((L.getMonth() < 0) != (r["lunar_leap"] == "1")):
                mismatch += 1
        self.assertGreater(mismatch, 0)


class TestWallClockForDayHour(unittest.TestCase):
    def test_day_pillar_not_shifted_after_midnight(self):
        """0시 30분 출생: 일주는 벽시계 날짜 그대로(통째로 UTC+8로 바꾸면 전날로 밀린다)."""
        a = extract_features(2000, 6, 15, 0)
        b = extract_features(2000, 6, 15, 12)
        self.assertEqual(a["pillars"]["일주"], b["pillars"]["일주"])

    def test_hour_branch_uses_wall_clock(self):
        self.assertEqual(extract_features(2000, 6, 15, 0)["pillars"]["시주"][1], "자")


class TestUncertainMonth(unittest.TestCase):
    def test_jeol_day_without_hour_is_flagged(self):
        # 2000-02-04 입춘(KST 21:40) — 시를 모르면 년·월주 모두 두 후보
        f = extract_features(2000, 2, 4, None)
        self.assertEqual(set(f["pillars_uncertain"]), {"년주", "월주"})
        self.assertEqual(f["pillars_uncertain"]["월주"][1][1], "인")

    def test_ordinary_day_not_flagged(self):
        self.assertEqual(extract_features(2000, 2, 10, None)["pillars_uncertain"], {})

    def test_known_hour_not_flagged(self):
        self.assertEqual(extract_features(2000, 2, 4, 23)["pillars_uncertain"], {})


if __name__ == "__main__":
    unittest.main()
