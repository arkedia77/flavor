# /doctor prompt-audit — flavor (2026-12-06, 1회차 · ① 점검만)

| 칸 | 값 |
|---|---|
| 읽은 가이드 판 | 번들 `claude-api` 스킬 **2.1.296** `shared/prompt-audit.md` · 237줄 · 49,344B · sha256 `1a50ec950f9c…` · 전문 읽음 |
| 설치 CLI 판 | `claude --version` = **2.1.299** (가이드 판 ≠ CLI 판) |
| 돌린 모델 | claude-opus-5-5 |
| 실행 꼴 | 슬래시 명령은 치지 않았다. Skill 도구로 가이드를 열어 Step 0–6을 손으로 수행했다. Step 7(행동 시험)은 건너뜀(DISTRIBUTION_v1 §2). 서브에이전트 0. |
| 계기 | admin `flavor_admin_20261206_060008` (kee 160427 웨이크). ⚠ 표에 적힌 「kee 전날 상기 1통」은 flavor 수신함에 오지 않았다(processed 포함 doctor 통 0건). |

## Step 0. 범위·대상 모델 (가정)
- **범위** = `olive:~/projects/flavor/CLAUDE.md` 1개(169줄 · 9,745B). 세션이 실제로 로드하는 파일이다.
  - 뺀 것: `olive:~/.claude/CLAUDE.md`(머신 공통층 = admin 소유), `agent-comm:projects/flavor/CLAUDE.md`(로드 안 되는 사본), 메모리 색인(`~/.claude/projects/…/memory/MEMORY.md`). 이들이 가리키는 경로는 존재만 확인했다.
- **대상 모델** = 이 점검을 돌린 모델(claude-opus-5-5). 이 파일은 코딩 에이전트 설정 파일이라 그 에이전트가 읽는다.

## Step 1. 목록
- 지시 파일 1(위). 이 파일이 import하는 파일은 없다.
- 요청 조립 코드·도구 정의 = 이 범위에 없음 ⇒ Group 3·4 해당 없음.

## Step 2. 출처 (git blame 요지)
- 2026-03-12 원본(arkedia77): 서비스 URL, 역할 분리 표, 폴더 구조, 절대 규칙 3의 「60건」, 배포 절.
- 2026-07-10(arkedia77): 목적·최종 수정·엔진 버전·핵심 원칙.
- 2026-09-11~12(flavor): 이사·DB 실경로 정정·계측 정직성.
- 2026-10-31(flavor): 노션 정본 포인터. 2026-11-24(flavor): 클론 줄(6f1f73c).

## 요약
가장 영향이 큰 것은 **같은 파일 안에서 서로 다른 말을 하는 두 곳**이다.
- 배포 절(L157–163, 3/12)은 서버를 `mushin@mac-mini`로 적는데, 9/12에 고친 DB 규칙(L111–112)은 배포 위치를 `leoserver:/home/leo/apps/flavor`(systemd 근거)로 적는다. 역할 분리 표(L41–42)도 3/12의 「mukl = 서버 배포·DB 관리」를 그대로 둔다.
- 절대 규칙 3(L100)은 「기존 60건 정상 동작 보장」을 말하는데, 같은 절(L106)은 그 근거가 8/14 리셋으로 사라졌다고 적는다.
- 그리고 L15 「최종 수정 2026-07-10」은 그 뒤 수많은 개정(최근 11-24)과 어긋난다.

건수: Group 1 = 0(높음·중간) / flag 1 · Group 2 = 높음 3 · 중간 1 · 낮음 3 · Group 3·4 = 해당 없음.

## Step 5. 지적 (확신 높은 순)

| # | 위치 | 원문 | 패턴 | 왜 낡았나 | 확신 | 처분 안 |
|---|---|---|---|---|---|---|
| 1 | CLAUDE.md:15 | `**최종 수정**: 2026-07-10` | G2 변동 사실 · 시간 민감 | git log상 이 파일은 07-10 뒤에도 여러 번 고쳐졌다(09-11 0e8ebe30, 09-12 5529f8a9, 10-31 7cb08229, 11-24 6f1f73c). 저장소가 반박함 | 높음 | remove(날짜는 git이 가짐) |
| 2 | CLAUDE.md:100 vs :105–107 | L100 「/result/<id> URL 기존 60건 정상 동작 보장」 / L106 「당시 근거였던 「기존 60건 호환」은 8/14 리셋으로 소멸」 | G2 파일 안 상충 | 같은 파일이 60건 보장을 규칙으로 두면서, 그 60건이 리셋으로 없어졌다고 적는다. blame상 L106(8/15 이후)이 새것 | 높음 | rewrite L100 → 「`/result/<id>` 결과 링크는 계속 열려야 한다(이미 공유된 링크 보호)」 — 보장 자체는 유지, 낡은 건수만 뺌 |
| 3 | CLAUDE.md:157–163 vs :111–112 | L160 「서버: mushin@mac-mini」 / L111–112 「서버 실 DB = leoserver:… (근거=systemd Environment=DB_PATH=. 배포 위치도 leoserver:/home/leo/apps/flavor)」 | G2 파일 안 상충 | 두 곳이 배포 서버를 다르게 적는다. blame상 L111–112(09-12, 실측 근거 표기)가 새것 | 높음(상충 자체) | **flag** — 어느 쪽이 현재인지는 원격 실물이라 이 점검에서 재지 않았다(가이드: 저장소 밖 경로는 probe 안 함). 서버 사실 확인은 admin/mukl 쪽 |
| 4 | CLAUDE.md:39–43 | 「mukl (Mac mini 서버) · 서버 배포(git pull + restart) · DB 관리(실 서버 DB)」 | G2 파일 안 상충(3번과 같은 뿌리) | 09-12 정정(L111–116)이 「mushin 쪽 DB 파일은 3월 사본, 라이브 아님」이라 적었는데 역할 표는 mukl을 실 서버 DB 관리자로 둔다 | 중간 | flag(3번과 함께 확인 뒤 한 번에) |
| 5 | CLAUDE.md:27 | 「정본 = Notion 「사주 마케팅 정본 — 원천 학습 재시작」(`40a76e47…`)」 | G2 변동 사실 | 그 페이지의 현재 제목은 「flavor 정본 — 네 레이어 설계 + 사주 원천 학습 (최종 갱신 2026-11-04)」(11-24 이 세션 fetch). ID는 맞음. 저장소 밖 근거라 낮춤 | 중간 | rewrite → 「정본 = Notion flavor 정본(`40a76e47daa381e4b02ed8aeb0afd003`)」 — 제목 대신 ID로만 가리킴 |
| 6 | CLAUDE.md:50–81 | 폴더 구조 트리 | G2 변동 사실 | 적힌 경로는 전부 실재(확인). 다만 `engines/coldstart.py`·`engines/source.py`·`api/auth.py`·`api/admin.py`·`api/authz.py`가 빠졌다. 빠진 것은 반박이 아니라 누락 | 낮음 | flag |
| 7 | CLAUDE.md:140 | 「세션이 로드하는 건 `~/.claude/CLAUDE.md`(공통) + 이 파일 둘뿐」 | G2 변동 사실 | 하네스는 메모리 색인 `MEMORY.md`도 매 세션 싣는다. 「CLAUDE.md는 둘뿐」이라는 뜻이면 맞다 | 낮음 | flag |
| 8 | CLAUDE.md:113–116, 142, 153–155, 106–107 | 정정 경위·자기 실패 서술(과거형, 날짜) | G2 이력 서사 | 규칙의 권위는 경위가 아니라 처방에 있다는 패턴에 걸린다. 그러나 이 줄들은 **정직성·계측 줄**이고 LEO/kee 판정 꼬리표가 붙어 있다 ⇒ 채택 규칙 2로 자동 반려 | 낮음 | flag(손대지 않음) |
| 9 | 파일 전체 | ★·⛔·굵게 밀도 | G1a 압박 언어 | 표시가 많아 정보가 묽어질 수 있다. 그러나 ⛔ 줄은 금지·안전 줄이고(규칙 2·보정 메모 4), 근거 문장이 붙어 있다 | 낮음 | flag(손대지 않음) |

확인함(지적 아님): L6 `~/projects/agent-comm-plume`·L131 수신함 경로 · L135 `CHANNEL_RULES.md` · L141 `projects/flavor/CLAUDE.md` · L147 `context-memory-kit-v01.md` · L2 `iterm_config.json`의 `migration_note_20260911`(2회 등장) 존재. L16 `ENGINE_VERSION = "0.2"` 일치. L23 게이트 가중치 전부 0.0 일치. L68 라우트 `/`·`/survey`·`/result/<id>`·`/ab`·`/swipe`·`/compare`·`/health` 실재. L103 `dedupe_persons()` 실재. L126 `KAKAO_LOGIN_ENABLED`는 키 유무로 계산(코드 일치, 운영 값은 미측정).
⚠ 이번에 안 나온 것을 「문제없음」으로 적지 않는다(같은 파일을 다시 돌리면 지적이 달라질 수 있음).

## Step 6. 제안 diff (높음·중간 중 flag 아닌 것만 · 적용 전)

```diff
@@ 지적 1 @@
-**최종 수정**: 2026-07-10
```

```diff
@@ 지적 2 @@
-- /result/<id> URL 기존 60건 정상 동작 보장
+- `/result/<id>` 결과 링크는 계속 열려야 한다(이미 공유된 링크 보호)
```

```diff
@@ 지적 5 @@
-   ★마케팅 방법론 **정본 = Notion 「사주 마케팅 정본 — 원천 학습 재시작」(`40a76e47daa381e4b02ed8aeb0afd003`)**.
+   ★마케팅 방법론 **정본 = Notion flavor 정본(`40a76e47daa381e4b02ed8aeb0afd003`)**.
```

## ② 채택 후보 → ③ 팀장(kee) 확인 대기
- 채택 후보 3: #1(L15 삭제) · #2(L100 문구) · #5(L27 문구).
- 반려·보류 6: #3·#4(원격 사실 — 이 점검에서 대조 불가, 서버 담당에 1줄) · #6·#7(낮음) · #8·#9(규칙 2 — 정직성·금지 줄).
- 이 단계에서 CLAUDE.md 수정 0.

## 처분 (④)
- 채택 = #1·#2·#5(후보와 같음, 문구 그대로) · 근거 = `flavor_kee_20261206_060839`.
- ⛔ 표시가 빠진 줄 0(바꾼 세 줄에 ⛔ 없음).
- `l0_measure` ⓐ1 9,745 → 9,708B(−37B). 초과 161.8%는 기존 감수분(kee 8/12), 이번에 늘지 않음 · ⓐ2 OK.
- #3·#4는 admin이 flavor에 배포 서버 현재 값을 직접 1줄 주면 다음 회차에 고친다.
- (추가) #3·#4: admin `flavor_admin_20261206_060953` 실측(12-06 06:1x) = 배포 서버 **leoserver**(systemd flavor.service · /home/leo/apps/flavor), mukl에는 flavor 프로세스 없음 ⇒ L37 역할표 「mukl (Mac mini 서버)」 → 「leoserver (서버)」, L157 「서버: mushin@mac-mini」 → 「서버: leoserver · /home/leo/apps/flavor」. ⓐ1 9,708 → 9,723B(+15B, 오늘 시작 9,745B보다 작음). 근거 줄 L111–112는 그대로.
