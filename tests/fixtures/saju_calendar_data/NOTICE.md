# saju-calendar-data 발췌 (시험 정답지)

- 출처: mtgmtg1/saju-calendar-data — https://github.com/mtgmtg1/saju-calendar-data (commit `5fe1ab6f3d46`, 2026-10-05)
- 라이선스: **CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/) — 출처 표기 조건으로 상업 이용 포함 허용.
- 원 자료의 근거: 절입 시각은 분 단위 천문 계산값, 음력은 2049년까지 한국천문연구원(KASI) 음양력 자료.
- 원본 sha256: `solar-terms-1900-2100.csv` f8bc5c30b57aac98… · `daily-ganji-1900-2100.csv` 47860499ec5f3e90…
- **변경**: `jeol.csv` = 절(節) 행만, 열 4개(year·name·utc·month_branch). `daily_sample.csv` = 37일마다 1행, 열 4개(date·ganji·lunar·lunar_leap). 값은 고치지 않았다.
- 쓰는 곳: `tests/test_saju_time.py` (flavor 엔진 만세력 대조, 2026-12-07).
