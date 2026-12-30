# 채용 공고 기반 이력서 갭 분석 & 면접 대비 팀

**데모:** https://my-agent-team-ten.vercel.app (왼쪽에서 "저장된 비교 결과"를 고르면 실행 없이 결과를 볼 수 있다)

LangGraph로 만든 오케스트레이터-워커 에이전트 팀이다. 설계와 비교 결과는 [REPORT.md](REPORT.md)에 있다. REPORT.md에는 사전 조사가 없는 1차 비교와 조사를 넣은 2차 비교가 모두 있다.

**흐름:** 사전 조사 → 기획 → 워커(동시) → 점검(걸린 워커만 한 번 재작업) → 종합

## 실행

Python 3.11 이상이 필요하다.

```powershell
pip install -r requirements.txt
Copy-Item .env.example .env   # .env 에 OPENAI_API_KEY 를 넣는다
streamlit run app.py          # 데모 화면
python -X utf8 compare.py     # 입력 4개를 2회씩 팀과 단일로 비교 (API 비용이 크다)
python -X utf8 compare.py --no-research      # 사전 조사 없이 비교 (REPORT.md 의 1차 비교)
python -X utf8 compare.py --demo-fake        # 가짜 인용을 넣어 점검 시연
python -X utf8 -m unittest tests.test_team tests.test_research tests.test_ui   # API 없이 테스트
```

## Vercel 배포

`server.py`가 Streamlit 앱을 ASGI 앱으로 내보내고, `pyproject.toml`의 `[tool.vercel]`이 이 파일을 진입점으로 가리킨다. 저장소를 Vercel에서 불러온 뒤 환경 변수에 `OPENAI_API_KEY`를 넣는다. 키가 없어도 저장된 결과는 볼 수 있다. 무료 요금제에서는 연결이 5분마다 끊길 수 있다.

## 공고 URL로 불러오기

화면에 공고 URL을 넣고 **불러오기**를 누르면 본문이 공고 입력칸에 채워진다. 메뉴나 광고가 섞였는지 확인하고 고친 뒤 실행한다. 공고를 직접 붙여 넣어도 된다.

로그인, 봇 차단, 자바스크립트 화면은 우회하지 않는다. 자격 요건을 찾지 못하면 이유를 알려 주고, 입력칸은 바꾸지 않는다. 2026-12-30에 시험한 결과는 아래와 같다. 같은 사이트라도 공고마다 다를 수 있다.

| 사이트 | 결과 |
| --- | --- |
| 원티드, 사람인, 직행, Ashby | 읽음 |
| 게임잡 | 실패: 상세 내용이 별도 화면에 있어 자격 요건이 비어 있음 |
| 잡코리아 | 실패: 페이지에 상세 내용이 없음 |
| 컬처잡 | 실패: 시험한 공고에 자격 요건이 없음 |
| LinkedIn, Indeed (검색 목록) | 실패: 자동 접근을 막음. 개별 공고는 시험하지 않음 |
| Lever, Greenhouse | 확인 못 함: 시험한 공고가 모두 마감됨 |

## 사전 조사

분석 전에 공고만 읽고 웹을 조사한다. 비슷한 공고의 요구 사항, 주요 기술의 기대 수준을 찾고, 공고에 회사 이름이 있으면 회사와 제품도 찾는다.

- **상한:** 질문 5개, 추가 조사 1회(질문 3개까지), 검색은 모두 합쳐 8번이다. `core.py`에서 코드로 막는다.
- **개인정보:** 이력서는 조사 단계에 전달하지 않는다.
- **출처:** 실제 검색 결과에 있던 URL만 남긴다. 다만 요약이 원문과 맞는지까지 코드가 확인하지는 않으므로, 중요한 내용은 링크를 열어 확인한다.
- **쓰임:** 요구 수준을 이해하고 보완 계획을 세울 때 쓴다. 지원자의 경험은 이력서 원문 인용으로만 인정한다.
- **실패:** 자료를 못 찾은 질문은 "자료 없음"으로 남긴다. 조사 전체가 실패해도 분석은 계속하고, 화면과 보고서에 표시한다.
- **비교:** 조사는 한 번만 하고 같은 결과를 팀과 단일에 준다. 조사에 든 토큰과 시간은 따로 표시한다.

실행 예시는 [output/research_demo_unreal_ta_team.md](output/research_demo_unreal_ta_team.md)에 있다. 비교 결과는 `입력_research_회차` 이름으로 저장하므로 기존 `입력_회차` 파일을 덮어쓰지 않는다.

## 파일

| 파일 | 하는 일 |
| --- | --- |
| `data/` | 가상 공고와 이력서, 사람이 나눈 분업, 정답 판정 |
| `core.py` | 출력 형식, 상한, 개인정보 가리기, 코드 점검 |
| `agents.py` | 프롬프트와 LLM 호출 |
| `jd_fetch.py` | 공고 URL에서 본문을 줄바꿈째로 읽기 |
| `research.py` | 사전 조사: 동시 검색, 추가 조사, 출처 확인 |
| `search.py` | 무료 DuckDuckGo 검색 도구 (API 키 불필요) |
| `graph.py` | 조사, 기획, 워커, 점검, 종합 그래프 |
| `baseline.py` | 같은 조건의 단일 에이전트 |
| `compare.py` | 지표 계산과 비교 |
| `app.py` | 데모 화면 |
| `ui.py` | 데모 화면의 배지, 카드, 표 |
| `server.py`, `pyproject.toml`, `uv.lock` | Vercel 배포용 진입점과 설정 |
| `output/` | 실행 기록, 결과물, 화면 캡처 |
