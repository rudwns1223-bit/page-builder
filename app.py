"""
강사 페이지 빌더 Pro v14 — 실무용 정리판
[v28] 원고 그대로 — 특장점 원고(.docx 업로드·붙여넣기)의 섹션 구조(히어로·강의/교재 특장점·강조 문장·추천 대상·DAY 표)를 읽어 문장 그대로 섹션으로 옮김, AI는 빈 칸만 · DAY별 커리큘럼 표 · 히어로 비교 카드 클릭 즉시 적용 · 새 히어로 선택 오류 수정 · AI 문체 규칙과 반복 단어 검수
[v27] 딸깍 SB — 원고 붙여넣기 → 칸 자동 채우기 → 컨셉 자동 발굴(시기·강좌·이벤트 상황 3안) → 컨셉 스킨(컨셉 컬러·로고 서체·모티프·세로 고스트 글자·손글씨 메모·컨셉 라벨) → 시그널형·포스터형 히어로 → 마이맥 전용 모듈 11종(사은품 박스·플레이어·일정표·DAY 구성·버전 비교·교재 패널·혁신 포인트·상품 행·쇼케이스·참여 방법·경품) + 새 레이아웃 5종 → 표지·섹션별 기획 메모가 붙은 SB
[v26] 원클릭 전체 페이지 제작(목적 분석→섹션 선정·순서→테마→히어로→섹션별 레이아웃→문구→검수), 섹션별 레이아웃 변형 13종×2~3개 자동 배치(같은 모양·3단 카드 반복 방지, 밝음/어둠 리듬), 대비 자동 보정(테마 안전색 + 브라우저에서 글자별 실제 배경 검사·보정), 검수에 가독성·레이아웃 반복 항목
[v25] Pro 화면 정리 — 예전 테마 작업은 마이맥 테마로 자동 전환, 'KV 이미지형' 히어로(문구 위치·초점·강사 사진 선택), 올린 이미지에 맞춘 히어로 자동 추천, 배경 위 글자 가독성·배경 있는 사진 가장자리 처리, 단계 내비·이모지 없는 화면, 실무 적용 안내 · 결과물 쓰는 법
[v24] 🛠 PR 페이지 빌더 Pro(단계별) — 6단계 작업 화면(설정→자료→구조→디자인·문구→검수→출력), 상단 고정 바(자동 저장·실행 취소/다시 실행·PC/태블릿/모바일·SB·HTML), 자료함, 목적별 추천 구성, 드래그 순서, 히어로 썸네일 8종·실제 비교, 문구별 AI 후보·잠금, 섹션별 톤/크기/정렬/이미지, 브랜드 컬러, 자동 검수, 프로젝트 저장·버전 · API 키는 ⚙️ 설정으로 분리
[v23] ✨ 시안형: MM 디자인 시스템 6종(실제 대성마이맥 강좌 페이지 문법 — 키비주얼 히어로·프레임 로고·누끼 사진, 가운데 2줄 제목, 표형 커리큘럼, 가격 바 구매 박스, 플로팅 배너)이 기본 · 강좌명 말장난 문구 차단 · 마이맥 카피 문법 · 고급 스타일 옵션 접기
[v22] ✨ 시안형: NX 디자인 시스템 4종(스위스 타이포·호라이즌 글로우·페이퍼 매거진·벤토 컬러) — 상위 웹사이트 패턴(대형 활자, 글래스 내비, 벤토 그리드, 스티키 스크롤, 인덱스 리스트, 아치 프레임, 키워드 궤도)
[v21] ✨ 시안형: 아트 디렉션 테마 4종(색·서체·장식·히어로·섹션 톤을 한 세트로) — 부품을 무작위로 섞지 않고 한 테마로 통일 / 영문 가짜 제목 → 작은 라벨 / 원고 문장 우선
[v20] ✨ 시안형: 자리 채움용 도형·구슬 전부 제거 / 이미지 없으면 이미지 레이아웃 자동 제외 / 장식 기본 끔 / 히어로 정리 / 떠 있는 메뉴 기본 제외
[v19] ✨ 시안형: 강좌명 워드마크 고정(영문 번역 금지) / 과목별 용어 검사(국어에 영어 용어 금지) / 사진 없을 때 히어로 자동 제외 / 처음엔 추천 섹션만 켜기 / 지시문 누출·어미 혼용 정리 / 네이비+라임 팩
[v18] ✨ 시안형: 실제 PR 페이지 화면 분석 반영 — 히어로 18종 / 섹션 레이아웃 추가(후기 말풍선 벽·별점 띠, 연도 타임라인, 실적 띠, 떠 있는 메뉴, 괄호 띠) / 고민→해결 계단 · 강점 배지 · 강사 편지
[v17] ✨ 시안형: 히어로 12종 / 새 섹션(바로가기 카드·이력·숫자 실적·후기 캐러셀·3단계 흐름·클로징) / 매번 다른 카피 기법·히어로·레이아웃 자동 순환
[v16] ✨ 시안형: SB 모드(섹션 번호표·빈 자리 표시) / 스크롤 효과 / 흐르는 키워드 띠 / 카피 톤 / 챕터 자동 번호 / 검수 패널 / 사진 저장 버그 수정
[v15] ✨ 시안형: CMS 삽입용 코드(CSS 범위 제한·이미지 자리표시) / Pretendard 기본 서체 / 고정 메뉴바 / 수강 대상 섹션 / 상투어 금지 강화
[v14] ✨ 시안형: 모든 섹션을 먼저 펼쳐 놓고 순서·표시를 직접 고르기 / 핵심 문구 후보 3개 + 디렉터 선택(카피 워크숍)
[v10] ✨ 시안형 PR 페이지 모드: 컨셉 키트 + 블록 구성 + 스타일 팩 (실제 PR 시안 문법)
[v9] 📝 강좌 특징 HTML 모드 추가: 원고 → 관리자 페이지용 인라인 CSS HTML(.txt) + 미리보기(.html)
[문구]
- 날짜는 코드가 계산(기준 수능·시즌). D-day 숫자는 100일 이내 + 사이드바 허용 시에만
- 실제 대성마이맥 PR 페이지 문법(킥커 → 워드마크 → 설명 / 학생 장면형 헤드라인)으로 프롬프트 재작성
- 생성 후 품질 검사(근거 없는 날짜·수치·상투어) → 위반 필드만 1회 자동 재작성
- gpt-oss 모델 파라미터 버그 수정(그동안 매번 실패하고 백업 모델로 넘어가던 문제)
[디자인]
- 한글 Pretendard 통일, 테마 폰트는 워드마크·영문 라벨 전용
- 랜덤 레이아웃·마키·워터마크·사선 구분선·플로팅 버튼 제거 → 고정된 섹션 리듬
- 히어로 키비주얼(교재 누끼) 업로드, OT 영상, 유의사항 섹션, 실제 후기 교체 편집기
"""
import streamlit as st
import requests
import json, re, time, random, unicodedata, base64

st.set_page_config(
    page_title="강사 페이지 빌더 Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════
# SESSION STATE
# ══════════════════════════════════════════════════════
_D = {
    "api_key": "", "concept": "acid", "custom_theme": None,
    "metaphor": "",
    "instructor_name": "", "subject": "영어",
    "purpose_label": "",
    "purpose_type": "신규 커리큘럼", "target": "고3·N수",
    "custom_copy": None, "bg_photo_url": "",
    "active_sections": ["banner","intro","why","curriculum","cta"],
    "ai_mood": "", "inst_profile": None, "last_seed": None,
    "custom_section_on": False, "custom_section_topic": "",
    "uploaded_bg_b64": "",
    "pixabay_key": "", "bg_cache": {}, "preview_key": 0,
    "copy_tone": "담백·확신 (기본)",
    "page_angle": "자동 (AI가 선택)",
    "target_year": None,          # None이면 오늘 날짜로 자동 계산
    "allow_dday": False,          # D-day 숫자 표기 허용 (100일 이내 + 공식 일정일 때만 의미 있음)
    "fx_on": False,               # 파티클·글리치 등 배경 효과
    "kv_img_b64": "",             # 히어로 키비주얼(교재 표지·누끼 이미지)
    "notice_text": "",            # 유의사항
    "event_info": "",             # 이벤트 기간·발표일 등 (AI가 날짜를 지어내지 않도록)
    "_concept": None, "_last_ctx": "",
    "history": [],
    "course_info": "",
    "textbook_info": "",
    "course_copy": None,
    "textbook_copy": None,
}
for _k, _v in _D.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v

if not st.session_state.api_key:
    try:
        st.session_state.api_key = st.secrets.get("GROQ_API_KEY", "")
        if not st.session_state.pixabay_key:
            st.session_state.pixabay_key = st.secrets.get("PIXABAY_API_KEY", "")
    except Exception:
        pass

# ══════════════════════════════════════════════════════
# 상수
# ══════════════════════════════════════════════════════
GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
# ══════════════════════════════════════════════════════
# [v8] 카피 어조 · 기획 앵글 · 스타일 가이드
#  - 예전 COPY_TONES/FEW_SHOT_EXAMPLES를 통째로 교체한 블록입니다.
#  - 핵심: '하지 마라' 예시를 길게 나열하지 않고(모델이 오히려 따라 씀),
#          실제 대성마이맥 PR 페이지의 문법을 '이렇게 써라'로만 보여줍니다.
# ══════════════════════════════════════════════════════
GROQ_MODELS = [
    "openai/gpt-oss-120b",   # 메인 — 품질 좋음
    "openai/gpt-oss-20b",    # 보조 — 더 빠름
    "qwen/qwen3.8-27b",      # 백업
    "qwen/qwen3.6-27b",      # 구버전 백업 (없으면 자동으로 건너뜀)
]

COPY_TONES = {
    "담백·확신 (기본)": "존댓말. 짧고 단정한 문장. 과장 형용사 대신 학생이 겪는 장면과 이 강좌가 바꾸는 것을 담담하게 말한다. 확신은 단어가 아니라 구체성으로 보여준다.",
    "친근한 선배": "부드러운 존댓말(~해요). 학생이 실제로 하는 말을 그대로 옮겨 공감을 연다. 위로·응원 대신 '그럴 땐 이렇게' 식의 실용적인 다음 문장으로 잇는다.",
    "프리미엄·절제": "수식어를 최소화한 명사형·단문. 영문 eyebrow와 여백을 살리는 톤. 감탄문과 느낌표 금지.",
    "위트·트렌디": "말맛 있는 짧은 문장과 가벼운 반전. 유행어·밈은 페이지 전체에서 1개 이하. 과목 내용의 정확성은 그대로 유지.",
}

PAGE_ANGLES = {
    "자동 (AI가 선택)": "",
    "문제 → 해결": "THE PROBLEM(학생이 막히는 지점 진단) → THE SOLUTION(이 강좌의 원리) → 커리큘럼 → 수강 대상 순서로 설득한다.",
    "컨셉 메타포": "강좌명에서 비유 하나를 뽑아 히어로부터 CTA까지 그 이미지로 이야기를 끌고 간다. (예: 계단, 달의 위상, 응축과 폭발)",
    "시즌 선언": "지금 시기(아래 [시기 정보])에 학생이 해야 할 일을 선언하고, 그 일을 이 강좌가 맡는다는 구조로 쓴다.",
    "Old vs New": "학생이 지금 쓰는 방식(Old)과 이 강좌의 방식(New)을 대비시킨다. 대비 축은 하나만 쓴다.",
}

STYLE_GUIDE = """
[실제 대성마이맥 PR 페이지의 문법 — 이 문법을 따른다. 예시 문장을 그대로 베끼지는 말 것]

1) 히어로는 3단 구조: '킥커 한 줄' → 강좌명 워드마크 → '설명 1~2줄'
   - 킥커: 이 강좌가 무엇인지 비유로 정의한다.
       "1년을 담은 마지막 한 방울의 엑기스" / "감독해의 불안을 확신으로 바꾸는"
   - 워드마크: 강좌명을 그대로. 동사를 붙여 문장으로 만들지 않는다.
   - 설명: 무엇을, 누구에게, 어떻게. 숫자는 입력 정보에 있을 때만.
       "노베이스를 위한 100문장, 10일 완성" / "수능 영어의 본질은 번역이 아니라 [[논리]]입니다."

2) 섹션 헤드라인은 학생이 실제로 하는 말이나 겪는 장면이다. 질문 또는 단정, 한두 줄.
       "단어도 알고 해석도 되는데 왜 풀어내지를 못할까?"
       "시험장에서 눈앞이 [[흐려지는]] 경험"
       "열심히 하는데 제자리걸음인 것 같나요?"
   서브카피는 그 장면의 원인을 짚는 진단 한 문장.
       "단어는 아는데 문장이 튕겨 나간다면, 지금 '번역'을 하고 있는 것입니다."

3) 강조: 헤드라인 하나에 핵심어 딱 하나만 [[ ]]로 감싼다. (렌더러가 포인트 컬러로 칠함)

4) 영문 eyebrow: THE PROBLEM / THE SOLUTION / ROADMAP / PHILOSOPHY / OFFICIAL TRAILER 처럼
   2~3단어 영문 대문자. 문장형 영어 금지.

5) 컨셉 메타포는 하나만 정하고 히어로~CTA까지 일관되게 쓴다.
   (KEY STEP=계단, 매달 KISS=달의 위상, KISS LOGIC=오컴의 면도날, KISSENCE=응축과 폭발)

6) 말투: 존댓말이 기본. 한 문장에 한 가지 정보. 형용사보다 동사와 장면.
   카드 설명은 '학생 상황 한 문장 + 이 강좌가 바꾸는 것 한 문장'.

7) 쓰지 않는 표현: '체계적인', '최고의', '함께라면', '~의 비밀', '비법 공개', '여정', '첫걸음',
   '잠재력', '한계를 넘어', '~하는 당신', '지금 바로 시작하세요'(단독).
   확인되지 않은 숫자(합격자 수, 만족도 %, 'n등급→1등급', 'n주 만에') 금지.
"""

# ══════════════════════════════════════════════════════
# [v8] 수능 일정 · 시즌 계산 — 'D-100 남발'의 근본 해결
#  - 날짜는 AI가 지어내지 않고 파이썬이 계산합니다.
#  - D-day 숫자는 (1) 공식 일정이 확정돼 있고 (2) 100일 이내이고
#    (3) 사이드바에서 'D-day 표기 허용'을 켰을 때만 프롬프트에 들어갑니다.
#  - 일정이 새로 발표되면 아래 표에 한 줄만 추가하세요.
# ══════════════════════════════════════════════════════
import datetime as _dt
KST = _dt.timezone(_dt.timedelta(hours=9))

SUNEUNG_SCHEDULE = {   # key = 학년도
    2027: {"exam": _dt.date(2026, 11, 19), "mock6": _dt.date(2026, 6, 4), "mock9": _dt.date(2026, 9, 2)},
    2028: {"exam": _dt.date(2027, 11, 18), "mock6": None, "mock9": None},
}

def kst_today() -> _dt.date:
    return _dt.datetime.now(KST).date()

def exam_date_for(year: int):
    """학년도 → (수능일, 추정여부). 표에 없으면 11월 셋째 목요일로 추정."""
    if year in SUNEUNG_SCHEDULE:
        return SUNEUNG_SCHEDULE[year]["exam"], False
    d = _dt.date(year - 1, 11, 1)
    first_thu = d + _dt.timedelta(days=(3 - d.weekday()) % 7)
    return first_thu + _dt.timedelta(days=14), True

def default_target_year(today=None) -> int:
    """오늘 기준 '지금 만드는 페이지'가 겨냥할 학년도.
    수능 2주 전부터는 다음 학년도 신규 시즌 페이지를 만든다고 보고 다음 해로 넘깁니다."""
    today = today or kst_today()
    y = today.year + 1
    for _ in range(3):
        exam, _est = exam_date_for(y)
        if (exam - today).days > 14:
            return y
        y += 1
    return y

def get_season(year=None, today=None) -> dict:
    today = today or kst_today()
    year = year or st.session_state.get("target_year") or default_target_year(today)
    exam, estimated = exam_date_for(year)
    days = (exam - today).days
    if days > 300:
        label, guide = "신규 시즌 오픈기", (f"직전 수능이 막 끝났고 {year}학년도 커리큘럼을 처음 공개하는 시기. "
                       "'새 기준', '1년의 설계', '첫 단추'처럼 시작과 설계를 말한다. 수능 임박·마지막 기회 같은 말은 맞지 않다.")
    elif days > 240:
        label, guide = "겨울방학·개념 완성기", "방학 동안 기초와 개념의 틀을 잡는 시기. 3월 학평 전에 공부 방식을 세팅한다."
    elif days > 170:
        label, guide = "1학기·6월 모평 준비기", "3월 학평으로 위치를 확인했고, 6월 모평을 향해 방향을 점검하는 시기."
    elif days > 140:
        label, guide = "6월 모평 전후", "평가원 첫 실전. 결과를 점검하고 하반기 전략을 세우는 시기."
    elif days > 80:
        label, guide = "여름방학·실전 전환기", "개념에서 실전으로 넘어가는 시기. 약점 보완과 기출 심화."
    elif days > 60:
        label, guide = "9월 모평 전후", "마지막 평가원 모의고사. 파이널 진입 직전."
    elif days > 0:
        label, guide = "파이널", "새로운 것을 더하기보다 압축·정리하는 시기."
    else:
        label, guide = "수능 이후", "수능이 끝난 시기."
    dday_possible = (not estimated) and 0 < days <= 100
    dday_on = dday_possible and bool(st.session_state.get("allow_dday", False))
    return {"year": year, "exam": exam, "estimated": estimated, "days": days,
            "label": label, "guide": guide, "today": today,
            "dday_possible": dday_possible, "dday_on": dday_on,
            "dday_str": f"D-{days}" if dday_on else ""}

def season_prompt_block() -> str:
    s = get_season()
    exam_txt = f"{s['exam'].year}년 {s['exam'].month}월 {s['exam'].day}일" + (" (추정)" if s["estimated"] else "")
    lines = [
        "[시기 정보 — 파이썬이 계산한 사실. 이 블록 밖의 날짜·기간 숫자는 만들지 말 것]",
        f"- 오늘: {s['today'].isoformat()}",
        f"- 대상: {s['year']}학년도 수능 ({exam_txt}). 교재·강좌 연도 표기는 '{s['year']}'.",
        f"- 지금 시즌: {s['label']} — {s['guide']}",
    ]
    if s["dday_on"]:
        lines.append(f"- D-day 표기 허용: 쓸 경우 반드시 '{s['dday_str']}'만 사용. 다른 남은 일수 숫자 금지.")
    else:
        lines.append("- 남은 일수(D-숫자, 'n일 남았다', 'n주 남았다')는 쓰지 않는다. 시기는 시즌 이름이나 시험 이름으로만 말한다.")
    return "\n".join(lines)

# ── 15개 테마 ──────────────────────────────────────
THEMES = {
    # ━━ 기존 테마 (개선됨) ━━━━━━━━━━━━━━━━━
    "sakura": {
        "label":"🌸 벚꽃 봄","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Noto+Serif+KR:wght@300;400;600;900&family=DM+Sans:wght@300;400;700&display=swap",
        "vars":"--c1:#B5304A;--c2:#E89BB5;--c3:#F5CEDA;--c4:#2A111A;--bg:#FBF6F4;--bg2:#F7EFF1;--bg3:#F2E5E9;--text:#2A111A;--t70:rgba(42,17,26,.7);--t45:rgba(42,17,26,.45);--bd:rgba(42,17,26,.10);--fh:'Playfair Display','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:12px;--r-btn:100px;",
        "extra_css":".hero-deco{font-style:italic}",
        "cta":"linear-gradient(135deg,#2A111A,#B5304A)","heroStyle":"editorial_bold"},
    "fire": {
        "label":"🔥 다크 파이어","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Noto+Sans+KR:wght@400;700;900&family=DM+Sans:wght@300;400;700&display=swap",
        "vars":"--c1:#FF4500;--c2:#FF8C00;--c3:#FFD700;--c4:#0D0705;--bg:#0D0705;--bg2:#130A04;--bg3:#1A0E06;--text:#F1F5F9;--t70:rgba(241,245,249,.7);--t45:rgba(241,245,249,.45);--bd:rgba(255,69,0,.22);--fh:'Bebas Neue','Noto Sans KR',sans-serif;--fb:'DM Sans','Noto Sans KR',sans-serif;--r:4px;--r-btn:4px;",
        "extra_css":"",
        "cta":"linear-gradient(135deg,#0D0705,#FF4500 60%,#FF8C00)","heroStyle":"typographic"},
    "ocean": {
        "label":"🌊 오션 블루","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Noto+Sans+KR:wght@400;500;700;900&display=swap",
        "vars":"--c1:#0EA5E9;--c2:#38BDF8;--c3:#BAE6FD;--c4:#0C4A6E;--bg:#F0F9FF;--bg2:#E0F2FE;--bg3:#BAE6FD;--text:#0C1A2E;--t70:rgba(12,26,46,.7);--t45:rgba(12,26,46,.45);--bd:rgba(14,165,233,.15);--fh:'Syne','Noto Sans KR',sans-serif;--fb:'Noto Sans KR',sans-serif;--r:10px;--r-btn:100px;",
        "extra_css":"",
        "cta":"linear-gradient(135deg,#0C4A6E,#0EA5E9)","heroStyle":"split"},
    "luxury": {
        "label":"✨ 골드 럭셔리","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,500;0,600;1,300;1,500&family=Noto+Serif+KR:wght@300;400;600&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#C8975A;--c2:#D4AF72;--c3:#EDD8A4;--c4:#0C0B09;--bg:#0C0B09;--bg2:#131108;--bg3:#1A1810;--text:#F5F0E8;--t70:rgba(245,240,232,.7);--t45:rgba(245,240,232,.45);--bd:rgba(200,151,90,.15);--fh:'Cormorant Garamond','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:2px;--r-btn:2px;",
        "extra_css":".st{font-weight:300;font-style:italic}",
        "cta":"linear-gradient(135deg,#0C0B09,#2A2010)","heroStyle":"editorial_bold"},
    "cosmos": {
        "label":"🌌 코스모스","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Noto+Sans+KR:wght@300;400;700&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#7C3AED;--c2:#06B6D4;--c3:#A78BFA;--c4:#030712;--bg:#030712;--bg2:#080C18;--bg3:#0D1220;--text:#F1F5F9;--t70:rgba(241,245,249,.7);--t45:rgba(241,245,249,.45);--bd:rgba(124,58,237,.22);--fh:'Orbitron','Noto Sans KR',sans-serif;--fb:'DM Sans','Noto Sans KR',sans-serif;--r:0px;--r-btn:0px;",
        "extra_css":".st{letter-spacing:.1em;text-transform:uppercase}",
        "cta":"linear-gradient(135deg,#030712,#2D1B69)","heroStyle":"typographic"},
    "winter": {
        "label":"❄️ 윈터 스노우","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,600;0,700;0,800&family=Noto+Sans+KR:wght@400;500;700;900&display=swap",
        "vars":"--c1:#1E40AF;--c2:#3B82F6;--c3:#BFDBFE;--c4:#0F172A;--bg:#F8FAFF;--bg2:#EFF6FF;--bg3:#DBEAFE;--text:#0F172A;--t70:rgba(15,23,42,.7);--t45:rgba(15,23,42,.45);--bd:rgba(30,64,175,.12);--fh:'Plus Jakarta Sans','Noto Sans KR',sans-serif;--fb:'Plus Jakarta Sans','Noto Sans KR',sans-serif;--r:8px;--r-btn:100px;",
        "extra_css":".st{font-weight:800}",
        "cta":"linear-gradient(135deg,#1E3A8A,#3B82F6)","heroStyle":"split"},
    "eco": {
        "label":"🌿 에코 그린","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Noto+Serif+KR:wght@300;400;600;900&family=DM+Sans:wght@300;400;500;700&display=swap",
        "vars":"--c1:#059669;--c2:#34D399;--c3:#A7F3D0;--c4:#064E3B;--bg:#F0FDF4;--bg2:#DCFCE7;--bg3:#BBF7D0;--text:#064E3B;--t70:rgba(6,78,59,.7);--t45:rgba(6,78,59,.45);--bd:rgba(5,150,105,.15);--fh:'DM Serif Display','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:14px;--r-btn:100px;",
        "extra_css":"",
        "cta":"linear-gradient(135deg,#064E3B,#059669)","heroStyle":"split"},

    # ━━ 신규 파격 테마 ━━━━━━━━━━━━━━━━━━━━━━
    "cinematic": {
        "label":"🎬 시네마틱","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Noto+Serif+KR:wght@300;400;600;900&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#FF1744;--c2:#FF5252;--c3:#4A0010;--c4:#050005;--bg:#050005;--bg2:#0A000A;--bg3:#150010;--text:#F8F0F0;--t70:rgba(248,240,240,.7);--t45:rgba(248,240,240,.45);--bd:rgba(255,23,68,.2);--fh:'Bebas Neue','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:0px;--r-btn:2px;",
        "extra_css":".st{letter-spacing:.08em} section.alt{background:var(--bg2)} .clip-diag{clip-path:polygon(0 0,100% 5%,100% 100%,0 95%)}",
        "cta":"linear-gradient(135deg,#1A0005,#FF1744 55%,#FF5252)","heroStyle":"cinematic",
        "particle":"embers"},
    "stadium": {
        "label":"🏟️ 스타디움","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700;900&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#FF2244;--c2:#FF6688;--c3:#3A0010;--c4:#020008;--bg:#020008;--bg2:#06000E;--bg3:#0C0018;--text:#F5F5FF;--t70:rgba(245,245,255,.7);--t45:rgba(245,245,255,.45);--bd:rgba(255,34,68,.22);--fh:'Black Han Sans','Noto Sans KR',sans-serif;--fb:'DM Sans','Noto Sans KR',sans-serif;--r:2px;--r-btn:2px;",
        "extra_css":".st{letter-spacing:.04em} .hero-num{font-family:'Black Han Sans',sans-serif;font-size:28vw;position:absolute;opacity:.04;color:var(--c1);line-height:1;top:-0.1em;right:-0.1em;pointer-events:none}",
        "cta":"linear-gradient(135deg,#020008,#FF2244 60%,#FF6688)","heroStyle":"typographic",
        "particle":"none"},
    "acid": {
        "label":"⚡ 에시드 그린","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Noto+Sans+KR:wght@400;700;900&display=swap",
        "vars":"--c1:#AAFF00;--c2:#CCFF44;--c3:#224400;--c4:#030703;--bg:#030703;--bg2:#060E06;--bg3:#0A1A0A;--text:#F0FFF0;--t70:rgba(240,255,240,.7);--t45:rgba(240,255,240,.45);--bd:rgba(170,255,0,.18);--on-c1:#030703;--fh:'Space Grotesk','Noto Sans KR',sans-serif;--fb:'Space Grotesk','Noto Sans KR',sans-serif;--r:0px;--r-btn:0px;",
        "extra_css":".st{letter-spacing:.02em} .card{border-color:rgba(170,255,0,.15)!important} .btn-p{color:#030703!important}",
        "cta":"linear-gradient(135deg,#7CFC00,#AAFF00)", 
        "heroStyle":"typographic",
        "particle":"none"},
    "floral": {
        "label":"🌸 플로럴 에디토리얼","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,600;0,700;1,300;1,600&family=Noto+Serif+KR:wght@300;400;600;900&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#E8386D;--c2:#F472A8;--c3:#FFD6E7;--c4:#1A0510;--bg:#FFFAF8;--bg2:#FFF0F4;--bg3:#FFE4EE;--text:#1A0510;--t70:rgba(26,5,16,.7);--t45:rgba(26,5,16,.45);--bd:rgba(232,56,109,.12);--fh:'Cormorant Garamond','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:0px;--r-btn:100px;",
        "extra_css":".st{font-style:italic;font-weight:700} h1.st{font-size:clamp(48px,7vw,96px)!important}",
        "cta":"linear-gradient(135deg,#1A0510,#E8386D)","heroStyle":"editorial_bold",
        "particle":"petals"},
    "inception": {
        "label":"🌲 인셉션 에메랄드","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,600;1,300;1,600&family=Noto+Serif+KR:wght@300;400;600;900&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#2DB87C;--c2:#4ECFA0;--c3:#0A3020;--c4:#010C06;--bg:#010C06;--bg2:#031408;--bg3:#061C0C;--text:#E8F5F0;--t70:rgba(232,245,240,.7);--t45:rgba(232,245,240,.45);--bd:rgba(45,184,124,.18);--fh:'Cormorant Garamond','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:4px;--r-btn:4px;",
        "extra_css":".st{font-style:italic} .accent-gold{color:#C8975A!important}",
        "cta":"linear-gradient(135deg,#010C06,#0A3020 50%,#2DB87C)","heroStyle":"editorial_bold",
        "particle":"leaves"},
    "violet_pop": {
        "label":"💜 바이올렛 팝","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,600;0,700;0,800&family=Noto+Sans+KR:wght@400;500;700;900&display=swap",
        "vars":"--c1:#7C3AED;--c2:#9F67FF;--c3:#EDE9FF;--c4:#1E0A3C;--bg:#FAFAFF;--bg2:#F5F3FF;--bg3:#EDE9FF;--text:#1E0A3C;--t70:rgba(30,10,60,.7);--t45:rgba(30,10,60,.45);--bd:rgba(124,58,237,.12);--fh:'Plus Jakarta Sans','Noto Sans KR',sans-serif;--fb:'Plus Jakarta Sans','Noto Sans KR',sans-serif;--r:16px;--r-btn:100px;",
        "extra_css":".st{font-weight:800} .card{box-shadow:0 2px 20px rgba(124,58,237,.07)!important}",
        "cta":"linear-gradient(135deg,#4C1D95,#7C3AED)","heroStyle":"split_bold",
        "particle":"none"},
    "brutal": {
        "label":"◼️ 브루탈 모노","dark":False,
        "fonts":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Noto+Sans+KR:wght@400;700;900&display=swap",
        "vars":"--c1:#1A1A1A;--c2:#444444;--c3:#E0E0E0;--c4:#000000;--bg:#F5F5F0;--bg2:#EBEBEB;--bg3:#E0E0E0;--text:#0A0A0A;--t70:rgba(10,10,10,.7);--t45:rgba(10,10,10,.45);--bd:rgba(10,10,10,.15);--fh:'Space Grotesk','Noto Sans KR',sans-serif;--fb:'Space Grotesk','Noto Sans KR',sans-serif;--r:0px;--r-btn:0px;",
        "extra_css":".card{border:2px solid #0A0A0A!important;box-shadow:4px 4px 0 #0A0A0A!important} .btn-p{border:2px solid #fff!important;box-shadow:3px 3px 0 #fff!important} section.alt{background:var(--bg2)}",
        "cta":"linear-gradient(135deg,#0A0A0A,#333333)","heroStyle":"billboard",
        "particle":"none"},
    "amber": {
        "label":"🟠 앰버 글로우","dark":True,
        "fonts":"https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Noto+Serif+KR:wght@300;400;600;900&family=DM+Sans:wght@300;400;500&display=swap",
        "vars":"--c1:#F59E0B;--c2:#FCD34D;--c3:#7A4A00;--c4:#080400;--bg:#080400;--bg2:#0E0800;--bg3:#160D00;--text:#FFF8E8;--t70:rgba(255,248,232,.7);--t45:rgba(255,248,232,.45);--bd:rgba(245,158,11,.18);--on-c1:#0A0A0A;--fh:'Playfair Display','Noto Serif KR',serif;--fb:'DM Sans','Noto Serif KR',sans-serif;--r:4px;--r-btn:4px;",
        "extra_css":".st{font-style:italic}",
        "cta":"linear-gradient(135deg,#080400,#7A4A00 50%,#F59E0B)","heroStyle":"immersive",
        "particle":"gold"},
}

THEME_PREVIEW_COLORS = {
    "acid":       ["#030703", "#AAFF00", "#CCFF44"],
    "cinematic":  ["#050005", "#FF1744", "#FF5252"],
    "stadium":    ["#020008", "#FF2244", "#FF6688"],
    "inception":  ["#010C06", "#2DB87C", "#4ECFA0"],
    "amber":      ["#080400", "#F59E0B", "#FCD34D"],
    "brutal":     ["#F5F5F0", "#1A1A1A", "#444444"],
    "violet_pop": ["#FAFAFF", "#7C3AED", "#9F67FF"],
    "floral":     ["#FFFAF8", "#E8386D", "#F472A8"],
    "cosmos":     ["#030712", "#7C3AED", "#06B6D4"],
    "fire":       ["#0D0705", "#FF4500", "#FF8C00"],
    "luxury":     ["#0C0B09", "#C8975A", "#D4AF72"],
    "ocean":      ["#F0F9FF", "#0EA5E9", "#38BDF8"],
    "sakura":     ["#FBF6F4", "#B5304A", "#E89BB5"],
    "winter":     ["#F8FAFF", "#1E40AF", "#3B82F6"],
    "eco":        ["#F0FDF4", "#059669", "#34D399"],
}

# [v8] 기본 섹션 구성을 실제 PR 페이지 흐름(문제 제기 → 정체 → OT → 커리큘럼 → 대상 → 후기 → 교재 → FAQ → 신청 → 유의사항)으로 정리
PURPOSE_SECTIONS = {
    "신규 커리큘럼": ["banner","why","intro","video","curriculum","target","reviews","textbook_sale","faq","cta","notice"],
    "이벤트":       ["banner","event_overview","event_benefits","event_deadline","reviews","cta","notice"],
    "기획전":       ["fest_hero","fest_lineup","fest_benefits","fest_cta","notice"],
}
PURPOSE_HINTS = {
    "신규 커리큘럼": "📚 문제 제기 → 강좌의 정체 → 커리큘럼 → 신청 흐름",
    "이벤트":       "🎉 혜택·일정·참여 방법을 한눈에. 날짜는 사이드바에 직접 입력",
    "기획전":       "🏆 강사 라인업·통합 혜택 중심",
}
PURPOSE_THEME_HINTS = {
    "이벤트":       "목적이 이벤트(기간한정·혜택)입니다. 혜택이 잘 보이는 선명한 테마를 선택하세요.",
    "기획전":       "목적이 기획전(통합 라인업)입니다. 여러 강사가 함께 보여도 정돈돼 보이는 테마를 선택하세요.",
    "신규 커리큘럼":"목적이 신규 커리큘럼(강사 신뢰·전문성)입니다. 무게감 있는 테마를 선택하세요.",
}
SEC_LABELS = {
    "banner":"🏠 메인 배너","intro":"📖 강좌의 정체(솔루션)","why":"💡 문제 제기",
    "curriculum":"📚 커리큘럼","target":"🎯 수강 대상","reviews":"⭐ 수강평",
    "faq":"❓ FAQ","cta":"📣 수강신청","notice":"📄 유의사항",
    "video":"🎬 OT 영상",
    # [v11] '수강 전/후·학습법 시각화·구성 안내·학습 변화'는 내용이 겹치고 지어낸 문구(1~2주차, 수능 당일 등)가 많아 목록에서 뺐습니다.
    "event_overview":"📅 이벤트 개요","event_benefits":"🎁 이벤트 혜택",
    "event_deadline":"⏰ 마감 안내",
    "fest_hero":"🏆 기획전 히어로","fest_lineup":"👥 강사 라인업",
    "fest_benefits":"🎁 기획전 혜택","fest_cta":"📣 기획전 CTA",
    "custom_section":"✏️ 기타 섹션",
    "course_intro": "📖 강좌 소개(입력 기반)",
    "textbook_sale": "📦 교재 소개·판매",
    "instructor_philosophy": "💭 강사 철학",
}
RANDOM_SEEDS = [
    # ── K-컬처·팝아트 ──
    {"mood": "K팝 콘서트 무대 홀로그램 팬들 형광봉 핑크 블루", "layout": "billboard", "font": "display", "particle": "stars"},
    {"mood": "웹툰 스타일 만화 그라디언트 벡터 컬러풀 팝", "layout": "brutal", "font": "display", "particle": "none"},
    {"mood": "뉴트로 1990년대 한국 오락실 픽셀 레트로 네온", "layout": "brutal", "font": "mono", "particle": "none"},
    {"mood": "한국 드라마 세트장 감성 조명 인물 드라마틱", "layout": "editorial", "font": "serif", "particle": "none"},
 
    # ── 프리미엄 학습 공간 ──
    {"mood": "조용한 독서실 새벽 3시 스탠드 불빛 연필 소리", "layout": "minimal", "font": "serif", "particle": "none"},
    {"mood": "명문대 캠퍼스 가을 은행잎 도서관 클래식", "layout": "editorial", "font": "serif", "particle": "leaves"},
    {"mood": "하버드 법대 강의실 오크 목재 책상 가죽 빈티지", "layout": "editorial", "font": "serif", "particle": "none"},
    {"mood": "스탠퍼드 컴퓨터 사이언스 화이트 미니멀 실리콘밸리", "layout": "minimal", "font": "sans", "particle": "none"},
 
    # ── 추상·그래픽 ──
    {"mood": "라우터 데이터 흐름 파란 빛 네트워크 선 추상", "layout": "immersive", "font": "mono", "particle": "stars"},
    {"mood": "DNA 이중나선 생명과학 초록 파랑 추상 미래", "layout": "immersive", "font": "sans", "particle": "none"},
    {"mood": "수학 공식 칠판 분필 흰색 심플 클래식", "layout": "minimal", "font": "mono", "particle": "none"},
    {"mood": "뇌 신경망 시냅스 빛 연결 파란 보라 추상", "layout": "immersive", "font": "sans", "particle": "stars"},
    {"mood": "무한 우주 거울 반사 황금 프랙탈 만다라", "layout": "editorial", "font": "serif", "particle": "gold"},
 
    # ── 계절·시간대 극적 장면 ──
    {"mood": "장마 빗소리 창문 물방울 흘러내림 회색 고요", "layout": "minimal", "font": "serif", "particle": "none"},
    {"mood": "봄 새벽 안개 속 은행나무 한 그루 여백", "layout": "minimal", "font": "serif", "particle": "none"},
    {"mood": "가을 한강 노을 다리 실루엣 오렌지 서울", "layout": "editorial", "font": "serif", "particle": "gold"},
    {"mood": "한여름 밤 열섬 서울 옥상 선풍기 반짝이는 별", "layout": "immersive", "font": "sans", "particle": "stars"},
    {"mood": "폭설 내리는 수능 시험장 앞 수험생 떨리는 아침", "layout": "minimal", "font": "serif", "particle": "snow"},
 
    # ── 극한 대비 미학 ──
    {"mood": "피어나는 꽃 vs 콘크리트 벽 충돌 생명력 도시", "layout": "brutal", "font": "display", "particle": "petals"},
    {"mood": "어둠 속 단 하나의 촛불 손 따뜻함 집중", "layout": "minimal", "font": "serif", "particle": "embers"},
    {"mood": "낡은 교과서 위 형광펜 밑줄 클로즈업 노스탤지어", "layout": "minimal", "font": "serif", "particle": "none"},
    {"mood": "CMYK 원색 팝아트 할리우드 빈티지 포스터", "layout": "billboard", "font": "display", "particle": "none"},
 
    # ── 동아시아 미학 ──
    {"mood": "교토 대나무 숲 초록 새벽 빛 고요 선", "layout": "minimal", "font": "serif", "particle": "leaves"},
    {"mood": "홍콩 야시장 홍등 빨간 연기 소란 따뜻함", "layout": "brutal", "font": "display", "particle": "embers"},
    {"mood": "서울 경복궁 달밤 전통 기와 파란 하늘 고요", "layout": "editorial", "font": "serif", "particle": "none"},
    {"mood": "상하이 와이탄 야경 황포강 반사 골드 모더니즘", "layout": "editorial", "font": "serif", "particle": "gold"},

    # ── 스포츠 ──────────────────────────────────────
    {"mood":"관중이 가득찬 야구장 밤 전광판 붉은빛 함성","layout":"brutal","font":"display","particle":"none"},
    {"mood":"축구 경기장 잔디 조명 초록 밤 전광판 함성","layout":"brutal","font":"display","particle":"none"},
    {"mood":"농구 코트 나무 바닥 스포트라이트 NBA 에너지","layout":"brutal","font":"display","particle":"none"},
    {"mood":"복싱 링 위 스포트라이트 땀 격투 집중","layout":"brutal","font":"display","particle":"none"},
    {"mood":"수영장 물결 파란 레인 선수 출발대 새벽","layout":"immersive","font":"display","particle":"none"},
    {"mood":"F1 레이싱 서킷 타이어 연기 아드레날린 스피드","layout":"brutal","font":"display","particle":"embers"},
    # ── 자연·계절 ────────────────────────────────────
    {"mood":"극지방 오로라 청록 보라 새벽하늘 빙하","layout":"immersive","font":"display","particle":"stars"},
    {"mood":"겨울 새벽 눈 덮인 사찰 고요 집중 먹빛 설경","layout":"minimal","font":"serif","particle":"snow"},
    {"mood":"가을 단풍 교정 은행나무 따뜻한 주황 갈색 노을","layout":"organic","font":"serif","particle":"leaves"},
    {"mood":"봄 벚꽃 흩날리는 밤 조명 핑크 로맨틱","layout":"editorial","font":"serif","particle":"petals"},
    {"mood":"여름 밤 루프탑 인디고 블루 도시 스카이라인","layout":"immersive","font":"display","particle":"none"},
    {"mood":"태풍 전날 먹구름 번개 폭풍 드라마틱","layout":"immersive","font":"display","particle":"none"},
    {"mood":"사막 모래폭풍 황금빛 석양 드넓음","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"열대우림 정글 짙은 녹색 습기 비","layout":"organic","font":"serif","particle":"leaves"},
    {"mood":"화산 분화 용암 붉은 검정 극적","layout":"brutal","font":"display","particle":"embers"},
    # ── 도시·건축 ────────────────────────────────────
    {"mood":"사이버펑크 보라 네온사인 비오는 다크 도시","layout":"brutal","font":"display","particle":"none"},
    {"mood":"홍콩 야경 빽빽한 고층 네온 복잡 에너지","layout":"brutal","font":"display","particle":"none"},
    {"mood":"도쿄 시부야 교차로 군중 빗속 네온","layout":"brutal","font":"display","particle":"none"},
    {"mood":"뉴욕 타임스퀘어 광고판 눈부신 야경","layout":"billboard","font":"display","particle":"none"},
    {"mood":"파리 에펠탑 황금빛 밤 로맨틱 클래식","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"두바이 황금 마천루 사막 미래 럭셔리","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"런던 빅벤 안개 빗속 클래식 영국","layout":"editorial","font":"serif","particle":"none"},
    {"mood":"베를린 브루탈리즘 콘크리트 그레이 강렬","layout":"brutal","font":"sans","particle":"none"},
    {"mood":"서울 한강 야경 다리 빛 반사 도시","layout":"immersive","font":"display","particle":"none"},
    {"mood":"고딕 성당 스테인드글라스 빛 신비","layout":"editorial","font":"serif","particle":"none"},
    # ── 학습·수험 ────────────────────────────────────
    {"mood":"수험생 새벽 4시 형광등 책상 집중과 고요 먹빛","layout":"minimal","font":"mono","particle":"none"},
    {"mood":"빈 강의실 새벽 의자 칠판 분필가루 고요","layout":"minimal","font":"serif","particle":"none"},
    {"mood":"도서관 서가 오래된 책 세피아 먼지 빛","layout":"editorial","font":"serif","particle":"none"},
    {"mood":"노트 필기 형광펜 빽빽한 메모 집중 클로즈업","layout":"minimal","font":"mono","particle":"none"},
    {"mood":"시험지 위 연필 손 시계 긴장 순간","layout":"minimal","font":"mono","particle":"none"},
    # ── 자연 & 계절의 압도적 풍경 ──────────────────────────
    {"mood":"심해 1000m 심해어 발광 코발트 블루 극도의 고요","layout":"immersive","font":"serif","particle":"none"},
    {"mood":"열대우림 아마존 정글 짙은 녹색 안개 습기 생명력","layout":"organic","font":"sans","particle":"leaves"},
    {"mood":"북유럽 숲 속 오두막 아침 안개 피톤치드 에메랄드","layout":"organic","font":"serif","particle":"leaves"},
    {"mood":"북극 빙하 크레바스 창백한 푸른빛 맹렬한 추위","layout":"brutal","font":"display","particle":"snow"},
    {"mood":"사막 붉은 모래언덕 타는 듯한 태양 황홀한 일몰","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"해저 동굴 부서지는 햇살 아쿠아마린 평화로움","layout":"immersive","font":"sans","particle":"none"},
    {"mood":"봄바람 흩날리는 벚꽃잎 연분홍빛 설렘 따뜻함","layout":"editorial","font":"serif","particle":"petals"},
    # ── 우주·SF ──────────────────────────────────────
    {"mood":"우주 정거장 내부 홀로그램 코발트 블루 테크","layout":"immersive","font":"mono","particle":"stars"},
    {"mood":"블랙홀 이벤트 호라이즌 빛 왜곡 심우주","layout":"immersive","font":"mono","particle":"stars"},
    {"mood":"화성 표면 붉은 사막 탐사 미래","layout":"editorial","font":"mono","particle":"none"},
    {"mood":"AI 회로 기판 초록 데이터 흐름 매트릭스","layout":"brutal","font":"mono","particle":"none"},
    {"mood":"양자 컴퓨터 파란 빛 구체 에너지 추상","layout":"immersive","font":"mono","particle":"stars"},
    {"mood":"우주 웜홀 진입 순간 시공간 왜곡 보라빛 빛줄기","layout":"immersive","font":"sans","particle":"stars"},
    {"mood":"하이테크 연구소 클린룸 무균실 하얀 불빛 미래","layout":"minimal","font":"mono","particle":"none"},
    {"mood":"초현실주의 마그리트 사막 위 떠있는 구체 기묘함","layout":"editorial","font":"serif","particle":"none"},
    # ── 예술·문화 ────────────────────────────────────
    {"mood":"고대 이집트 황금 신전 사막 모래 오벨리스크","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"빈티지 옥스퍼드 도서관 가죽 책 양피지 세피아","layout":"editorial","font":"serif","particle":"none"},
    {"mood":"19세기 파리 아방가르드 예술 포스터 타이포","layout":"brutal","font":"display","particle":"none"},
    {"mood":"재즈 바 스모키 앰버 조명 클래식 무드","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"록 콘서트 무대 스포트라이트 연기 에너지","layout":"brutal","font":"display","particle":"embers"},
    {"mood":"발레 무용수 무대 스포트라이트 우아 흰색","layout":"editorial","font":"serif","particle":"none"},
    {"mood":"일본 전통 정원 벚꽃 고요 선 미학","layout":"minimal","font":"serif","particle":"petals"},
    {"mood":"바이킹 북유럽 회색 석조 웅장","layout":"editorial","font":"display","particle":"snow"},
    # ── 색감·무드 실험 ───────────────────────────────
    {"mood":"ABPS 스타일 순수 블랙 네온 그린 테크 UI","layout":"brutal","font":"sans","particle":"none"},
    {"mood":"에시드 형광 노랑 블랙 반전 그런지","layout":"brutal","font":"sans","particle":"none"},
    {"mood":"마젠타 핫핑크 플로럴 에디토리얼 여성적","layout":"magazine","font":"serif","particle":"petals"},
    {"mood":"네온 팝아트 비비드 원색 90s 리트로 레이브","layout":"brutal","font":"display","particle":"none"},
    {"mood":"순수 흑백 영화 필름 노이즈 모노크롬","layout":"brutal","font":"mono","particle":"none"},
    {"mood":"인디고 딥블루 오션 심해 어둠 고요","layout":"immersive","font":"serif","particle":"none"},
    {"mood":"앰버 황금빛 위스키 바 재즈 다크 럭셔리","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"바이올렛 퍼플 팝 컬러 현대적 밝은 에너지","layout":"modern","font":"sans","particle":"none"},
    {"mood":"다크 아카데미아 빅토리안 고딕 도서관 촛불","layout":"editorial","font":"serif","particle":"none"},
    {"mood":"인셉션 다크 에메랄드 고급 교육 프리미엄","layout":"editorial","font":"serif","particle":"leaves"},
    {"mood":"브루탈리즘 콘크리트 모노크롬 강렬 타이포","layout":"brutal","font":"sans","particle":"none"},
    {"mood":"미니멀 흰 공간 단 하나의 선 여백 호흡","layout":"minimal","font":"serif","particle":"none"},
    {"mood":"미래 우주선 내부 홀로그램 코발트 블루","layout":"immersive","font":"mono","particle":"stars"},
    {"mood":"스팀펑크 황동 기어 갈색 증기 빅토리안","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"글리치 아트 픽셀 깨짐 디지털 노이즈 에러","layout":"brutal","font":"mono","particle":"none"},
    {"mood":"수묵화 번지는 먹 여백 동양 미니멀","layout":"minimal","font":"serif","particle":"none"},
    {"mood":"홀로그램 무지개 빛 투명 미래 프리즘","layout":"immersive","font":"display","particle":"stars"},
    {"mood":"캠프파이어 불꽃 밤 숲 따뜻 원초","layout":"editorial","font":"serif","particle":"embers"},
    # ── 럭셔리 & 감성 & 건축 ────────────────────────────
    {"mood":"대리석 조각상 박물관 순백색 우아함 프리미엄","layout":"editorial","font":"serif","particle":"none"},
    {"mood":"따뜻한 위스키 바 재즈 앰버 조명 얼음 클래식","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"파리 샹젤리제 거리 에펠탑 야경 낭만적인 골드","layout":"editorial","font":"serif","particle":"gold"},
    {"mood":"뉴욕 월스트리트 빌딩숲 차가운 유리 반사 성공","layout":"billboard","font":"sans","particle":"none"},
    {"mood":"일본 쿄토 료칸 다도 다다미방 차분한 젠(Zen) 스타일","layout":"minimal","font":"serif","particle":"leaves"},
    {"mood":"한국 전통 수묵화 흑백 여백의 미 먹 번짐 붓글씨","layout":"minimal","font":"serif","particle":"none"},
    {"mood":"슈퍼카 엔진룸 탄소섬유 강렬한 레드 크롬 테크","layout":"immersive","font":"display","particle":"none"},
    # ── 디자인 트렌드 & 파격 실험 ───────────────────────────────
    {"mood":"베이퍼웨이브 80년대 레트로 네온 핑크 시안 그리드","layout":"brutal","font":"display","particle":"stars"},
    {"mood":"Y2K 세기말 감성 메탈릭 실버 홀로그램 글리치","layout":"immersive","font":"sans","particle":"stars"},
    {"mood":"글래스모피즘 반투명 유리 다채로운 파스텔 오로라","layout":"modern","font":"sans","particle":"snow"},
    {"mood":"애시드 테크노 레이브 형광 노랑 핫핑크 사이키델릭","layout":"brutal","font":"display","particle":"none"},
    {"mood":"브루탈리즘 거친 콘크리트 압도적인 검은색 타이포그래피","layout":"brutal","font":"sans","particle":"none"},
    {"mood":"사이버네틱 매트릭스 디지털 비 해킹 초록 코드","layout":"brutal","font":"mono","particle":"none"},
    {"mood":"미니멀리즘 순백색 캔버스 단 하나의 선 숨막히는 여백","layout":"minimal","font":"serif","particle":"none"},
    {"mood":"다크 아카데미아 빅토리안 고딕 도서관 촛불 은은함","layout":"editorial","font":"serif","particle":"none"},
    # ── 최신 트렌드 & 하이엔드 무드 (세련됨 극대화) ──
    {"mood": "애플 스타일 다크 미니멀리즘 심해의 고요함 순수 블랙과 티타늄 실버", "layout": "minimal", "font": "sans", "particle": "none"},
    {"mood": "Vercel 스타일 개발자 감성 다크 테크 간결한 선과 네온 블루 포인트", "layout": "modern", "font": "mono", "particle": "none"},
    {"mood": "프리미엄 스킨케어 브랜드 베이지 톤 오가닉 여백의 미 부드러움", "layout": "editorial", "font": "serif", "particle": "none"},
    {"mood": "하이엔드 패션 매거진 흑백 대비 강렬한 붉은색 타이포그래피 포인트", "layout": "brutal", "font": "display", "particle": "none"},
    {"mood": "우주 탐사선 내부 창백한 푸른빛과 매트한 딥 그레이 사이파이", "layout": "immersive", "font": "sans", "particle": "stars"},
    {"mood": "새벽 5시 안개 낀 서울 도심 차가운 남색과 가로등 불빛", "layout": "minimal", "font": "sans", "particle": "none"},
    {"mood": "홀로그램 오로라 투명한 유리 질감 파스텔 보라와 에메랄드", "layout": "modern", "font": "sans", "particle": "none"},
    {"mood": "스트릿 브랜드 룩북 힙합 거친 콘크리트 질감과 쨍한 오렌지", "layout": "brutal", "font": "display", "particle": "none"},
    {"mood": "초현실주의 사막 한가운데 놓인 거울 앰버와 골드 웜톤", "layout": "editorial", "font": "serif", "particle": "gold"},
    {"mood": "Y2K 레트로 퓨처리즘 메탈릭 실버와 사이버틱 핑크", "layout": "immersive", "font": "display", "particle": "stars"},
]


SUBJ_KW = {
    "영어":["빈칸 추론","EBS 연계","순서·삽입","어법·어휘"],
    "수학":["수1·수2","미적분","확률과 통계","킬러 문항"],
    "국어":["독해력","문학","비문학","화법과 작문"],
    "사회":["생활과 윤리","한국지리","세계사","경제"],
    "과학":["물리학","화학","생명과학","지구과학"],
}

# ── 배경 이미지 키워드 맵 (대폭 강화) ──────────
KO_BG = {
    "야구장":"baseball stadium night crowd","야구":"baseball stadium crowd",
    "경기장":"sports arena stadium","축구장":"soccer field stadium night",
    "축구":"soccer pitch grass","농구장":"basketball court arena",
    "스포츠":"sports stadium action","관중":"crowd stadium lights",
    "군중":"crowd people busy","응원":"crowd cheering stadium",
    "함성":"crowd stadium cheering","선수":"athlete action sport",
    "사이버펑크":"cyberpunk neon city rain","네온":"neon lights night city",
    "도시":"city skyline night","시내":"city street night urban",
    "번화가":"busy city street night","골목":"alley urban city night",
    "루프탑":"rooftop city night","밤거리":"street night city",
    "밤":"night city dark","야경":"city night skyline",
    "극장":"cinema theater dark","영화관":"cinema theater dark",
    "공연장":"concert stage lights","카페":"cafe coffee interior",
    "지하철":"subway underground train","기차":"train railway motion",
    "공항":"airport terminal modern","빌딩":"skyscraper glass modern",
    "벚꽃":"cherry blossom spring","단풍":"autumn leaves forest",
    "숲":"forest trees misty","겨울":"winter snow landscape",
    "눈":"snow winter white","오로라":"aurora northern lights",
    "바다":"ocean sea waves","해변":"beach ocean sand",
    "산":"mountain peak dramatic","강":"river landscape scenic",
    "호수":"lake reflection calm","하늘":"sky clouds dramatic",
    "노을":"sunset golden sky","새벽":"dawn misty morning",
    "안개":"fog mist atmospheric","구름":"clouds sky dramatic",
    "비":"rain street wet","폭풍":"storm lightning dramatic",
    "번개":"lightning storm dark","먹구름":"storm clouds dramatic",
    "꽃":"flowers nature colorful","장미":"roses red romantic",
    "도서관":"library books interior","책":"books library reading",
    "교실":"classroom school","칠판":"chalkboard classroom",
    "사찰":"temple zen peaceful","학교":"school building campus",
    "강의실":"lecture hall university","캠퍼스":"university campus building",
    "우주":"space galaxy nebula","별":"stars night milky way",
    "은하":"galaxy space cosmos","달":"moon night sky",
    "이집트":"egypt pyramid desert","사막":"desert sand dunes",
    "건축":"architecture brutalist concrete","고딕":"gothic dark architecture",
    "불꽃":"fire flames dark","연기":"smoke dark moody",
    "빈티지":"vintage retro film","흑백":"monochrome black white",
    "앰버":"amber golden warm dark","골드":"gold luxury dark",
    "먹빛":"dark ink atmosphere","형광":"neon fluorescent dark",
    "에시드":"neon green dark abstract","미래":"futuristic technology sci-fi",
    "에펠탑":"eiffel tower paris night","파리":"paris france city",
    "뉴욕":"new york city skyline","도쿄":"tokyo japan night",
    "런던":"london city landmark","홍콩":"hong kong city skyline",
    "집중":"focus study desk lamp","수험생":"student study desk night",
    "열정":"fire passion dramatic","고요":"peaceful calm zen",
    "사람 많은":"crowd people busy street","도전":"mountain climbing summit",
    "baseball":"baseball stadium","soccer":"soccer field",
    "library":"library books","space":"space galaxy",
    "fire":"fire flames","neon":"neon lights",
    "ocean":"ocean waves","crowd":"crowd people busy",
    "city":"city skyline night","paris":"paris france eiffel",
    "tokyo":"tokyo japan night","mountain":"mountain dramatic",
    "forest":"forest trees","desert":"desert sand",
    "snow":"snow winter","rain":"rain street",
    "storm":"storm lightning","night":"night city dark",
    "vintage":"vintage retro","abstract":"abstract art colorful",
}

# ══════════════════════════════════════════════════════
# 유틸
# ══════════════════════════════════════════════════════
import re

def _tail_batchim(word: str) -> str:
    """단어 끝소리 → 'none' | 'rieul' | 'other'. 영문·숫자는 발음 기준 추정 (LOGIC→ㄱ, KISS→없음, STEP→ㅂ)"""
    w = (word or "").strip()
    if not w:
        return "none"
    c = w[-1]
    if "가" <= c <= "힣":
        jong = (ord(c) - ord("가")) % 28
        return "none" if jong == 0 else "rieul" if jong == 8 else "other"
    if c.isdigit():
        return {"0": "other", "1": "rieul", "3": "other", "6": "other", "7": "rieul", "8": "rieul"}.get(c, "none")
    lw = w.lower()
    if lw.endswith(("ck", "ng", "mb")) or lw[-1] in "bcdgkmnpqtx":
        return "other"
    if lw[-1] == "l":
        return "rieul"
    return "none"

def fix_korean_particles(text: str, word: str = "") -> str:
    """[v11] 조사 보정은 '특정 단어(강좌명) 바로 뒤'에만 적용.
    예전 버전은 모든 단어 뒤의 '는/을/와'를 바꿔서 '읽는→읽은', '카드들을→카드들를', '효과→효와' 같은 오류를 만들었습니다."""
    if not text or not word or word not in text:
        return text
    tail = _tail_batchim(word)
    pairs = [("으로", "로"), ("을", "를"), ("은", "는"), ("과", "와"), ("이", "가"), ("이라", "라")]
    esc = re.escape(word)
    for with_b, without_b in pairs:
        if with_b == "으로":
            target = "로" if tail in ("none", "rieul") else "으로"
        else:
            target = without_b if tail == "none" else with_b
        text = re.sub(esc + r"(?:" + re.escape(with_b) + "|" + re.escape(without_b) + r")(?=[\s,\.·!\?\"\'()\-]|$)",
                      word + target, text)
    return text

def remove_series_suffix(text: str, plabel: str) -> str:
    if not plabel or not text:
        return text
    escaped = re.escape(plabel)
    text = re.sub(escaped + r'\s*시리즈', plabel, text)
    return text

# fix_korean_particles 함수의 rules 리스트에서
# 받침 없는 경우 처리가 잘못된 것 → postprocess_copy 후처리에 아래 추가

def _has_batchim_char(char: str) -> bool:
    if not char or not ('가' <= char <= '힣'): return False
    return (ord(char) - ord('가')) % 28 != 0

def postprocess_copy(text: str, plabel: str) -> str:
    text = remove_series_suffix(text, plabel)
    text = fix_korean_particles(text, plabel)   # [v11] 강좌명 바로 뒤 조사만 보정
    return text

def strip_hanja(text: str) -> str:
    """한자·일본어·인도네시아어 제거 + 조사 보정 통합 버전"""
    if not isinstance(text, str):
        return str(text) if text is not None else ""
    import re

    # 1) 조사 보정 (받침 없으면 "로", 있으면 "으로")
    def _fix_euro(m):
        word = m.group(1)
        last = word[-1] if word else ''
        if not ('가' <= last <= '힣'):
            return m.group(0)   # [v11] 영문·숫자 뒤(LOGIC으로 등)는 건드리지 않음
        code = ord(last) - ord('가')
        jongseong = code % 28
        return word + '로' if jongseong == 0 or jongseong == 8 else word + '으로'
    text = re.sub(r'([가-힣a-zA-Z0-9]+)(?:으로|로)(?=[\s,\.·!\?]|$)', _fix_euro, text)

    # 2) 한자·특수문자 제거 (한글, 영문, 숫자, 기본 구두점만 허용)
    # [v8] 마스킹(김*우)·시간(07:00)·대시(—)·따옴표(‘’“”)·별점(★)·원(○)이 지워지던 문제 → 허용 문자 확대
    allowed_pattern = r'[^\u3131-\u3163\uAC00-\uD7A3a-zA-Z0-9\s\.\,\!\?\'\"\%\[\]\(\)\-\<\>~·/&+\n:;\*—–‘’“”★○→#@=_|※「」『』]'
    text = re.sub(allowed_pattern, '', text)

    # 3) 인도네시아어/말레이어 금지 단어 제거
    FORBIDDEN_WORDS = [
        r'\bmasih\b', r'\bdan\b', r'\bdengan\b', r'\buntuk\b',
        r'\bjuga\b', r'\batau\b', r'\btidak\b', r'\byang\b',
        r'\bini\b', r'\bitu\b', r'\bsaya\b', r'\bkamu\b',
        r'\bada\b', r'\bbisa\b', r'\bharus\b', r'\bsudah\b',
        r'\bakan\b', r'\bagar\b', r'\bpada\b', r'\bdari\b',
    ]
    for pattern in FORBIDDEN_WORDS:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)

    # 4) 연속 공백 정리
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()

_DDAY_RE = re.compile(
    r'(D[\-–—]?\s?\d{1,4}(?:일)?)'
    r'|(남은\s?\d{1,4}\s?(?:일|주|개월))'
    r'|(\d{1,4}\s?(?:일|주|개월)\s?(?:전|후|남[가-힣]*|앞[가-힣]*))',
    re.IGNORECASE
)

def strip_dday_claims(text: str) -> str:
    """근거 없는 D-day/카운트다운 숫자를 문장에서 통째로 제거"""
    if not isinstance(text, str) or not text:
        return text
    if not _DDAY_RE.search(text):
        return text
    text = _DDAY_RE.sub("", text)
    text = re.sub(r'\s*,\s*,', ',', text)
    text = re.sub(r'(^|[\s(])[,·]\s*', r'\1', text)
    text = re.sub(r'\s*,\s*$', '', text)
    text = re.sub(r'\s{2,}', ' ', text).strip()
    return text
    
def clean_obj(obj):
    if isinstance(obj, str): return strip_hanja(obj)   # [v8] 날짜 표현은 polish_copy()가 문장 단위로 처리
    if isinstance(obj, dict): return {k: clean_obj(v) for k,v in obj.items()}
    if isinstance(obj, list): return [clean_obj(i) for i in obj]
    return obj

# ── 타 커리큘럼명 누수 방지 사후 필터 ──────────────────────
_GLOBAL_BANNED_CURRICULA = [
    "인셉션", "O.V.S", "OVS", "파노라마", "뉴런",
    "R'gorithm", "Starting Block", "KICE Anatomy",
    "세젤쉬", "All Of KICE", "VIC-FLIX",
    "KISS Logic", "KISSAVE", "KISSCHEMA",
]

def ensure_course_name_in_title(result: dict, plabel: str) -> dict:
    """
    AI가 강좌명을 임의로 합성·변형해 새 단어를 만드는 것을 방지.
    (예: "KISS Logic" → "KISSENCE" 처럼 원본에 없는 단어를 지어내는 경우)
    bannerTitle에 강좌명이 원문 그대로 없으면 강좌명으로 교정한다.
    """
    if not plabel or not isinstance(result, dict):
        return result
    plabel_norm = plabel.replace(" ", "").lower()
    if not plabel_norm:
        return result

    bt = str(result.get("bannerTitle", ""))
    if plabel_norm not in bt.replace(" ", "").lower():
        result["bannerTitle"] = plabel

    if "festHeroTitle" in result:
        fh = str(result.get("festHeroTitle", ""))
        if plabel_norm not in fh.replace(" ", "").lower():
            result["festHeroTitle"] = plabel

    return result
    
def ban_other_curricula(result, plabel: str):
    """
    AI 출력 전체(dict/list/str)를 재귀 탐색해,
    현재 강좌명(plabel)과 무관한 커리큘럼명을 plabel로 교체한다.
    """
    if not plabel:
        return result

    plabel_lower = plabel.replace(" ", "").lower()

    # 현재 강좌명에 포함된 단어는 금지 대상에서 제외
    forbidden = [
        name for name in _GLOBAL_BANNED_CURRICULA
        if name.replace(" ", "").lower() not in plabel_lower
    ]

    # 강사 DB 시그니처 메서드도 추가
    ip = st.session_state.get("inst_profile") or {}
    for m in (ip.get("signatureMethods") or []):
        if m and m != "없음" and m.replace(" ", "").lower() not in plabel_lower:
            if m not in forbidden:
                forbidden.append(m)

    def _clean(obj):
        if isinstance(obj, str):
            for f in forbidden:
                if f in obj:
                    obj = obj.replace(f, plabel)
            return obj
        if isinstance(obj, dict):
            return {k: _clean(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [_clean(i) for i in obj]
        return obj

    cleaned = _clean(result)
    # 조사 교정 + 시리즈 제거를 재귀 적용
    def _postproc(obj):
        if isinstance(obj, str):
            return postprocess_copy(obj, plabel)
        if isinstance(obj, dict):
            return {k: _postproc(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [_postproc(i) for i in obj]
        return obj
    return _postproc(cleaned)
    
def safe_json(raw: str) -> dict:
    import json, re
    
    raw = re.sub(r'<think>.*?</think>', '', raw, flags=re.DOTALL).strip()
    start = raw.find('{')
    if start == -1:
        raise ValueError(f"JSON 시작점 찾기 실패:\n{raw[:100]}")
        
    depth = 0
    in_string = False
    escape = False
    end = -1
    
    # 스택 알고리즘으로 정확히 일치하는 마지막 '}' 를 찾아냅니다.
    for i in range(start, len(raw)):
        c = raw[i]
        if escape:
            escape = False
            continue
        if c == '\\':
            escape = True
            continue
        if c == '"':
            in_string = not in_string
            continue
            
        if not in_string:
            if c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    end = i
                    break
                    
    if end == -1:
        raise ValueError(f"JSON이 중간에 끊겼습니다(AI 출력 제한):\n{raw[:100]}...")
        
    s = raw[start:end+1]
    s = s.replace('\n', ' ').replace('\r', ' ')
    s = re.sub(r",\s*}", "}", s)
    s = re.sub(r",\s*]", "]", s)
    
    def _try(x):
        try: return clean_obj(json.loads(x))
        except Exception: return None

    r = _try(s)
    if r: return r
    r = _try(s.replace("\n", " ").replace("\r", ""))
    if r: return r
    fixed = re.sub(r",\s*}", "}", s)
    fixed = re.sub(r",\s*]", "]", fixed)
    r = _try(fixed)
    if r: return r
    raise ValueError(
        f"AI 응답 파싱 실패 — 다시 시도해주세요\n"
        f"원인: JSON 형식 오류 (AI 모델이 올바른 형식으로 응답하지 않음)\n"
        f"원본 (처음 200자): {raw[:200]}"
    )

def fetch_pixabay_url(query: str) -> str:
    """Pixabay API로 실사 배경 이미지 URL 반환. 키 없으면 빈 문자열."""
    key = st.session_state.get("pixabay_key", "").strip()
    if not key:
        return ""
    if not isinstance(st.session_state.bg_cache, dict):
        st.session_state.bg_cache = {}
    if query in st.session_state.bg_cache:
        return st.session_state.bg_cache[query]
    try:
        r = requests.get(
            "https://pixabay.com/api/",
            params={
                "key": key, "q": query, "image_type": "photo",
                "orientation": "horizontal", "per_page": 20,
                "safesearch": "true", "min_width": 1280, "order": "popular"
            },
            timeout=8,
        )
        if r.ok:
            hits = r.json().get("hits", [])
            if hits:
                hit = random.choice(hits[:min(len(hits), 10)])
                url = hit.get("largeImageURL") or hit.get("webformatURL", "")
                if url:
                    st.session_state.bg_cache[query] = url
                    return url
    except Exception:
        pass
    return ""


def build_bg_url(mood: str) -> str:
    """무드 → 배경 이미지 URL. Pixabay 우선, 없으면 picsum fallback."""
    if not mood:
        return ""
    text = mood.lower()
    found = []
    # 1단계: KO_BG 딕셔너리 매칭 (긴 키워드 우선)
    for ko, en in sorted(KO_BG.items(), key=lambda x: -len(x[0])):
        if ko.lower() in text:
            found = en.split()
            break
    # 2단계: 영어 단어 직접 추출 (3글자 이상으로 완화)
    if not found:
        eng = [w for w in re.findall(r"[a-zA-Z]{3,}", mood)
               if w.lower() not in ("this","that","with","from","have","been","very","some")]
        found.extend(eng[:3])
    # 3단계: 한글 첫 글자 계열로 다양한 fallback
    if not found:
        first = mood.strip()[:1]
        char_map = {
            "시":"city urban street","도":"city urban night",
            "밤":"night dark city","사":"people crowd busy",
            "건":"building architecture modern","자":"nature landscape outdoor",
            "바":"ocean sea waves","하":"sky clouds dramatic",
            "학":"study desk lamp focus","수":"water nature calm",
            "열":"fire passion energy","고":"ancient history stone",
            "새":"dawn morning misty","빌":"building skyscraper glass",
        }
        found = char_map.get(first, "atmospheric dramatic moody").split()
    core = list(dict.fromkeys(t.strip() for t in found))[:3]
    query = " ".join(core)
    pix = fetch_pixabay_url(query)
    if pix:
        return pix
    # 사진을 못 찾았을 경우 엉뚱한 사진 대신 배경색을 쓰도록 빈 값 반환
    return ""


# ══════════════════════════════════════════════════════
# AI 호출
#  [v8] 버그 수정: gpt-oss 모델은 reasoning_effort="none"을 받지 않아 매번 400 에러가 나고
#       조용히 백업 모델로 넘어가고 있었습니다. 모델별로 올바른 파라미터를 보냅니다.
# ══════════════════════════════════════════════════════
GROQ_FREE_TPM = 8000   # 무료 요금제: 모델마다 분당 8,000토큰 (입력 + 요청한 최대 출력 합계로 계산됨)

def _groq_free() -> bool:
    return not str(st.session_state.get("groq_tier", "")).startswith("Developer")

def _est_tokens(text: str) -> int:
    """대략적인 토큰 수 (한글 ≈ 1.3자/토큰, 그 외 ≈ 3.5자/토큰) — 넉넉하게 10% 더"""
    ko = len(re.findall(r"[가-힣]", text))
    return int((ko / 1.3 + (len(text) - ko) / 3.5) * 1.1) + 60

def _model_params(model: str) -> dict:
    if model.startswith("openai/gpt-oss"):
        # 무료 요금제에선 생각(추론) 토큰이 출력 한도를 잡아먹으므로 low
        return {"reasoning_effort": "low" if _groq_free() else "medium", "include_reasoning": False}
    if model.startswith("qwen/"):
        return {"reasoning_effort": "none"}
    return {}

def call_ai(prompt: str, system: str = "", max_tokens: int = 2000, temperature: float = 0.8) -> str:
    """[v14] 무료 요금제 한도(분당 8천 토큰)에 맞춰 출력 길이를 자동 조절하고,
    한도에 걸리면 다른 모델로 넘어갔다가 필요하면 잠시 기다려 다시 시도합니다."""
    key = st.session_state.api_key.strip()
    if not key:
        raise ValueError("API 키가 없습니다. 사이드바에서 gsk_... 키를 입력해주세요.")
    sys_parts = [system] if system else []
    sys_parts.append(
        "Return ONLY one valid JSON object. No markdown fences, no commentary. "
        "Write all copy in natural Korean as a senior Korean copywriter would. "
        "Never use Chinese characters, Japanese kana, or Indonesian/Malay words. "
        "English is allowed only for course names, eyebrow labels and the English tagline."
    )
    messages = [{"role": "system", "content": "\n\n".join(sys_parts)},
                {"role": "user", "content": prompt}]
    free = _groq_free()
    est_in = _est_tokens(messages[0]["content"] + prompt)
    errors, waits = [], []
    for rnd in range(2):                      # 1회차: 모델 순서대로 / 2회차: 한도 풀릴 때까지 기다린 뒤 다시
        if rnd == 1:
            if not waits:
                break
            time.sleep(min(max(waits), 45))
            waits = []
        for model in GROQ_MODELS:
            want = max_tokens + (1500 if model.startswith("openai/gpt-oss") else 0)
            if free:
                want = min(want, GROQ_FREE_TPM - est_in - 150)
                if want < 900:
                    errors.append(f"{model}: 입력이 길어 무료 한도(분당 8천 토큰) 안에 답할 공간이 부족"); continue
            body = {"model": model, "messages": messages, "temperature": temperature, "max_tokens": int(want),
                    "response_format": {"type": "json_object"}, **_model_params(model)}
            for attempt in range(3):
                try:
                    resp = requests.post(GROQ_URL,
                                         headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                                         json=body, timeout=120)
                except Exception as e:
                    errors.append(f"{model}: 네트워크 오류 {e}"); break
                if resp.status_code == 401:
                    raise Exception("🔑 API 키 오류 — console.groq.com에서 확인해주세요.")
                try:
                    msg = resp.json().get("error", {}).get("message", "") if not resp.ok else ""
                except Exception:
                    msg = resp.text[:200]
                if resp.status_code == 429:
                    if "per day" in msg or "(TPD)" in msg or "(RPD)" in msg:
                        errors.append(f"{model}: 오늘 사용량 소진"); break
                    try:
                        waits.append(float(resp.headers.get("retry-after") or 20))
                    except Exception:
                        waits.append(20)
                    errors.append(f"{model}: 분당 한도 — 다른 모델로"); break
                if resp.status_code == 413 and attempt < 2:
                    # 요청이 분당 한도보다 큼 → 출력 길이를 줄여 다시
                    m = re.search(r"Limit (\d+), Requested (\d+)", msg)
                    if m:
                        over = int(m.group(2)) - int(m.group(1))
                        body["max_tokens"] = int(body["max_tokens"]) - over - 200
                        if body["max_tokens"] >= 900:
                            continue
                    errors.append(f"{model}: 요청이 한도보다 큼"); break
                if resp.status_code == 400 and "response_format" in body:
                    # JSON 모드나 파라미터를 지원하지 않는 모델 → 한 번 더 단순하게 시도
                    body.pop("response_format", None)
                    body.pop("include_reasoning", None)
                    continue
                if not resp.ok:
                    errors.append(f"{model}: HTTP {resp.status_code} {(msg or resp.text)[:150]}"); break
                try:
                    data = resp.json()
                    text = data["choices"][0]["message"]["content"]
                    finish = data["choices"][0].get("finish_reason")
                except Exception as e:
                    errors.append(f"{model}: 응답 파싱 실패 {e}"); break
                if text and text.strip():
                    if finish == "length" and not text.rstrip().endswith("}"):
                        errors.append(f"{model}: 답이 길이 한도에서 잘림"); break
                    st.session_state["_last_model"] = model
                    st.session_state["_last_model_errors"] = errors
                    return text
                errors.append(f"{model}: 빈 응답"); break
    hint = (" · 무료 요금제 한도일 가능성이 큽니다. 1분 뒤 다시 누르거나, Groq에 카드를 등록해 Developer 요금제로 바꾸면 해결됩니다."
            if free and any("한도" in e or "소진" in e for e in errors) else "")
    raise Exception("모든 모델 실패 — " + " / ".join(errors[-4:]) + hint)

# ══════════════════════════════════════════════════════
# AI 생성 함수
# ══════════════════════════════════════════════════════
# ── 무드별 색상 힌트 (AI 가이드) ──────────────────
MOOD_COLOR_HINTS = {
    "야구장":"배경 #020008 거의검정, 강조색 #FF2244 크림슨레드, 서브 #FF6688, 텍스트 #F5F5FF, 레이아웃 typographic, 폰트 Black Han Sans bold",
    "야구":"배경 #030008 다크, 강조색 #FF2244 레드, 레이아웃 typographic, 폰트 bold sans",
    "경기장":"배경 #020008, 강조색 #FF4400 오렌지레드, 레이아웃 typographic",
    "축구장":"배경 #041200 극다크그린, 강조색 #00FF6A 형광그린 또는 #FFFFFF 화이트, 텍스트 #F0FFF0 밝은민트, 레이아웃 typographic, 폰트 Black Han Sans, 배경이미지 football+pitch+floodlight+night",
    "축구":"배경 #051505 다크그린블랙, 강조색 #7CFC00 잔디그린 또는 #FF4400 레드, 텍스트 #F5FFF5, 레이아웃 typographic",
    "사이버펑크":"배경 #020008 극도어두움, 강조색 #A855F7 보라+#06B6D4 사이언, 레이아웃 typographic, 폰트 Orbitron",
    "네온":"배경 #030308, 강조색 #AAFF00 네온그린 또는 #FF00FF 마젠타, 레이아웃 typographic",
    "이집트":"배경 #0A0600 다크앰버, 강조색 #C8975A 골드, 서브 #F5C842, 레이아웃 editorial_bold",
    "황금":"배경 #080400 거의검정, 강조색 #F59E0B 앰버골드, 레이아웃 immersive",
    "도서관":"배경 #060300 다크세피아, 강조색 #C8975A 골드, 레이아웃 editorial_bold",
    "책":"배경 #080400, 강조색 #C8975A 골드/세피아, 레이아웃 editorial_bold",
    "오로라":"배경 #020810 극야, 강조색 #06B6D4 청록+#A855F7 보라, 레이아웃 immersive",
    "우주":"배경 #030712 우주흑, 강조색 #7C3AED 보라, 레이아웃 typographic",
    "불꽃":"배경 #0D0705, 강조색 #FF4500 파이어오렌지, 레이아웃 typographic",
    "벚꽃":"배경 #FBF6F4 밝은분홍, 강조색 #E8386D, 레이아웃 editorial_bold",
    "겨울":"배경 #F0F4F8 밝은, 강조색 #1E40AF 겨울블루, 레이아웃 split",
    "에시드":"배경 #030703, 강조색 #AAFF00 에시드그린, 레이아웃 typographic, btn-p색 검정",
    "ABPS":"배경 #030703 순수블랙, 강조색 #AAFF00 형광그린, 폰트 Space Grotesk, 레이아웃 typographic",
    "흑백":"배경 #F5F5F0 오프화이트, 강조색 #1A1A1A, 레이아웃 billboard, 폰트 Space Grotesk",
    "빈티지":"배경 #0C0A06 세피아다크, 강조색 #C8975A, 레이아웃 editorial_bold",
}

def gen_concept(seed: dict) -> dict:
    mood = seed.get("mood","")
    ptype = st.session_state.get("purpose_type", "신규 커리큘럼")
    ptype_hint = PURPOSE_THEME_HINTS.get(ptype, "")
    color_hint = ""
    for kw, hint in MOOD_COLOR_HINTS.items():
        if kw.lower() in mood.lower():
            color_hint = f"\n\n⚠️ 색상 필수 지침: {hint}"
            break
            
    lg = {"brutal":"sharp 0px radius, heavy uppercase, raw contrast",
          "editorial":"serif italic, generous whitespace, asymmetric grid",
          "minimal":"extreme whitespace, thin weights, single accent",
          "magazine":"mixed type scales, editorial grid, ruled lines",
          "immersive":"full-bleed dark, glowing accents, depth layers",
          "organic":"rounded 16-24px, natural tones",
          "modern":"clean grid, 8-12px radius",
          "mono":"monospace terminal, grid-based"}.get(seed.get("layout","auto"),"choose best fit")
    fg = {"serif":"Cormorant Garamond or Playfair Display",
          "sans":"Space Grotesk or Plus Jakarta Sans",
          "display":"Bebas Neue or Black Han Sans",
          "mono":"Space Grotesk or IBM Plex Mono",
          "auto":"choose boldly based on mood"}.get(seed.get("font","auto"),"choose boldly")
          
    prompt = f"""한국 교육 랜딩페이지 디자인 생성. 당신은 Apple, Stripe의 수석 웹 디자이너입니다.

무드: "{mood}"
레이아웃: {seed.get("layout","auto")} ({lg})
폰트: {fg}
파티클: {seed.get("particle","none")}
{color_hint}

디자인 규칙:
- 색상은 무드와 100% 일치해야 함 (야구장=짙은레드/블랙, 에시드=블랙/형광그린, 벚꽃=분홍/흰색 등)
- ⚠️ 대비(contrast) 필수: bg가 어두우면(#000~#333) textHex는 반드시 밝게(#E0 이상), bg가 밝으면(#EEE~#FFF) textHex는 어둡게(#111~#333). 배경과 텍스트 계열이 비슷하면 절대 안 됨
- ⚠️ c1(강조색)은 bg 위에서 확실히 눈에 띄는 색이어야 함 — bg와 같은 계열 금지
- displayFont: 반드시 Google Fonts에 실제로 존재하는 폰트만. 권장: 'Black Han Sans'(한국어 두껍), 'Noto Sans KR', 'Nanum Gothic', 'Bebas Neue'(영문), 'Space Grotesk'(영문)
- 존재하지 않는 폰트명 절대 금지 (예: 'Korean Display', 'Bold Korean' 등 실제 없는 폰트)
- heroStyle: "typographic"(배경색+거대타이포), "cinematic"(다크포토+영화), "billboard"(초대형텍스트), "editorial_bold"(에디토리얼), "split"(2컬럼), "immersive"(풀스크린포토) 중 무드에 맞는 것
- 어두운 테마는 c4와 bg가 완전 다른 색이어야 함 (c4=가장어두운 bg=약간밝은)
- extraCSS 내부 따옴표는 반드시 작은따옴표(') 사용
- extraCSS 필드는 최대한 짧게 작성하세요 (토큰 초과 방지).
- ⚠️ 쨍하고 눈 아픈 원색(순수 빨강, 순수 파랑 등)은 절대 피하세요. 채도를 약간 낮춘 세련된 톤(Pastel, Muted, or Deep)을 사용하세요.
- ⚠️ 배경이 어두울 때는 완전한 검정(#000000)보다 딥 차콜(#0A0A0A, #111111)이나 딥 네이비(#050A15)를 쓰면 훨씬 세련되어 보입니다.
- ⚠️ 텍스트 가독성은 생명입니다. 배경이 어두우면 텍스트는 무조건 #F5F5F0 같은 부드러운 흰색을, 배경이 밝으면 #111111 같은 먹색을 쓰세요.
- c1(강조색)은 버튼과 포인트 테두리에 쓰입니다. 배경과 확연히 구분되는 감각적인 색(예: 네온 그린, 코발트 블루, 앰버 골드, 코랄 핑크 등) 하나만 선택해 시선을 집중시키세요.
- displayFont: 반드시 Google Fonts에 실제로 존재하는 폰트만. 권장: 'Black Han Sans', 'Noto Sans KR', 'Bebas Neue', 'Space Grotesk', 'Playfair Display'
- heroStyle: "typographic", "cinematic", "billboard", "editorial_bold", "split", "immersive" 중 무드에 가장 잘 맞는 것.

JSON만 반환 (한 줄, extraCSS 필드 제외):
{{"name":"2-4글자+이모지","dark":true,"heroStyle":"typographic","c1":"#hex","c2":"#hex","c3":"#hex","c4":"#hex","bg":"#hex","bg2":"#hex","bg3":"#hex","textHex":"#hex","textRgb":"r,g,b","bdAlpha":"rgba(r,g,b,.15)","displayFont":"Google Font name","bodyFont":"Noto Sans KR","fontWeights":"400;700;900","displayFontWeights":"400;700","borderRadiusPx":8,"btnBorderRadiusPx":100,"particle":"{seed.get('particle','none')}","ctaGradient":"linear-gradient(135deg,#hex,#hex)"}}"""
    result = safe_json(call_ai(prompt, max_tokens=1400))
    # extraCSS 기본값 보정
    if not result.get("extraCSS") or len(result.get("extraCSS","")) < 30:
        result["extraCSS"] = ".sec{padding:clamp(60px,8vw,100px) clamp(28px,6vw,72px)}.card{border-radius:var(--r,4px)}"
    # 이름 검증
    name = result.get("name","")
    generic = ["한국","교육","랜딩","페이지","강사","수능","학습","공부","스터디","강의"]
    if not name or any(g in name for g in generic) or len(name) > 12:
        mood_word = mood.split()[0][:4] if mood else "NEW"
        result["name"] = mood_word + " 🎨"
    # particle 자동 추론
    mood_l = mood.lower()
    if result.get("particle","none") == "none":
        if any(k in mood_l for k in ["눈","겨울","snow","사찰"]): result["particle"] = "snow"
        elif any(k in mood_l for k in ["벚꽃","봄","꽃"]): result["particle"] = "petals"
        elif any(k in mood_l for k in ["우주","별","cosmos"]): result["particle"] = "stars"
        elif any(k in mood_l for k in ["불꽃","파이어","ember"]): result["particle"] = "embers"
        elif any(k in mood_l for k in ["황금","gold","이집트","앰버"]): result["particle"] = "gold"
        elif any(k in mood_l for k in ["단풍","낙엽","숲"]): result["particle"] = "leaves"
    result = _ensure_contrast(result)
    return result


def _get_instructor_context() -> str:
    """[v8] 강사 정보 요약 — 예전 버전은 이력 문장 속 시리즈명을 강좌명으로 치환하다가
    '2028 2028 KISS LOGIC LOGIC' 같은 깨진 문장을 AI에게 넘기고 있었습니다."""
    ip     = st.session_state.get("inst_profile") or {}
    name   = st.session_state.get("instructor_name", "")
    subj   = st.session_state.get("subject", "")
    plabel = st.session_state.get("purpose_label", "")
    norm = lambda x: re.sub(r"[\s'’]", "", str(x)).lower()
    lines = [f"- 강사: {name} 선생님 ({subj})" if name else f"- 과목: {subj}"]
    if ip.get("found"):
        if ip.get("teachingStyle"):
            lines.append(f"- 수업 스타일(참고): {ip['teachingStyle']}")
        if ip.get("strength"):
            lines.append(f"- 강점 키워드(참고): {ip['strength']}")
        if ip.get("slogan"):
            lines.append(f"- 강사 슬로건(참고용, 문구에 그대로 쓰지 말 것): {ip['slogan']}")
        others = []
        for m in list(ip.get("signatureMethods") or []) + list(ip.get("curriculum_series") or []):
            if not m or m == "없음":
                continue
            if plabel and (norm(m) in norm(plabel) or norm(plabel) in norm(m)):
                continue
            if m not in others:
                others.append(m)
        if others:
            lines.append(f"- 같은 강사의 다른 시리즈(이번 페이지에서는 언급 금지): {', '.join(others)}")
    return "\n".join(lines)

# ═══════════════════════════════════════════════════════
# [v8] 문구 품질 검사(lint) + 1회 자동 고쳐쓰기
#  - 예전: 정규식으로 'D-100'만 잘라내서 "수능 , 마지막 기회" 같은 깨진 문장이 남음
#  - 지금: 위반 필드만 골라 AI에게 다시 쓰게 하고, 그래도 남으면 '문장 단위'로 제거
# ═══════════════════════════════════════════════════════
_DDAY_ANY_RE = re.compile(
    r'D\s?[-–—]\s?\d{1,3}(?!\d)'
    r'|\d{1,3}\s?(?:일|주)\s?(?:남|전|앞|뒤)'
    r'|남은\s?\d{1,3}\s?(?:일|주|개월)'
    r'|백\s?일|100\s?일', re.I)
_FAKE_NUM_RE = re.compile(
    r'\d\s?등급\s?(?:→|->|에서|➜)\s?\d\s?등급'
    r'|\d{1,3}(?:\.\d)?\s?%'
    r'|합격생\s?\d|만족도|\d+\s?만\s?명'
    r'|\d+\s?(?:주|일|개월)\s?만에')
CLICHE_WORDS = [
    "체계적", "최고의", "함께라면", "의 비밀", "비법", "극대화", "혁신", "여정", "첫걸음",
    "새로운 차원", "한계를 넘어", "잠재력", "꿈을 응원", "놀라운 변화", "성공의 열쇠",
    "하는 당신", "당신을 위한", "지금 바로 시작하세요", "압도적인 결과", "차원이 다른",
    "와 함께하면", "과 함께하면", "와 함께라면", "과 함께라면", "두렵지 않", "해답을 찾", "자신감을 얻", "한 걸음 나아",
    "잡아드립니다", "책임지겠습니다", "완벽하게 대비",
]
_SKIP_LINT_KEYS = {"bannerVisual", "introVisual", "whyVisual", "concept", "videoUrl",
                   "bg_photo_url", "custom_section_data", "course_copy", "textbook_copy",
                   "_alts", "_needs", "hidden"}

def _walk(obj, fn, path=""):
    """문자열 필드마다 fn(path, text) → 새 text"""
    if isinstance(obj, str):
        return fn(path, obj)
    if isinstance(obj, dict):
        return {k: (v if k in _SKIP_LINT_KEYS else _walk(v, fn, f"{path}.{k}" if path else k)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_walk(v, fn, f"{path}[{i}]") for i, v in enumerate(obj)]
    return obj

def normalize_highlight(text: str) -> str:
    """[[ ]] 강조는 문자열당 1개만 남기고, 짝이 안 맞는 괄호는 제거"""
    if "[[" not in text and "]]" not in text:
        return text
    seen = {"n": 0}
    def _keep_first(m):
        seen["n"] += 1
        return m.group(0) if seen["n"] == 1 else m.group(1)
    text = re.sub(r'\[\[(.+?)\]\]', _keep_first, text)
    if text.count("[[") != text.count("]]"):
        text = text.replace("[[", "").replace("]]", "")
    return text

def _user_facts() -> str:
    """MD가 직접 입력한 정보 — 여기 있는 숫자·날짜는 '확인된 사실'로 보고 통과"""
    keys = ("_last_ctx", "course_info", "textbook_info", "event_info", "purpose_label", "metaphor")
    return re.sub(r"\s", "", " ".join(str(st.session_state.get(k) or "") for k in keys))

def _allowed_hit(hit: str, season: dict, facts: str) -> bool:
    h = re.sub(r"\s", "", hit)
    return (season["dday_on"] and h == season["dday_str"]) or (h and h in facts)

def lint_copy(cp: dict) -> dict:
    """{최상위키: [문제 설명,...]} 반환"""
    season = get_season()
    facts = _user_facts()
    issues = {}
    def _chk(path, t):
        top = re.split(r'[.\[]', path)[0]
        for m in _DDAY_ANY_RE.finditer(t):
            if not _allowed_hit(m.group(0), season, facts):
                issues.setdefault(top, []).append(f"근거 없는 남은 일수 표현 '{m.group(0)}'")
        for m in _FAKE_NUM_RE.finditer(t):
            if not _allowed_hit(m.group(0), season, facts):
                issues.setdefault(top, []).append(f"확인되지 않은 수치 '{m.group(0)}'")
        for w in CLICHE_WORDS:
            if w in t:
                issues.setdefault(top, []).append(f"상투적 표현 '{w}'")
        return t
    _walk(cp, _chk)
    return {k: sorted(set(v)) for k, v in issues.items()}

def _drop_bad_sentences(text: str) -> str:
    season = get_season()
    facts = _user_facts()
    parts = re.split(r'(?<=[.!?。])\s+|\n', text)
    keep = []
    for p in parts:
        bad = any(not _allowed_hit(m.group(0), season, facts)
                  for m in list(_DDAY_ANY_RE.finditer(p)) + list(_FAKE_NUM_RE.finditer(p)))
        if not bad:
            keep.append(p)
    return " ".join(keep).strip() if keep else ""

def polish_copy(cp: dict, brief: str) -> dict:
    """lint → 위반 필드만 1회 재작성 → 남은 건 문장 단위 제거"""
    cp = _walk(cp, lambda p, t: normalize_highlight(t))
    issues = lint_copy(cp)
    if issues:
        targets = {k: cp[k] for k in issues if k in cp}
        problems = "\n".join(f"- {k}: {', '.join(v)}" for k, v in issues.items())
        prompt = (
            f"{brief}\n\n아래 JSON 필드에 문제가 있습니다. 같은 키·같은 구조로, 문제만 없앤 새 문구를 쓰세요.\n"
            f"뜻과 길이는 비슷하게, 숫자를 지우는 대신 구체적인 장면이나 행동으로 바꾸세요.\n\n"
            f"[문제]\n{problems}\n\n[현재 값]\n{json.dumps(targets, ensure_ascii=False)}\n\nJSON만 반환:"
        )
        try:
            fixed = safe_json(call_ai(prompt, max_tokens=2000, temperature=0.6))
            for k, v in fixed.items():
                if k in targets and type(v) == type(targets[k]):
                    cp[k] = v
        except Exception:
            pass
    # 최후 안전장치: 그래도 남은 날짜·수치 문장은 '문장째' 제거 (단어만 잘라 깨진 문장 만들지 않음)
    def _final(path, t):
        season, facts = get_season(), _user_facts()
        hits = list(_DDAY_ANY_RE.finditer(t)) + list(_FAKE_NUM_RE.finditer(t))
        if any(not _allowed_hit(m.group(0), season, facts) for m in hits):
            return _drop_bad_sentences(t)   # 전부 위반이면 빈 칸(→ 섹션 재생성 버튼으로 다시 쓰기)
        return t
    cp = _walk(cp, _final)
    cp = _walk(cp, lambda p, t: normalize_highlight(t))
    return cp

# ═══════════════════════════════════════════════════════
# [v11] 교정 패스 — 맞춤법·어법·어색한 표현만 고치는 마지막 단계
#  (예: '지문을 읽은 게 두려워졌습니다', '내용이 멍들어서', '첫 단추를 채우세요' 같은 오류)
# ═══════════════════════════════════════════════════════
PROOF_SKIP_KEYS = {"type", "variant", "nav", "pack", "pct", "no", "concept_en", "_reviews_sample", "videoUrl", "bg_photo_url",
                   "_alts", "_needs", "hidden", "layout"}

def proofread_copy(obj, label: str = ""):
    """문자열만 골라 교정 → 같은 구조로 되돌림. 실패하면 원본 그대로."""
    if not st.session_state.get("api_key"):
        return obj
    flat = {}
    def _collect(o, path):
        if isinstance(o, str):
            if re.search(r"[가-힣]", o) and len(o) >= 4:
                flat[path] = o
        elif isinstance(o, dict):
            for k, v in o.items():
                if k not in PROOF_SKIP_KEYS:
                    _collect(v, f"{path}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                _collect(v, f"{path}/{i}")
    _collect(obj, "")
    if not flat:
        return obj
    prompt = (
        "당신은 출판사 교정 편집자입니다. 아래 JSON 값(한국어 광고 문구)을 교정하세요.\n"
        "[고칠 것] 맞춤법·띄어쓰기, 잘못된 어미·조사(예: '읽은 두려움'→'읽는 두려움'), 뜻이 뒤집히거나 어색한 표현"
        "(예: '첫 단추를 채우다'→'첫 단추를 끼우다', '내용이 멍들다'→'내용이 흐려지다'), 번역투, 같은 말 반복, "
        "억지로 붙인 비유(예: '문장은 파도, 우리는 서퍼다' → 비유를 빼고 평이하게).\n"
        "[고치지 말 것] 의미, 사실, 숫자, 강좌명·영문, [[ ]]·「 」·** 표시, 문장 길이. 새 내용 추가 금지. 이미 자연스러우면 그대로 둡니다.\n"
        f"[강좌명] {label}\n\n"
        f"{json.dumps(flat, ensure_ascii=False)}\n\n"
        "같은 키를 가진 JSON 하나만 반환:"
    )
    try:
        fixed = safe_json(call_ai(prompt, max_tokens=max(1500, len(prompt)), temperature=0.2))
    except Exception:
        return obj
    def _apply(o, path):
        if isinstance(o, str):
            v = fixed.get(path)
            if isinstance(v, str) and v.strip() and 0.6 <= len(v) / max(len(o), 1) <= 1.5:
                return v
            return o
        if isinstance(o, dict):
            return {k: (v if k in PROOF_SKIP_KEYS else _apply(v, f"{path}/{k}")) for k, v in o.items()}
        if isinstance(o, list):
            return [_apply(v, f"{path}/{i}") for i, v in enumerate(o)]
        return o
    return _apply(obj, "")

# ═══════════════════════════════════════════════════════
# [v8] 공통 브리프 — 전체 생성·섹션 재생성이 같은 기준을 쓰도록
# ═══════════════════════════════════════════════════════
def build_copy_brief(ctx: str = "") -> str:
    plabel = st.session_state.get("purpose_label", "").strip()
    subj   = st.session_state.get("subject", "영어")
    tgt    = st.session_state.get("target", "")
    tone   = COPY_TONES.get(st.session_state.get("copy_tone"), list(COPY_TONES.values())[0])
    angle  = PAGE_ANGLES.get(st.session_state.get("page_angle", ""), "")
    metaphor = st.session_state.get("metaphor", "").strip()
    concept  = st.session_state.get("_concept") or {}
    course_info   = st.session_state.get("course_info", "").strip()
    textbook_info = st.session_state.get("textbook_info", "").strip()
    event_info    = st.session_state.get("event_info", "").strip()

    parts = [
        "당신은 대성마이맥 컨텐츠기획실의 시니어 카피라이터입니다. 실제 강사 PR 페이지(상세페이지)에 바로 들어갈 문구를 씁니다.",
        STYLE_GUIDE,
        season_prompt_block(),
        "[강좌 정보 — 이 안에 없는 사실(경력, 수치, 교재 구성, 기간, 가격)은 지어내지 말 것]",
        f"- 강좌명(워드마크): {plabel or '(미입력)'}",
        f"- 과목: {subj} / 수강 대상: {tgt}",
        _get_instructor_context(),
    ]
    if course_info:   parts.append(f"- 강좌 상세(MD 입력): {course_info}")
    if textbook_info: parts.append(f"- 교재 정보(MD 입력): {textbook_info}")
    if event_info:    parts.append(f"- 이벤트 일정·조건(MD 입력, 이 값만 사용): {event_info}")
    if ctx:           parts.append(f"- 페이지 기획 메모(MD 입력, 최우선): {ctx}")
    if metaphor:
        parts.append(f"- 컨셉 메타포(지정): {metaphor} — 이 비유 하나로 페이지 전체를 끌고 갈 것. 단어 반복보다 이미지로.")
    elif concept.get("metaphor"):
        parts.append(f"- 이 페이지의 메타포(앞서 정함): {concept.get('metaphor')} / 키워드: {concept.get('keyword','')}")
    parts.append(f"[어조] {tone}")
    if angle:
        parts.append(f"[기획 앵글] {angle}")
    parts.append("[강좌명 규칙] 강좌명은 원문 그대로. 변형·합성 신조어 금지. 한 문장에 강좌명을 두 번 넣지 말 것.")
    return "\n".join(parts)

COPY_SCHEMAS = {
    "신규 커리큘럼": """{
 "concept": {"metaphor": "강좌명에서 뽑은 비유 하나 (예: 계단, 응축)", "keyword": "페이지를 관통하는 단어 하나"},
 "bannerSub": "히어로 상단 작은 라벨. 학년도·과목·대상 (예: 2028 수능 영어 · 고3·N수)",
 "bannerKicker": "워드마크 바로 위 한 줄. 강좌를 비유로 정의 (14~26자)",
 "bannerTitle": "강좌명 그대로",
 "bannerLead": "워드마크 아래 설명 1~2문장. 핵심어 하나만 [[ ]] (30~60자)",
 "brandTagline": "영문 슬로건 한 문장 (4~8단어)",
 "bannerTags": ["핵심 키워드", "핵심 키워드", "핵심 키워드"],
 "ctaCopy": "버튼 문구 (예: 수강신청 하기)",
 "whyEyebrow": "영문 2~3단어 (예: THE PROBLEM)",
 "whyTitle": "학생이 실제로 겪는 장면을 질문이나 단정으로. 핵심어 하나 [[ ]]. 30자 이내",
 "whySub": "그 장면의 원인을 짚는 진단 한 문장 (25~50자)",
 "whyReasons": [["01", "증상 이름 4~10자", "학생 목소리 같은 상황 한 문장 + 이 강좌가 바꾸는 것 한 문장 (50~90자)"], ["02", "", ""], ["03", "", ""]],
 "introEyebrow": "영문 2~3단어 (예: THE SOLUTION)",
 "introTitle": "강좌의 정체를 밝히는 선언. 예: '이게 바로, [[강좌명]]입니다.' (25자 이내)",
 "introDesc": "이 강좌가 무엇을 어떻게 다루는지. 입력된 정보 안에서 구체적으로 (80~150자)",
 "introBio": "강사 또는 강좌의 한 줄 포지션 (20~40자)",
 "videoTitle": "OT 영상 섹션 제목 (20자 이내, 핵심어 [[ ]])",
 "videoSub": "영상에서 확인할 수 있는 것 한 문장 (20~40자)",
 "curriculumEyebrow": "영문 (예: ROADMAP)",
 "curriculumTitle": "커리큘럼 섹션 제목 (25자 이내, 핵심어 [[ ]])",
 "curriculumSub": "단계를 밟으면 무엇이 달라지는지 한 문장 (20~45자)",
 "curriculumSteps": [["01", "단계명 2~8자", "이 단계에서 하는 것 + 끝나면 달라지는 것 (40~70자)", "기간 — 입력 정보에 없으면 빈 문자열"], ["02", "", "", ""], ["03", "", "", ""], ["04", "", "", ""]],
 "targetTitle": "수강 대상 섹션 제목 (20자 이내)",
 "targetItems": ["학생이 '내 얘기다' 할 구체 상황 (25~45자)", "", "", ""],
 "reviews": [["예시 후기 — 수치·과장 없이 공부 방식이 어떻게 바뀌었는지 (40~80자)", "김*우", "고3"], ["", "", ""], ["", "", ""]],
 "faqs": [["학생이 실제로 물어볼 질문", "입력 정보 기반 답변. 모르는 내용은 [확인 필요]"], ["", ""], ["", ""], ["", ""]],
 "ctaTitle": "마무리 제목 (25자 이내, 핵심어 [[ ]])",
 "ctaSub": "신청을 미루지 않을 이유 한 문장 — 시기 정보 안에서 (25~50자)",
 "ctaBadge": "짧은 라벨 (예: 2028 신규 개강)",
 "bannerVisual": "디자이너용 키비주얼 디렉션: 메타포를 어떤 오브젝트·색·구도로 보여줄지 (60~120자)",
 "introVisual": "디자이너용 디렉션 (40~80자)",
 "whyVisual": "디자이너용 디렉션 (40~80자)"
}""",
    "이벤트": """{
 "concept": {"metaphor": "이벤트 컨셉 비유 하나", "keyword": "키워드 하나"},
 "bannerSub": "상단 라벨 (예: 2028 KISS 수강생 EVENT)",
 "bannerKicker": "이벤트를 한 줄로 정의 (14~26자)",
 "bannerTitle": "이벤트명 또는 강좌명 (15자 이내)",
 "bannerLead": "참여하면 무엇을 받는지 1~2문장, 핵심어 [[ ]] (30~60자)",
 "brandTagline": "영문 한 문장", "bannerTags": ["", "", ""], "ctaCopy": "버튼 문구",
 "eventTitle": "이벤트 개요 제목 (20자 이내)", "eventDesc": "참여 방법 요약 (40~80자)",
 "eventDetails": [["📅", "이벤트 기간", "MD 입력값, 없으면 [기간 입력]"], ["🎯", "참여 대상", "값"], ["🎁", "혜택", "값"]],
 "benefitsTitle": "혜택 섹션 제목 (20자 이내)",
 "eventBenefits": [{"no": "01", "icon": "이모지 1개", "title": "혜택명", "desc": "40~70자", "badge": "8자 이내"}, {"no": "02", "icon": "", "title": "", "desc": "", "badge": ""}, {"no": "03", "icon": "", "title": "", "desc": "", "badge": ""}],
 "deadlineTitle": "마감 안내 제목 (20자 이내)", "deadlineMsg": "마감 조건 안내 (40~80자, 날짜는 MD 입력값만)",
 "reviews": [["예시 후기 40~80자", "김*우", "고3"], ["", "", ""], ["", "", ""]],
 "ctaTitle": "마무리 제목 (핵심어 [[ ]])", "ctaSub": "25~50자", "ctaBadge": "짧은 라벨"
}""",
    "기획전": """{
 "concept": {"metaphor": "기획전 컨셉 비유 하나", "keyword": "키워드 하나"},
 "festHeroTitle": "기획전명 (15자 이내)", "festHeroCopy": "한 줄 정의 (14~26자)",
 "festHeroSub": "무엇을 한 번에 얻는지 (40~70자)", "brandTagline": "영문 한 문장",
 "festHeroStats": [], "festLineupTitle": "라인업 제목 (20자 이내)", "festLineupSub": "30~50자",
 "festLineup": [{"name": "강사명(입력값만, 없으면 [강사명])", "tag": "분야", "tagline": "30~50자", "badge": "8자 이내", "emoji": ""}],
 "festBenefitsTitle": "혜택 제목", "festBenefits": [{"no": "01", "icon": "", "title": "혜택명", "desc": "40~70자", "badge": "8자 이내"}],
 "festCtaTitle": "마무리 제목 (핵심어 [[ ]])", "festCtaSub": "30~60자"
}""",
}

def gen_copy(ctx: str, ptype: str, tgt: str, plabel: str) -> dict:
    st.session_state["_concept"] = None          # 새 페이지마다 메타포 새로 정함
    brief = build_copy_brief(ctx)
    schema = COPY_SCHEMAS.get(ptype, COPY_SCHEMAS["신규 커리큘럼"])
    prompt = (
        f"{brief}\n\n"
        "[작성 순서] 먼저 concept(메타포·키워드)를 정하고, 그 메타포로 나머지 필드를 쓰세요. "
        "각 필드 설명의 글자 수를 지키고, 빈 칸 예시(\"\")도 같은 형식으로 채우세요.\n\n"
        f"JSON만 반환:\n{schema}"
    )
    result = safe_json(call_ai(prompt, max_tokens=4000))
    plabel = st.session_state.get("purpose_label", "").strip()
    result = clean_obj(result)
    result = ban_other_curricula(result, plabel)
    if ptype != "이벤트":
        result = ensure_course_name_in_title(result, plabel)
    if isinstance(result.get("concept"), dict):
        st.session_state["_concept"] = result["concept"]
    result = polish_copy(result, brief)
    result = proofread_copy(result, plabel)
    if result.get("reviews"):
        result["_reviews_sample"] = True   # AI 예시 후기 표시(실제 후기로 교체 전까지 미리보기에 안내 노출)
    return result

SEC_LAYOUT_VARIANTS = {
    "why": [
        "가로 2컬럼: 왼쪽 고정 타이틀, 오른쪽 스크롤 카드 리스트 (현재 스타일)",
        "세로 풀와이드 3열 그리드: 각 이유를 큰 번호+아이콘+설명 카드로",
        "타임라인 스타일: 세로 중앙선 기준 좌우 교차 배치",
        "배경색 반전 블록: 각 이유가 배경색이 번갈아 바뀌는 풀와이드 스트라이프",
        "아코디언 없이 펼쳐진 Q&A 스타일: 질문형 제목 + 아래 답변",
    ],
    "curriculum": [
        "왼쪽 타임라인 + 오른쪽 단계 카드 (현재 스타일)",
        "수평 스텝퍼: 가로로 나열된 화살표 연결 단계",
        "크게 번호만 보이는 풀스크린 슬라이드 느낌 세로 배치",
        "체크리스트 스타일: 완료 표시 + 단계명 + 기간 뱃지",
        "좌우 지그재그: 홀수 단계 왼쪽, 짝수 단계 오른쪽",
    ],
    "target": [
        "2컬럼 엇갈린 카드 (현재 스타일)",
        "체크마크 리스트: 큰 체크아이콘 + 한 줄 설명",
        "페르소나 카드: 이름·학년·고민이 적힌 사람 카드 형식",
        "NOT/YES 대비형: 왼쪽 '이런 분은 아님', 오른쪽 '이런 분께 딱'",
        "숫자 강조형: 01~04 번호가 매우 크고, 옆에 설명 텍스트",
    ],
    "reviews": [
        "마소너리 그리드 + 첫 카드 풀와이드 강조 (현재 스타일)",
        "트위터/SNS 카드 스타일: 프로필 이니셜 + 멘션 형식",
        "필름스트립: 가로 스크롤 느낌의 카드 나열",
        "큰 인용부호 강조: 배경에 거대한 따옴표, 텍스트 중앙 배치",
        "점수 카드: 별점 그래프 + 변화 수치 강조",
    ],
    "intro": [
        "3컬럼 그리드: 소개/프로필/시그니처 (현재 스타일)",
        "좌우 2분할: 왼쪽 큰 이름+슬로건, 오른쪽 상세",
        "세로 스크롤형: 제목→설명→메서드 순서로 풀와이드",
        "타임라인형 경력: 연도별 주요 커리큘럼 히스토리",
        "임팩트 숫자 강조: 강의 연차, 수강생 수 등 큰 숫자 먼저",
    ],
    "faq": [
        "왼쪽 고정 타이틀 + 오른쪽 아코디언 (현재 스타일)",
        "탭 방식: 카테고리 탭(수강/교재/환불) + 내용",
        "2컬럼 그리드: 질문-답변 쌍을 카드로 나란히",
        "채팅 버블: 질문은 왼쪽 말풍선, 답변은 오른쪽 말풍선",
        "번호 리스트: Q1~Q5를 순서대로 풀와이드 블록으로",
    ],
    "banner": [
        "풀스크린 배경 + 하단 정렬 텍스트 (현재 typographic 스타일)",
        "중앙 정렬 히어로: 제목+리드+버튼이 화면 정중앙",
        "왼쪽 정렬 + 오른쪽 강의 정보 미니카드",
        "초대형 타이포만: 배경색 + 글자만 가득한 임팩트",
        "상단 브랜드바 + 중앙 콘텐츠 + 하단 통계",
    ],
    "cta": [
        "다크 그라디언트 배경 + 중앙 버튼 (현재 스타일)",
        "풀와이드 두 컬럼: 왼쪽 제목, 오른쪽 버튼+서브텍스트",
        "카운트다운 타이머 포함 긴박감 CTA",
        "소셜 프루프 포함: 별점 + 수강생 수 + 버튼",
        "배경 패턴 + 버튼만 크게: 미니멀 CTA",
    ],
}
import random as _random

# [v8] 랜덤 '문구 스타일 룰렛'(사이비 교주형, 감성 새벽형 등)은 제거했습니다.
#      톤은 사이드바의 '카피 어조', 구조는 '기획 앵글'로 MD가 직접 고릅니다.
def get_copy_variation() -> str:
    return ""

# ═══════════════════════════════════════════════════════
# 강좌 소개 AI 생성
# ═══════════════════════════════════════════════════════
def gen_course_copy(course_info: str) -> dict:
    """사용자가 입력한 강좌 정보 → AI 문구 생성"""
    plabel = st.session_state.get("purpose_label", "").strip()
    subj   = st.session_state.get("subject", "국어")
    ip     = st.session_state.get("inst_profile") or {}

    all_methods   = [m for m in (ip.get("signatureMethods") or []) if m and m != "없음"]
    plabel_lower  = plabel.replace(" ", "").lower()
    forbidden_names = [
        m for m in all_methods
        if m.replace(" ", "").lower() not in plabel_lower
    ]
    forbidden_str = ", ".join(f'"{m}"' for m in forbidden_names) if forbidden_names else "없음"

    prompt = f"""수능 교육 랜딩페이지 강좌 소개 섹션 카피라이터.

과목: {subj}
강좌명(브랜드): {plabel}

사용자가 입력한 강좌 정보:
"{course_info}"

━━━ 절대 규칙 ━━━
① 이번 강좌명: "{plabel}" — 모든 문구에서 이 이름만 사용
② 금지 단어 (다른 커리큘럼명): {forbidden_str} — 이 단어들은 단 한 글자도 쓰지 말 것
③ 입력된 정보에 없는 내용은 지어내지 말 것 (강사명을 coursePoints 제목으로 쓰는 것 금지)
④ coursePoints 제목에는 반드시 "{subj}"와 관련된 학습 내용/특징만 — 강사명·강사 소개 절대 금지
⑤ coursePoints title은 "{subj}" 포함 15자 이내 구체적 학습 항목으로 작성
⑥ 모든 텍스트는 완전한 한국어 문장 — 단어 중간에서 끊기거나 첫 글자가 빠지는 것 금지
⑦ 과목명({subj})을 줄이거나 생략하지 말 것 (예: "국어 원리"를 "어 원리"로 쓰는 것 금지)

규칙:
- courseTitle: 강좌명 또는 강좌를 가장 잘 표현하는 제목 (20자 이내)
- courseSub: 이 강좌가 필요한 이유 한 문장 (30자 이내, 반드시 완전한 문장)
- courseDesc: 강좌의 핵심 특징 설명 (60-100자, 구체적으로, 완전한 문장)
- coursePoints: 강좌 핵심 포인트 3개
  - icon: 이모지 1개
  - title: {subj}와 관련된 학습 내용 15자 이내 (강사명 금지, 반드시 완전한 단어)
  - desc: 구체적 설명 40자 이내 (완전한 문장)
- courseDuration: 강좌 기간 (입력 정보에 있으면 사용, 없으면 빈 문자열)
- courseLevel: 수준 (입력 정보에 있으면 사용, 없으면 빈 문자열)
- courseTag: 강좌 특징 키워드 3개 (과목명 포함, 완전한 단어)

JSON만 반환 (마크다운 절대 금지):
{{"courseTitle":"{plabel}","courseSub":"{subj} 강좌가 필요한 이유 30자",
"courseDesc":"강좌 핵심 특징 60-100자 설명",
"coursePoints":[
  {{"icon":"📖","title":"{subj} 핵심 포인트1","desc":"구체적 설명 40자"}},
  {{"icon":"⚡","title":"{subj} 핵심 포인트2","desc":"구체적 설명 40자"}},
  {{"icon":"🎯","title":"{subj} 핵심 포인트3","desc":"구체적 설명 40자"}}
],
"courseDuration":"","courseLevel":"","courseTag":["{subj}","진또배기","수능"]}}"""

    result = safe_json(call_ai(prompt, max_tokens=1000))

    # ── 사후 검증: 깨진 텍스트 탐지 및 보정 ──
    points = result.get("coursePoints", [])
    cleaned_points = []
    for pt in points:
        if not isinstance(pt, dict):
            continue
        title = pt.get("title", "")
        desc  = pt.get("desc", "")
        # 강사명이 포인트 제목으로 들어온 경우 제거
        inst_name = st.session_state.get("instructor_name", "")
        if inst_name and inst_name in title:
            continue
        # 너무 짧거나 의미없는 포인트 제거
        if len(title) < 2 or len(desc) < 5:
            continue
        cleaned_points.append(pt)

    if cleaned_points:
        result["coursePoints"] = cleaned_points

    # ── 타 커리큘럼명 누수 제거 ──
    return ban_other_curricula(result, plabel)


def gen_textbook_copy(textbook_info: str) -> dict:
    """사용자가 입력한 교재 정보 → AI 문구 생성"""
    plabel = st.session_state.get("purpose_label", "").strip()
    ip     = st.session_state.get("inst_profile") or {}

    all_methods   = [m for m in (ip.get("signatureMethods") or []) if m and m != "없음"]
    plabel_lower  = plabel.replace(" ", "").lower()
    forbidden_names = [
        m for m in all_methods
        if m.replace(" ", "").lower() not in plabel_lower
    ]
    forbidden_str = ", ".join(f'"{m}"' for m in forbidden_names) if forbidden_names else "없음"

    inst_ctx_raw = _get_instructor_context()

    prompt = f"""수능 교육 랜딩페이지 교재 소개·판매 섹션 카피라이터.

강사/과목 정보:
{inst_ctx_raw}

사용자가 입력한 교재 정보:
"{textbook_info}"

━━━ 절대 규칙 ━━━
① 이번 강좌명: "{plabel}" — 모든 문구에서 이 이름만 사용
② 금지 단어 (다른 커리큘럼명): {forbidden_str} — 이 단어들은 단 한 글자도 쓰지 말 것
③ 입력된 정보에만 기반하고 없는 내용은 지어내지 말 것

규칙:
- tbTitle: 교재명 또는 시리즈명 (20자 이내)
- tbSub: 이 교재가 특별한 이유 한 문장 (30자 이내)
- tbDesc: 교재 소개 (60-100자)
- tbBooks: 교재 구성 목록. [{{"name":"권명","desc":"이 권의 역할 20자","badge":"필수/추천/심화"}}]
- tbFeatures: 교재 특징 3가지 [{{"icon":"이모지","feature":"특징 20자"}}]
- tbBuyTitle: 구매 유도 제목 (20자)
- tbBuyDesc: 구매 유도 설명 (40자)

JSON만 반환:
{{"tbTitle":"교재명","tbSub":"30자","tbDesc":"60-100자",
"tbBooks":[{{"name":"권명","desc":"역할 20자","badge":"필수"}}],
"tbFeatures":[{{"icon":"이모지","feature":"특징 20자"}},{{"icon":"이모지","feature":"20자"}},{{"icon":"이모지","feature":"20자"}}],
"tbBuyTitle":"구매 제목","tbBuyDesc":"40자"}}"""

    result = safe_json(call_ai(prompt, max_tokens=1200))
    # ✅ 사후 필터: 타 커리큘럼명 누수 제거
    return ban_other_curricula(result, plabel)


# ═══════════════════════════════════════════════════════
# [v8] 섹션별 문구 재생성 — 전체 생성과 같은 브리프·같은 검사 사용
# ═══════════════════════════════════════════════════════
SECTION_SCHEMAS = {
    "banner": '{"bannerSub":"상단 라벨","bannerKicker":"한 줄 비유 정의 14~26자","bannerTitle":"강좌명 그대로","bannerLead":"설명 1~2문장, 핵심어 [[ ]] 30~60자","brandTagline":"영문 한 문장","bannerTags":["","",""],"ctaCopy":"버튼 문구","bannerVisual":"키비주얼 디렉션 60~120자"}',
    "intro": '{"introEyebrow":"영문 2~3단어","introTitle":"강좌의 정체 선언, 핵심어 [[ ]] 25자 이내","introDesc":"80~150자","introBio":"20~40자","introVisual":"40~80자"}',
    "why": '{"whyEyebrow":"영문 2~3단어","whyTitle":"학생이 겪는 장면, 핵심어 [[ ]] 30자 이내","whySub":"진단 한 문장 25~50자","whyReasons":[["01","증상 이름 4~10자","상황 한 문장 + 바뀌는 것 한 문장 50~90자"],["02","",""],["03","",""]],"whyVisual":"40~80자"}',
    "curriculum": '{"curriculumEyebrow":"영문","curriculumTitle":"25자 이내, 핵심어 [[ ]]","curriculumSub":"20~45자","curriculumSteps":[["01","단계명 2~8자","40~70자","기간(입력 정보에 없으면 빈 문자열)"],["02","","",""],["03","","",""],["04","","",""]]}',
    "target": '{"targetTitle":"20자 이내","targetItems":["구체 상황 25~45자","","",""]}',
    "reviews": '{"reviews":[["예시 후기 40~80자, 수치·과장 없이","김*우","고3"],["","",""],["","",""]]}',
    "faq": '{"faqs":[["실제 질문","입력 정보 기반 답, 모르면 [확인 필요]"],["",""],["",""],["",""]]}',
    "cta": '{"ctaTitle":"25자 이내, 핵심어 [[ ]]","ctaSub":"25~50자","ctaCopy":"버튼 문구","ctaBadge":"짧은 라벨"}',
    "video": '{"videoTitle":"20자 이내, 핵심어 [[ ]]","videoSub":"20~40자","videoTag":"OFFICIAL TRAILER"}',
    "event_overview": '{"eventTitle":"20자 이내","eventDesc":"40~80자","eventDetails":[["📅","이벤트 기간","MD 입력값, 없으면 [기간 입력]"],["🎯","참여 대상","값"],["🎁","혜택","값"]]}',
    "event_benefits": '{"benefitsTitle":"20자 이내","eventBenefits":[{"no":"01","icon":"이모지 1개","title":"혜택명","desc":"40~70자","badge":"8자 이내"},{"no":"02","icon":"","title":"","desc":"","badge":""},{"no":"03","icon":"","title":"","desc":"","badge":""}]}',
    "event_deadline": '{"deadlineTitle":"20자 이내","deadlineMsg":"40~80자, 날짜는 MD 입력값만","ctaCopy":"버튼 문구"}',
    "fest_hero": '{"festHeroTitle":"15자 이내","festHeroCopy":"14~26자","festHeroSub":"40~70자","brandTagline":"영문 한 문장","festHeroStats":[]}',
    "fest_lineup": '{"festLineupTitle":"20자 이내","festLineupSub":"30~50자","festLineup":[{"name":"강사명(입력값만, 없으면 [강사명])","tag":"분야","tagline":"30~50자","badge":"8자 이내","emoji":""}]}',
    "fest_benefits": '{"festBenefitsTitle":"20자 이내","festBenefits":[{"no":"01","icon":"","title":"혜택명","desc":"40~70자","badge":"8자 이내"},{"no":"02","icon":"","title":"","desc":"","badge":""},{"no":"03","icon":"","title":"","desc":"","badge":""}]}',
    "fest_cta": '{"festCtaTitle":"핵심어 [[ ]]","festCtaSub":"30~60자"}',
    "before_after": '{"baTitle":"25자 이내","baSub":"20~40자","baBeforeItems":["수강 전 구체 상황 25~45자","",""],"baAfterItems":["수강 후 달라지는 행동 25~45자","",""]}',
    "method": '{"methodTitle":"25자 이내","methodSub":"20~40자","methodSteps":[{"step":"STEP 01","label":"단계명","desc":"40~70자"},{"step":"STEP 02","label":"","desc":""},{"step":"STEP 03","label":"","desc":""}]}',
    "package": '{"pkgTitle":"25자 이내","pkgSub":"20~40자","packages":[{"icon":"📗","name":"구성명(입력 정보 기반)","desc":"30~60자","badge":"필수/포함/특전"}]}',
    "grade_stats": '{"gradeTitle":"25자 이내","gradeSub":"20~40자"}',
}

def gen_section(sec_id: str) -> dict:
    brief = build_copy_brief(st.session_state.get("_last_ctx", ""))
    schema = SECTION_SCHEMAS.get(sec_id, '{"title":"제목","desc":"설명"}')
    sec_name = SEC_LABELS.get(sec_id, sec_id)
    cur = st.session_state.get("custom_copy") or {}
    keep = {k: cur.get(k) for k in ("bannerTitle", "bannerKicker", "bannerLead", "whyTitle", "introTitle") if cur.get(k)}
    ctx_line = f"\n[이미 페이지에 있는 문구 — 톤을 맞추되 같은 표현을 반복하지 말 것]\n{json.dumps(keep, ensure_ascii=False)}" if keep else ""
    ptype = st.session_state.get("purpose_type", "신규 커리큘럼")
    extra = ""
    if sec_id == "banner" and ptype == "이벤트":
        extra = "\n[이벤트 배너] bannerTitle은 이벤트 성격이 드러나는 이름으로. 강좌명을 억지로 넣지 말 것."
    prompt = (f"{brief}{ctx_line}{extra}\n\n'{sec_name}' 섹션 문구만 새로 쓰세요. "
              f"이전 버전과 다른 각도로 쓰되 같은 메타포를 유지하세요.\n\nJSON만 반환:\n{schema}")
    last_err = None
    plabel = st.session_state.get("purpose_label", "").strip()
    for attempt in range(2):
        try:
            result = safe_json(call_ai(prompt, max_tokens=2000, temperature=0.9))
            result = ban_other_curricula(result, plabel)
            if sec_id == "banner" and ptype != "이벤트":
                result = ensure_course_name_in_title(result, plabel)
            result = polish_copy(result, brief)
            result = proofread_copy(result, plabel)
            if sec_id == "reviews":
                result["_reviews_sample"] = True
            return result
        except Exception as e:
            last_err = e
            time.sleep(1)
    raise last_err or Exception("AI 모델 응답 끊김 - 다시 시도해주세요.")

# ── 강사 DB ─────────────────────────────────────────
INSTRUCTOR_DB = {
    # ━━ 영어 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    "이명학": {
        "found": True, "subject": "영어", "platform": "대성마이맥",
        "bio": "대성마이맥 영어 강사. R'gorithm·Syntax·Read N' Logic 시리즈로 독해 논리 체계화.",
        "slogan": "영어, 논리로 끝낸다",
        "signatureMethods": ["R'gorithm", "Syntax", "Read N' Logic"],
        "teachingStyle": "구문 분석과 독해 논리를 체계적으로 연결하는 수업",
        "desc": "R'gorithm으로 지문 구조를 논리적으로 파악하고 어떤 지문도 흔들리지 않는 독해력을 만든다",
        "curriculum_series": ["R'gorithm 기본", "SYNTAX", "Read N' Logic"],
        "target_grade": "고3·N수",
        "strength": "독해 논리 구조화",
    },
    "션티": {
        "found": True, "subject": "영어", "platform": "대성마이맥",
        "bio": "대성마이맥 영어. KISS 시리즈(KISSAVE·KISSCHEMA·KISS Logic) 수능 영어 단순화 전문.",
        "slogan": "KISS — Keep It Simple, Suneung",
        "signatureMethods": ["KISS Logic", "KISSAVE", "KISSCHEMA"],
        "teachingStyle": "수능 영어 핵심 원리를 KISS 원칙으로 단순화·반복 훈련",
        "desc": "KISS 시리즈로 처음부터 끝까지 수능 영어 완성. 복잡한 것을 단순하게 만드는 것이 진짜 실력",
        "curriculum_series": ["KISS Logic", "KISSAVE", "KISSCHEMA"],
        "target_grade": "고3·N수",
        "strength": "핵심 단순화",
    },
    "조정식": {
        "found": True, "subject": "영어", "platform": "메가스터디",
        "bio": "메가스터디 영어 강사. 수능 영어 1등급 로드맵 설계 전문.",
        "slogan": "1등급, 설계부터 다르다",
        "signatureMethods": ["1등급 로드맵", "독해 기본기"],
        "teachingStyle": "수능 영어 구조를 단계적으로 쌓아올리는 체계적 설계",
        "desc": "기초부터 1등급까지 끊어짐 없는 커리큘럼 설계",
        "curriculum_series": ["영어 기본기", "독해 완성"],
        "target_grade": "고1·2·3",
        "strength": "체계적 로드맵",
    },
    "김기훈": {
        "found": True, "subject": "영어", "platform": "EBSi",
        "bio": "EBSi 영어 대표 강사. EBS 연계 교재 완벽 분석 특화.",
        "slogan": "EBS가 답이다",
        "signatureMethods": ["EBS 완벽 연계", "기출 분석"],
        "teachingStyle": "EBS 연계율을 최대한 활용한 실전 전략 수업",
        "desc": "EBS 교재를 완벽하게 소화해 연계 70%를 확실한 점수로 전환",
        "curriculum_series": ["EBS 완성", "수능특강 분석"],
        "target_grade": "고3",
        "strength": "EBS 연계 극대화",
    },
 
    # ━━ 수학 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    "이미지": {
        "found": True, "subject": "수학", "platform": "대성마이맥",
        "bio": "대성마이맥 수학. 세젤쉬·미친개념·미친기분 시리즈.",
        "slogan": "수학, 미치도록 쉽게",
        "signatureMethods": ["세젤쉬", "미친개념", "미친기분"],
        "teachingStyle": "복잡한 개념을 직관적으로 쉽게 전달",
        "desc": "세젤쉬·미친개념으로 수학 입문자도 따라오게 만드는 강사",
        "curriculum_series": ["세젤쉬", "미친개념", "미친기분"],
        "target_grade": "고1·2·3",
        "strength": "개념 직관화",
    },
    "김범준": {
        "found": True, "subject": "수학", "platform": "대성마이맥",
        "bio": "대성마이맥 수학. Starting Block·KICE Anatomy·The Hurdling.",
        "slogan": "수능 수학의 뼈대를 세워라",
        "signatureMethods": ["KICE Anatomy", "Starting Block", "The Hurdling"],
        "teachingStyle": "수능 기출 해부로 출제 원리 파악",
        "desc": "KICE Anatomy로 수능 수학 기출 원리 완전 이해",
        "curriculum_series": ["Starting Block", "KICE Anatomy", "The Hurdling"],
        "target_grade": "고3·N수",
        "strength": "기출 원리 해부",
    },
    "현우진": {
        "found": True, "subject": "수학", "platform": "메가스터디",
        "bio": "메가스터디 수학. 뉴런 시리즈. 수학 1등급 양성 전문.",
        "slogan": "수학은 뉴런이 답이다",
        "signatureMethods": ["뉴런", "수학적 사고"],
        "teachingStyle": "수학적 사고력을 기르는 개념 중심 수업",
        "desc": "뉴런 시리즈로 수학 전 영역을 하나의 흐름으로 연결",
        "curriculum_series": ["뉴런 수1", "뉴런 수2", "뉴런 미적분"],
        "target_grade": "고3·N수",
        "strength": "수학적 사고력",
    },
    "정승제": {
        "found": True, "subject": "수학", "platform": "이투스",
        "bio": "이투스 수학. 정승제 수학의 정석 시리즈. 개념 기초 특화.",
        "slogan": "수학, 기초가 전부다",
        "signatureMethods": ["개념 완성", "수학의 정석"],
        "teachingStyle": "수학 개념의 본질을 파악하는 기초 완성 수업",
        "desc": "수학 기초가 부족한 학생도 1등급을 만들어내는 개념 완성 커리큘럼",
        "curriculum_series": ["수1 완성", "수2 완성", "확통·미적분"],
        "target_grade": "고1·2·3",
        "strength": "기초 개념 완성",
    },
 
    # ━━ 국어 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    "김승리": {
        "found": True, "subject": "국어", "platform": "대성마이맥",
        "bio": "대성마이맥 국어. All Of KICE·VIC-FLIX 시리즈.",
        "slogan": "국어, 승리로 끝낸다",
        "signatureMethods": ["All Of KICE", "VIC-FLIX"],
        "teachingStyle": "수능 국어 출제 원리 파악 후 실전 능력 강화",
        "desc": "All Of KICE로 국어 원리부터 실전까지 완성",
        "curriculum_series": ["All Of KICE", "VIC-FLIX"],
        "target_grade": "고3·N수",
        "strength": "출제 원리 분석",
    },
    "유대종": {
        "found": True, "subject": "국어", "platform": "대성마이맥",
        "bio": "대성마이맥 국어. 인셉션 시리즈·파노라마·O.V.S.",
        "slogan": "국어의 인셉션을 시작하라",
        "signatureMethods": ["인셉션", "O.V.S", "파노라마"],
        "teachingStyle": "인셉션 방식으로 국어 깊이 이해",
        "desc": "인셉션 시리즈로 국어 원리 차근차근 이해",
        "curriculum_series": ["인셉션 기본", "파노라마", "O.V.S"],
        "target_grade": "고2·3·N수",
        "strength": "국어 원리 심화",
    },
    "최인호": {
        "found": True, "subject": "국어", "platform": "메가스터디",
        "bio": "메가스터디 국어. 비문학 독해 전문 강사.",
        "slogan": "비문학, 읽으면 보인다",
        "signatureMethods": ["비문학 독해법", "지문 구조 분석"],
        "teachingStyle": "비문학 지문을 구조적으로 읽는 훈련 중심 수업",
        "desc": "어떤 비문학 지문도 5분 안에 구조를 파악하는 독해 훈련",
        "curriculum_series": ["비문학 완성", "독해 기초"],
        "target_grade": "고3·N수",
        "strength": "비문학 특화",
    },
 
    # ━━ 사회탐구 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    "윤성훈": {
        "found": True, "subject": "사회", "platform": "대성마이맥",
        "bio": "대성마이맥 생활과 윤리·윤리와 사상 전문 강사.",
        "slogan": "윤리, 외우지 말고 이해해라",
        "signatureMethods": ["개념 구조화", "기출 선지 분석"],
        "teachingStyle": "윤리 개념을 구조화해 선지 판단력을 기르는 수업",
        "desc": "생활과 윤리를 외우는 과목이 아닌 이해하는 과목으로 바꾸는 강의",
        "curriculum_series": ["생활과 윤리 완성"],
        "target_grade": "고3·N수",
        "strength": "윤리 개념 구조화",
    },

    # ━━ 과학탐구 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    "장풍": {
        "found": True, "subject": "과학", "platform": "대성마이맥",
        "bio": "대성마이맥 물리학1 전문 강사. 역학·전자기학 특화.",
        "slogan": "물리, 원리를 알면 계산이 보인다",
        "signatureMethods": ["물리 원리 시각화", "역학 완성"],
        "teachingStyle": "물리 원리를 시각화해 어떤 문제도 풀어내는 수업",
        "desc": "물리학1의 역학과 전자기학을 원리부터 실전까지 완성",
        "curriculum_series": ["물리학1 완성"],
        "target_grade": "고3·N수",
        "strength": "물리 원리 시각화",
    },
}

def search_instructor_improved(name: str, subj: str) -> dict:
    """강사 DB 먼저 확인, 없으면 AI로 검색 (더 구체적인 질문)"""
    # 1단계: 정확 매칭
    if name in INSTRUCTOR_DB:
        return INSTRUCTOR_DB[name]
    
    # 2단계: 부분 매칭 (이름 일부 포함)
    for db_name, info in INSTRUCTOR_DB.items():
        if name in db_name or db_name in name:
            return info
    
    # 3단계: AI 검색 (더 구체적인 프롬프트)
    prompt = (
        f'한국 수능 강사 "{name}" ({subj} 전문)에 대해 확실히 아는 정보만 알려줘.\n'
        f'모르는 정보는 빈 문자열로 남겨. 지어내거나 추측하지 말 것.\n'
        f'한자 금지. "교수" 직함 금지 — "강사" 또는 "선생님"만 사용.\n'
        f'JSON만 반환:\n'
        f'{{"found":true,"bio":"플랫폼+대표시리즈 포함 1~2문장","slogan":"강사 고유 슬로건 또는 빈문자열",'
        f'"signatureMethods":["고유 학습법1","고유 학습법2"],"teachingStyle":"수업 특징 1문장",'
        f'"desc":"학생이 이 강사를 선택해야 하는 차별점 1문장",'
        f'"curriculum_series":["대표 강좌명1","대표 강좌명2"],'
        f'"strength":"핵심 강점 키워드 (예: 독해 논리화, EBS 연계 특화)"}}'
    )
    try:
        return safe_json(call_ai(prompt, max_tokens=400))
    except Exception:
        return {
            "found": True, "bio": f"{subj} 강사", "slogan": "",
            "signatureMethods": [], "teachingStyle": "", "desc": "",
            "curriculum_series": [], "strength": "",
        }
        
def validate_copy(cp: dict) -> list:
    """생성된 문구에서 너무 짧은 항목을 반환"""
    warnings = []
    checks = [
        ("bannerTitle", 5,  "배너 제목"),
        ("bannerLead",  30, "배너 리드 문구"),
        ("introDesc",   40, "강사 소개 본문"),
        ("ctaSub",      15, "CTA 서브 문구"),
    ]
    for key, min_len, label in checks:
        val = cp.get(key, "")
        if isinstance(val, str) and len(val) < min_len:
            warnings.append(f"⚠️ {label}이 너무 짧습니다 ({len(val)}자 / 최소 {min_len}자)")
    steps = cp.get("curriculumSteps", [])
    for i, step in enumerate(steps):
        if isinstance(step, (list, tuple)) and len(step) >= 3:
            if len(str(step[2])) < 25:
                warnings.append(f"⚠️ 커리큘럼 STEP {i+1} 설명이 너무 짧습니다")
    return warnings
# ══════════════════════════════════════════════════════
# 테마 리졸버
# ══════════════════════════════════════════════════════
def _hex_luminance(h: str) -> float:
    """간단한 상대 휘도 계산 (0=어두움, 1=밝음)"""
    try:
        h = h.lstrip("#")
        if len(h) == 3: h = "".join(c*2 for c in h)
        r,g,b = int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255
        def lin(v): return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
        return 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)
    except Exception: return 0.5

def _ensure_contrast(ct: dict) -> dict:
    bg_l = _hex_luminance(ct.get("bg", "#111"))
    tx_l = _hex_luminance(ct.get("textHex", "#fff"))
    ratio = (max(bg_l, tx_l) + 0.05) / (min(bg_l, tx_l) + 0.05)

    # ── 텍스트 대비 보정 (WCAG AA 기준 4.5:1) ──
    if ratio < 4.5:
        if bg_l < 0.18:
            # 아주 어두운 배경 → 순백에 가까운 텍스트
            ct["textHex"] = "#F5F5F0"
            ct["textRgb"] = "245,245,240"
        elif bg_l < 0.5:
            # 중간 밝기 배경 → 흰색 텍스트
            ct["textHex"] = "#FFFFFF"
            ct["textRgb"] = "255,255,255"
        else:
            # 밝은 배경 → 거의 검정 텍스트
            ct["textHex"] = "#111111"
            ct["textRgb"] = "17,17,17"

    # ── c1(강조색) 대비 보정 ──
    c1_l = _hex_luminance(ct.get("c1", "#888"))
    if bg_l < 0.18:
        # 어두운 배경 위 c1이 너무 어두우면 밝게 보정
        if c1_l < 0.15:
            ct["c1"] = "#AAFF00"   # 형광 그린 fallback
            ct["c2"] = "#CCFF44"
    elif bg_l > 0.5:
        # 밝은 배경 위 c1이 너무 밝으면 어둡게 보정
        if c1_l > 0.4:
            ct["c1"] = "#1A1A1A"
            ct["c2"] = "#444444"

    # ── bg2, bg3 자동 생성 (bg 기준 ±명도 조정) ──
    # bg2는 bg보다 약간 밝게, bg3는 더 밝게
    if bg_l < 0.18:
        # 어두운 테마
        ct.setdefault("bg2", ct.get("bg2", "#0D0D0D"))
        ct.setdefault("bg3", ct.get("bg3", "#141414"))
    else:
        # 밝은 테마
        ct.setdefault("bg2", ct.get("bg2", "#F0F0F0"))
        ct.setdefault("bg3", ct.get("bg3", "#E8E8E8"))

    return ct

def _cta_text_color(T: dict) -> dict:
    """CTA 그라디언트 평균 밝기 → 텍스트 색상 자동 결정.
    CSS var()가 섞여 있어도 안전하게 처리."""
    cta = T.get("cta", "")
    hexes = re.findall(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})', cta)

    if hexes:
        lums = [_hex_luminance("#" + h) for h in hexes]
        avg_lum = sum(lums) / len(lums)
    else:
        # CSS var()만 있어 파싱 불가 → 테마의 bg 색상 휘도로 판단
        _vars = T.get("vars", "")
        _bg_hex = "#111111"
        if "--bg:" in _vars:
            try:
                _bg_hex = _vars.split("--bg:")[1].split(";")[0].strip()
            except Exception:
                pass
        bg_lum = _hex_luminance(_bg_hex)
        # 밝은 테마면 CTA도 밝다고 가정, 어두운 테마면 어둡다고 가정
        avg_lum = 0.7 if bg_lum > 0.4 else 0.1

    if avg_lum > 0.35:  # 밝은 CTA 배경 → 검은 글씨
        return {
            "txt": "#0A0A0A",
            "txt70": "rgba(10,10,10,.8)",
            "txt35": "rgba(10,10,10,.5)",
            "badge_bg": "rgba(0,0,0,.08)",
            "badge_bd": "rgba(0,0,0,.2)",
            "btn_bg": "#0A0A0A",
            "btn_col": "#fff",
            "btn2_bg": "rgba(0,0,0,.05)",
            "btn2_col": "rgba(0,0,0,.8)",
            "btn2_bd": "rgba(0,0,0,.25)",
        }
    return {             # 어두운 CTA 배경 → 흰 글씨
        "txt": "#fff",
        "txt70": "rgba(255,255,255,.75)",
        "txt35": "rgba(255,255,255,.4)",
        "badge_bg": "rgba(255,255,255,.15)",
        "badge_bd": "rgba(255,255,255,.25)",
        "btn_bg": "#fff",
        "btn_col": "#0A0A0A",
        "btn2_bg": "rgba(255,255,255,.1)",
        "btn2_col": "rgba(255,255,255,.9)",
        "btn2_bd": "rgba(255,255,255,.35)",
    }

def get_theme() -> dict:
    if st.session_state.concept == "custom" and st.session_state.custom_theme:
        ct = _ensure_contrast(st.session_state.custom_theme)
        df  = ct.get("displayFont","Noto Sans KR")
        bf  = ct.get("bodyFont","Noto Sans KR")
        fw  = ct.get("fontWeights","400;700;900")
        dfw = ct.get("displayFontWeights","400;700")
        r   = ct.get("borderRadiusPx",4)
        rb  = ct.get("btnBorderRadiusPx",4)
        tr  = ct.get("textRgb","255,255,255")
        bd  = ct.get("bdAlpha","rgba(255,255,255,.12)")
        # 폰트 이름 정규화 (Black Han Sans는 weight 파라미터 불필요)
        _no_weight_fonts = ["Black Han Sans","Bebas Neue","Orbitron","Nanum Brush Script"]
        if df in _no_weight_fonts:
            fonts = (f"https://fonts.googleapis.com/css2?family={df.replace(' ','+')}",)
            fonts = fonts[0] + f"&family={bf.replace(' ','+')}:wght@{fw}&display=swap"
        else:
            fonts = (f"https://fonts.googleapis.com/css2?family={df.replace(' ','+')}:wght@{dfw}"
                     f"&family={bf.replace(' ','+')}:wght@{fw}&display=swap")
        v = (f"--c1:{ct['c1']};--c2:{ct['c2']};--c3:{ct['c3']};--c4:{ct['c4']};"
             f"--bg:{ct['bg']};--bg2:{ct['bg2']};--bg3:{ct['bg3']};"
             f"--text:{ct['textHex']};--t70:rgba({tr},.7);--t45:rgba({tr},.45);"
             f"--bd:{bd};--fh:'{df}','Noto Serif KR',serif;"
             f"--fb:'{bf}',sans-serif;--r:{r}px;--r-btn:{rb}px;")
        return {"fonts":fonts,"vars":v,"extra_css":ct.get("extraCSS",""),
                "dark":ct.get("dark",True),"heroStyle":ct.get("heroStyle","typographic"),
                "cta":ct.get("ctaGradient",f"linear-gradient(135deg,{ct['c4']},{ct['c1']})"),
                "particle":ct.get("particle","none")}
    t = THEMES.get(st.session_state.concept, THEMES["acid"])
    return {"fonts":t["fonts"],"vars":t["vars"],"extra_css":t.get("extra_css",""),
            "dark":t.get("dark",True),"heroStyle":t.get("heroStyle","typographic"),
            "cta":t.get("cta","linear-gradient(135deg,var(--c4),var(--c1))"),
            "particle":t.get("particle","none")}

# ══════════════════════════════════════════════════════
# BASE CSS — 파격적 업그레이드
# ══════════════════════════════════════════════════════
BASE_CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:var(--fb);background:var(--bg);color:var(--text);overflow-x:hidden;-webkit-font-smoothing:antialiased}
#hero{scroll-margin-top:0}
section[id]:not(#hero){scroll-margin-top:64px}
a{text-decoration:none;color:inherit}

/* -- 한국어 줄 맞춤 핵심 규칙 -- */
h1,h2,h3,p,span,div{word-break:keep-all;overflow-wrap:break-word;white-space:normal}
h1,h2,h3{line-height:1.15;letter-spacing:-.04em}
p{line-height:1.9}
/* 카드 내 텍스트 잘림 방지 */
.card *,.rv *{overflow:visible;min-width:0}

/* -- 인트로 애니메이션 -- */
.rv{opacity:0;transform:translateY(32px) scale(.98);transition:opacity .8s cubic-bezier(.16,1,.3,1),transform .8s cubic-bezier(.16,1,.3,1)}
.rv.on{opacity:1;transform:translateY(0) scale(1)}
.d1{transition-delay:.1s}.d2{transition-delay:.22s}.d3{transition-delay:.36s}.d4{transition-delay:.52s}
.rv-left{opacity:0;transform:translateX(-28px);transition:opacity .8s cubic-bezier(.16,1,.3,1),transform .8s cubic-bezier(.16,1,.3,1)}
.rv-left.on{opacity:1;transform:translateX(0)}
.rv-right{opacity:0;transform:translateX(28px);transition:opacity .8s cubic-bezier(.16,1,.3,1),transform .8s cubic-bezier(.16,1,.3,1)}
.rv-right.on{opacity:1;transform:translateX(0)}
@keyframes fadeUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes pulse-accent{0%,100%{opacity:.6}50%{opacity:1}}

/* -- 버튼 -- */
.btn-p{display:inline-flex;align-items:center;gap:8px;background:var(--c1);color:#fff;
  font-family:var(--fb);font-size:12px;font-weight:800;padding:11px 24px;
  border-radius:var(--r-btn,4px);border:none;cursor:pointer;
  box-shadow:0 4px 24px rgba(0,0,0,.25);
  transition:opacity .15s,transform .15s,box-shadow .15s;text-decoration:none;letter-spacing:.02em;
  white-space:nowrap}
.btn-p:hover{opacity:.88;transform:translateY(-2px);box-shadow:0 8px 32px rgba(0,0,0,.35)}
.btn-s{display:inline-flex;align-items:center;gap:7px;background:transparent;
  color:var(--text);font-family:var(--fb);font-size:14px;font-weight:600;
  padding:13px 24px;border-radius:var(--r-btn,4px);border:1.5px solid var(--bd);
  cursor:pointer;transition:border-color .15s,color .15s;text-decoration:none;white-space:nowrap}
.btn-s:hover{border-color:var(--c1);color:var(--c1)}

/* -- 섹션 기본 -- */
.sec{padding:clamp(60px,8vw,96px) clamp(28px,6vw,80px);position:relative}
.sec.alt{background:var(--bg2)}
.sec+.sec{border-top:1px solid var(--bd)}
.sec+.sec.alt{border-top:none}
.sec.alt+.sec{border-top:none}
.sec-accent-line{display:block;width:48px;height:3px;background:var(--c1);margin-bottom:18px}
.sec-inner{max-width:1200px;margin:0 auto}

/* -- 섹션 구분선 (대각선) -- */
.sec-diag-top::before{
  content:'';position:absolute;top:-40px;left:0;right:0;height:40px;
  background:inherit;
  clip-path:polygon(0 100%,100% 0,100% 100%);z-index:2;
}
.sec-diag-bot::after{
  content:'';position:absolute;bottom:-40px;left:0;right:0;height:40px;
  background:inherit;
  clip-path:polygon(0 0,100% 0,100% 100%);z-index:2;
}

/* -- 태그라인 -- */
.tag-line{display:inline-flex;align-items:center;gap:9px;font-size:9.5px;font-weight:800;
  letter-spacing:.18em;text-transform:uppercase;color:var(--c1);margin-bottom:14px}
.tag-line::before{content:'';display:block;width:24px;height:2px;background:var(--c1)}

/* -- 섹션 타이틀 -- */
.sec-h2{font-family:var(--fh);font-size:clamp(24px,3.5vw,40px);font-weight:900;
  line-height:1.15;letter-spacing:-.04em;color:var(--text);margin-bottom:12px;
  word-break:keep-all;overflow-wrap:break-word}
.sec-sub{font-size:14px;line-height:1.9;color:var(--t70);margin-bottom:36px;
  max-width:560px;word-break:keep-all;overflow-wrap:break-word}

/* ✅ 신규: 스티키 스태킹 컨테이너 */
.sticky-stack{
  display:flex;
  flex-direction:column;
  gap:0;
}
.sticky-card{
  position:sticky;
  top:80px;
  z-index:1;
  margin-bottom:16px;
  transition:transform .3s, box-shadow .3s;
}
.sticky-card:nth-child(1){top:80px; z-index:10;}
.sticky-card:nth-child(2){top:96px; z-index:9;}
.sticky-card:nth-child(3){top:112px; z-index:8;}
.sticky-card:nth-child(4){top:128px; z-index:7;}

/* -- 카드 -- */
.card{background:var(--bg);border:1px solid var(--bd);border-radius:var(--r,4px);
  padding:24px;transition:transform .25s,box-shadow .25s}
.card:hover{transform:translateY(-4px);box-shadow:0 12px 40px rgba(0,0,0,.12)}

/* -- 강조 숫자 배경 데코 -- */
.num-deco{position:absolute;font-family:var(--fh);font-size:clamp(120px,18vw,220px);
  font-weight:900;line-height:1;opacity:.035;color:var(--c1);pointer-events:none;
  user-select:none;z-index:0}

/* ✅ 신규: 타이포그래피 워터마크 */
.typo-watermark{
  position:absolute;
  font-family:var(--fh);
  font-size:clamp(80px,15vw,220px);
  font-weight:900;
  line-height:1;
  opacity:0.03;
  color:var(--c1);
  pointer-events:none;
  user-select:none;
  z-index:0;
  white-space:nowrap;
  letter-spacing:-.05em;
  top:50%;
  left:50%;
  transform:translate(-50%,-50%);
  text-transform:uppercase;
}

/* -- 형광 강조 텍스트 -- */
.highlight{background:var(--c1);color:#fff;padding:0 6px;display:inline}

/* -- 타이포그래피 히어로 전용 -- */
.hero-word-accent{
  -webkit-text-stroke:2px var(--c1);
  color:transparent;
  font-family:var(--fh);
}
/* ✅ 신규: 벤토박스 레이아웃 */
.bento-grid{
  display:grid;
  grid-template-columns:repeat(3,1fr);
  grid-template-rows:auto;
  gap:16px;
}
.bento-wide{grid-column:span 2;}
.bento-tall{grid-row:span 2;}
.bento-full{grid-column:1/-1;}
@media(max-width:768px){
  .bento-grid{grid-template-columns:1fr!important;}
  .bento-wide,.bento-tall,.bento-full{grid-column:auto!important;grid-row:auto!important;}
}
/* -- 반응형 그리드 안전장치 -- */
@media(max-width:900px){
  .sec{padding:clamp(48px,8vw,72px) clamp(20px,5vw,40px)}
  [style*="grid-template-columns:1fr 1.4fr"],
  [style*="grid-template-columns:1fr 1.6fr"],
  [style*="grid-template-columns:1fr 1.8fr"],
  [style*="grid-template-columns:1.2fr 1fr"],
  [style*="grid-template-columns:1.3fr 1fr"],
  [style*="grid-template-columns:1fr 2fr"]{grid-template-columns:1fr!important}
  [style*="grid-template-columns:repeat(3,1fr)"]{grid-template-columns:1fr 1fr!important}
  [style*="grid-template-columns:repeat(4,1fr)"]{grid-template-columns:1fr 1fr!important}
  [style*="grid-template-columns:1fr 60px 1fr"]{grid-template-columns:1fr!important}
}
@media(max-width:580px){
  [style*="grid-template-columns:1fr 1fr"]{grid-template-columns:1fr!important}
  [style*="grid-template-columns:repeat(2,1fr)"]{grid-template-columns:1fr!important}
}
/* -- 다크/라이트 모드 토글 버튼 -- */
#mode-toggle{
  position:fixed;bottom:80px;right:24px;z-index:9991;
  width:44px;height:44px;border-radius:50%;border:1.5px solid rgba(255,255,255,.2);
  background:rgba(20,20,30,.7);backdrop-filter:blur(12px);
  cursor:pointer;display:flex;align-items:center;justify-content:center;
  font-size:18px;transition:all .2s;box-shadow:0 4px 20px rgba(0,0,0,.3)}
#mode-toggle:hover{transform:scale(1.1);background:rgba(40,40,60,.9)}
/* 라이트 모드 오버라이드 */
body.light-mode{
  --bg:#F5F5F0!important;--bg2:#EBEBEB!important;--bg3:#E0E0E0!important;
  --text:#0A0A0A!important;--t70:rgba(10,10,10,.7)!important;--t45:rgba(10,10,10,.45)!important;
  --bd:rgba(10,10,10,.12)!important;
  --c1:#0A0A0A!important;
  background:var(--bg)!important;color:var(--text)!important}
body.light-mode .card{background:var(--bg)!important;border-color:var(--bd)!important}
body.light-mode #site-nav{background:rgba(245,245,240,.92)!important}
body.light-mode #site-nav a{color:rgba(10,10,10,.65)!important}
body.light-mode #site-nav a:hover{color:#0A0A0A!important}
body.light-mode #mode-toggle{background:rgba(240,240,235,.9)!important;border-color:rgba(0,0,0,.15)!important}

/* ✅ 신규: 텍스트 리빌(Reveal) 애니메이션 */
.reveal-wrap{
  overflow:hidden;
  display:inline-block;
}
.reveal-text{
  display:inline-block;
  transform:translateY(110%);
  opacity:0;
  transition:transform 1s cubic-bezier(.16,1,.3,1), opacity .6s ease;
}
.reveal-text.on{
  transform:translateY(0);
  opacity:1;
}
.reveal-text.d1{transition-delay:.1s}
.reveal-text.d2{transition-delay:.25s}
.reveal-text.d3{transition-delay:.4s}
.reveal-text.d4{transition-delay:.55s}

/* -- 텍스트 마키(Marquee) 애니메이션 -- */
.marquee-container {
  width: 100vw;
  max-width: 100%;
  overflow-x: hidden;
  position: absolute;
  top: 50%;
  transform: translateY(-50%) rotate(-3deg);
  white-space: nowrap;
  z-index: 0;
  pointer-events: none;
}
.marquee-content {
  display: inline-block;
  font-family: 'Black Han Sans', var(--fh);
  font-size: clamp(80px, 12vw, 200px);
  font-weight: 900;
  color: var(--c1);
  opacity: 0.05;
  line-height: 1;
  text-transform: uppercase;
  animation: marquee 20s linear infinite;
}
@keyframes marquee {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}
/* 사이드바 가독성 및 UI 개선 (이미지 0, 2, 3 해결) */
/* 1. 입력 필드 텍스트 색상 해결 */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] select,
[data-testid="stSidebar"] textarea,
[data-testid="stSidebar"] div[data-baseweb="select"] > div > div,
[data-testid="stSidebar"] div[data-baseweb="input"] input,
[data-testid="stSidebar"] div[data-baseweb="textarea"] textarea,
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown p {
    color: white !important;
}
/* 입력 필드 플레이스홀더(안내 문구) 색상 */
[data-testid="stSidebar"] div[data-baseweb="select"] > div > div > div,
[data-testid="stSidebar"] div[data-baseweb="input"] input::placeholder {
  color: rgba(255,255,255,0.6) !important;
}

/* 2. 멀티셀렉트(섹션 ON/OFF) 태그 UI 세련되게 고치기 */
[data-testid="stSidebar"] div[data-baseweb="select"] > div > div > span[data-baseweb="tag"] {
  background-color: #161E38 !important;
  color: #C0CDE8 !important;
  border: 1px solid #343C58 !important;
  border-radius: 4px !important;
  padding: 4px 8px !important;
  font-size: 11px !important;
}
[data-testid="stSidebar"] div[data-baseweb="select"] > div > div > span[data-baseweb="tag"] svg {
  fill: #8A9AB8 !important;
}
[data-testid="stSidebar"] div[data-baseweb="select"] > div > div > span[data-baseweb="tag"]:hover {
  background-color: #232A40 !important;
}
[data-testid="stSidebar"] div[data-baseweb="select"] > div {
  background-color: #090D1C !important;
  border-color: #1A2038 !important;
}
/* ✅ 카드 본문 텍스트 강제 가독성 확보 */
.card p, .card span, .card div {
    color: var(--text) !important;
}
.card p {
    opacity: 0.75;
}
/* 수강 이유 카드 설명 텍스트 */
.sec p[style*="color:var(--t70)"] {
    opacity: 1 !important;
}
/* why/intro 섹션 카드 설명 최소 명도 보장 */
section#why .card p,
section#intro .card p {
    color: var(--text) !important;
    opacity: 0.7;
    font-weight: 500;
}
/* ================================================
   텍스트 가독성 — 핵심 3원칙
   1) 어두운 배경(bg luminance < 40%) → 텍스트 무조건 밝게
   2) 밝은 배경(bg luminance > 60%) → 텍스트 무조건 어둡게
   3) c1(강조색) 배경 위 → 무조건 흰 글씨
   ================================================ */

/* 기본 body */
body { color: var(--text); background: var(--bg); }

/* 섹션 기본 — var(--text) 사용 */
section, .sec { color: var(--text); }

/* c1 배경 위 → 흰 글씨 강제 */
[style*="background:var(--c1)"],
[style*="background: var(--c1)"] {
    color: #ffffff !important;
}
[style*="background:var(--c1)"] *,
[style*="background: var(--c1)"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* 그라디언트 배경 — Python _cta_text_color가 inline으로 처리하므로 CSS 강제 제거 */
/* CTA 섹션은 sec_cta() 함수 내 ct["txt"] 인라인 컬러로 직접 제어됨 */

/* 카드 — 배경이 bg 계열이므로 var(--text) 사용 */
.card { color: var(--text) !important; }
.card p, .card span:not([style*="background"]) {
    color: var(--text) !important;
    opacity: 0.75;
}
.card h3, .card h4,
.card > div[style*="font-weight:7"],
.card > div[style*="font-weight:8"],
.card > div[style*="font-weight:9"] {
    color: var(--text) !important;
    opacity: 1 !important;
}

/* tag-line(강조선+텍스트) — c1 색상 유지 */
.tag-line { color: var(--c1) !important; }

/* 어두운 배경(bg3, bg2) 위의 텍스트 보정 */
[style*="background:var(--bg3)"] *,
[style*="background: var(--bg3)"] *,
[style*="background:var(--bg2)"] *,
[style*="background: var(--bg2)"] * {
    color: var(--text) !important;
}

/* 완전 검정(#111, #0a0a0a 등) 배경 → 흰 글씨 강제 */
[style*="background:#111"] *,
[style*="background:#0a0a0a"] *,
[style*="background:#050505"] *,
[style*="background:#020008"] *,
[style*="background:#030703"] * {
    color: #F5F5F0 !important;
}

/* 흰색/아이보리 배경 → 검정 글씨 강제 */
[style*="background:#fff"] *,
[style*="background:#ffffff"] *,
[style*="background:#F5F5F0"] *,
[style*="background:#fafafa"] *,
[style*="background:#f5f5f5"] * {
    color: #111111 !important;
}

/* ── 교재 섹션 다크 배경 보정 (흰 글씨 강제) ── */
#textbook-sale[style*="background:#050505"] *,
section[style*="background:#050505"] * {
    color: #F5F5F0 !important;
}
section[style*="background:#050505"] h2,
section[style*="background:#050505"] h3,
section[style*="background:#050505"] .tag-line {
    color: #FFFFFF !important;
    opacity: 1 !important;
}
/* #111 카드 내 텍스트 흰 글씨 강제 */
[style*="background:#111;"] *,
[style*="background:#111 "] *,
div[style*="background:#111"][style*="border"] * {
    color: #F5F5F0 !important;
}
div[style*="background:#111"][style*="border"] h4 {
    color: #FFFFFF !important;
}
div[style*="background:#111"][style*="border"] p {
    color: #AAAAAA !important;
}

/* ── 라이트 모드 오버라이드 ── */
body.light-mode section:not([style*="background:var(--c1)"]):not([style*="linear-gradient"]) {
    background: #F5F5F0;
    color: #111111;
}
body.light-mode .card { background: #ffffff !important; }
body.light-mode .card * { color: #111111 !important; }
body.light-mode h1, body.light-mode h2, body.light-mode h3 { color: #0A0A0A !important; }
body.light-mode p { color: rgba(10,10,10,0.72) !important; }
body.light-mode [style*="background:var(--c1)"] * { color: #ffffff !important; }
body.light-mode [style*="background:linear-gradient"] *:not(.btn-s) { color: #ffffff !important; }

/* ================================================
   before/after 섹션 텍스트 강제
   ================================================ */
section#before-after [style*="background:#111"] * {
    color: #ffffff !important;
    opacity: 0.85;
}
section#before-after [style*="background:#111"] h3,
section#before-after [style*="background:#111"] div[style*="font-weight"] {
    opacity: 1 !important;
}
section#before-after [style*="background:var(--bg3)"] *,
section#before-after [style*="background:var(--c1)"] p {
    color: var(--text) !important;
}

/* ================================================
   grade_stats 수능당일 카드 — 흰 글씨 보장
   ================================================ */
section#grade-stats [style*="background:var(--c1)"] div,
section#grade-stats [style*="background:var(--c1)"] p {
    color: #ffffff !important;
    opacity: 1 !important;
}
section#grade-stats [style*="background:var(--bg3)"] div,
section#grade-stats [style*="background:var(--bg3)"] p {
    color: var(--text) !important;
    opacity: 0.82 !important;
}

/* ================================================
   BEFORE/AFTER 라벨 텍스트 강제
   ================================================ */
.ba-label-before { color: rgba(255,255,255,0.8) !important; }
.ba-label-after  { color: var(--c1) !important; }
"""


# ══════════════════════════════════════════════════════
# [v8] 디자인 시스템 CSS — '판에 박힌 AI 템플릿' 느낌의 원인 정리
#  1) 한글 헤드라인이 Bebas/Orbitron 같은 영문 폰트로 지정돼 시스템 폰트로 깨져 보이던 문제
#     → 한글은 Pretendard로 통일(--fh), 테마 폰트는 워드마크·영문 라벨에만(--fd)
#  2) 섹션마다 64~80px 제목, 마키, 워터마크 숫자, 글리치가 겹쳐 보이던 문제
#     → 실제 PR 페이지처럼 eyebrow + 2줄 헤드라인 + 서브카피의 일정한 리듬
# ══════════════════════════════════════════════════════
DS_CSS = """
:root{--fk:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Noto Sans KR',sans-serif;--maxw:1080px}
body{font-family:var(--fk);font-size:16px;letter-spacing:-.01em;line-height:1.6}
.ds-sec{padding:clamp(72px,9vw,128px) clamp(20px,5vw,40px);position:relative;background:var(--bg);color:var(--text)}
.ds-sec.bg2{background:var(--bg2)}
.ds-sec.bg3{background:var(--bg3)}
.ds-in{max-width:var(--maxw);margin:0 auto;position:relative;z-index:1}
.ds-head{text-align:center;margin:0 auto clamp(40px,5vw,60px);max-width:760px}
.ds-head.left{text-align:left;margin-left:0}
.ds-eyebrow{display:inline-block;font-family:var(--fd),var(--fk);font-size:12px;font-weight:800;letter-spacing:.16em;
  text-transform:uppercase;color:var(--c1);padding:6px 14px;border:1.5px solid currentColor;border-radius:999px;margin-bottom:20px;line-height:1.2}
.ds-h2{font-family:var(--fk);font-size:clamp(26px,3.4vw,42px);font-weight:800;line-height:1.34;letter-spacing:-.035em;color:var(--text);word-break:keep-all;margin:0}
.ds-sub{margin:16px 0 0;font-size:clamp(15px,1.35vw,18px);line-height:1.75;color:var(--t70);word-break:keep-all}
.hl{color:var(--c1)}
.hl-box{background:var(--c1);color:var(--on-c1,#fff);padding:0 .2em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.ds-grid{display:grid;gap:16px}
.ds-g2{grid-template-columns:repeat(2,1fr)}
.ds-g3{grid-template-columns:repeat(3,1fr)}
.ds-g4{grid-template-columns:repeat(4,1fr)}
.ds-card{background:var(--bg);border:1px solid var(--bd);border-radius:var(--r,12px);padding:30px 28px;color:var(--text)}
.ds-sec.bg2 .ds-card,.ds-sec.bg3 .ds-card{background:var(--bg)}
.ds-card h3{font-family:var(--fk);font-size:19px;font-weight:800;letter-spacing:-.03em;line-height:1.4;margin:16px 0 10px;color:var(--text)}
.ds-card p{font-size:15px;line-height:1.75;color:var(--t70);margin:0;word-break:keep-all}
.ds-num{display:inline-flex;align-items:center;justify-content:center;min-width:36px;height:36px;padding:0 10px;border-radius:999px;
  background:var(--c1);color:var(--on-c1,#fff);font-family:var(--fd),var(--fk);font-weight:800;font-size:13px;letter-spacing:.04em}
.ds-chip{display:inline-block;font-size:12px;font-weight:700;padding:5px 12px;border-radius:999px;border:1px solid var(--bd);color:var(--t70);background:var(--bg)}
.ds-btns{display:flex;gap:10px;flex-wrap:wrap}
.ds-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:56px;padding:0 30px;border-radius:var(--r-btn,8px);
  font-family:var(--fk);font-weight:800;font-size:16px;letter-spacing:-.01em;background:var(--c1);color:var(--on-c1,#fff);border:1.5px solid var(--c1);text-decoration:none;transition:transform .15s,opacity .15s}
.ds-btn:hover{transform:translateY(-1px);opacity:.92}
.ds-btn.ghost{background:transparent;color:var(--text);border-color:var(--bd)}
.ds-wordmark{font-family:var(--fd),var(--fk);font-weight:900;line-height:.98;letter-spacing:-.02em;color:var(--text);margin:0;word-break:keep-all}
.ds-kicker{font-size:clamp(16px,1.7vw,22px);font-weight:700;letter-spacing:-.02em;color:var(--text);margin:0 0 18px}
.ds-lead{font-size:clamp(16px,1.5vw,20px);line-height:1.7;color:var(--t70);margin:26px 0 0;word-break:keep-all}
.ds-badge{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.02em;padding:7px 16px;border-radius:999px;
  background:color-mix(in srgb,var(--c1) 14%,transparent);color:var(--c1);margin-bottom:24px}
.ds-tagline{margin-top:36px;font-family:var(--fd),var(--fk);font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--t45)}
.ds-split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,80px);align-items:center}
.ds-steps{counter-reset:s}
.ds-step{position:relative}
.ds-step-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.ds-step-no{font-family:var(--fd),var(--fk);font-size:13px;font-weight:800;letter-spacing:.12em;color:var(--c1)}
.ds-check{display:flex;gap:14px;align-items:flex-start}
.ds-check svg{flex-shrink:0;margin-top:2px}
.ds-check p{font-size:16px;font-weight:600;color:var(--text);line-height:1.6;margin:0}
.ds-quote p{font-size:15.5px;color:var(--text);line-height:1.8}
.ds-stars{color:var(--c1);letter-spacing:2px;font-size:14px}
.ds-meta{margin-top:18px;padding-top:16px;border-top:1px solid var(--bd);display:flex;justify-content:space-between;font-size:13px;color:var(--t45)}
.ds-sample{margin:24px auto 0;max-width:760px;text-align:center;font-size:12.5px;color:var(--t45);border:1px dashed var(--bd);padding:10px 14px;border-radius:8px}
.ds-faq{max-width:820px;margin:0 auto;border-top:2px solid var(--text)}
.ds-faq details{border-bottom:1px solid var(--bd)}
.ds-faq summary{list-style:none;cursor:pointer;padding:22px 4px;display:flex;gap:14px;align-items:flex-start;font-weight:700;font-size:16.5px;color:var(--text)}
.ds-faq summary::-webkit-details-marker{display:none}
.ds-faq summary b{color:var(--c1);font-family:var(--fd),var(--fk)}
.ds-faq summary::after{content:'+';margin-left:auto;color:var(--t45);font-weight:400;font-size:22px;line-height:1}
.ds-faq details[open] summary::after{content:'−'}
.ds-faq .a{padding:0 4px 24px 34px;color:var(--t70);font-size:15px;line-height:1.8}
.ds-note{margin:28px 0 0;padding:18px 22px;border-left:3px solid var(--c1);background:var(--bg2);font-weight:700;color:var(--text);line-height:1.7}
.ds-cta{padding:clamp(80px,10vw,128px) clamp(20px,5vw,40px);text-align:center}
.ds-notice{background:#111;color:rgba(255,255,255,.62);padding:56px clamp(20px,5vw,40px)}
.ds-notice h4{color:#fff;font-size:15px;font-weight:800;margin:0 0 16px}
.ds-notice ul{margin:0;padding-left:18px}
.ds-notice li{font-size:13px;line-height:1.9}
.ds-video{aspect-ratio:16/9;width:100%;border-radius:var(--r,12px);overflow:hidden;background:var(--bg3);border:1px solid var(--bd);display:flex;align-items:center;justify-content:center;color:var(--t45)}
.ds-video iframe{width:100%;height:100%;border:0}
.ds-kv img{width:100%;max-height:560px;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.25))}
@media(max-width:860px){
  .ds-g2,.ds-g3,.ds-g4,.ds-split{grid-template-columns:1fr!important}
  .ds-head.left{text-align:center}
}
/* 레거시 섹션(전후비교·교재 등)도 같은 타이포 리듬으로 맞춤 */
.sec h2,.sec .sec-h2{font-family:var(--fk)!important;font-size:clamp(26px,3.4vw,42px)!important;line-height:1.34!important;letter-spacing:-.035em!important;font-weight:800!important}
.sec h3,.sec h4{font-family:var(--fk)!important;letter-spacing:-.03em!important}
.sec{padding:clamp(72px,9vw,128px) clamp(20px,5vw,40px)!important}
.tag-line{font-family:var(--fd),var(--fk);font-size:12px!important;letter-spacing:.16em!important}
.marquee-container,.typo-watermark{display:none!important}
"""


# ══════════════════════════════════════════════════════
# 파티클 JS
# ══════════════════════════════════════════════════════
def _particle_js(particle: str) -> str:
    if particle == "snow":
        return """<style>.snowflake{position:fixed;top:-20px;color:#fff;font-size:1.2em;text-shadow:0 0 8px rgba(180,220,255,.8);animation:snowfall linear infinite;pointer-events:none;z-index:9999;opacity:.8}@keyframes snowfall{0%{transform:translateY(-20px) rotate(0deg);opacity:.8}100%{transform:translateY(110vh) rotate(360deg);opacity:0}}</style><script>(function(){const c=["❄","❅","❆","✦","·"];for(let i=0;i<25;i++){const el=document.createElement("span");el.className="snowflake";el.textContent=c[Math.floor(Math.random()*c.length)];el.style.cssText=`left:${Math.random()*100}vw;font-size:${0.8+Math.random()*1.6}em;animation-duration:${4+Math.random()*8}s;animation-delay:${-Math.random()*8}s;opacity:${0.4+Math.random()*.6}`;document.body.appendChild(el);}})()</script>"""
    if particle == "stars":
        return """<style>.star-p{position:fixed;border-radius:50%;background:#fff;animation:twinkle ease-in-out infinite;pointer-events:none;z-index:9999}@keyframes twinkle{0%,100%{opacity:.15;transform:scale(1)}50%{opacity:1;transform:scale(1.5)}}</style><script>(function(){for(let i=0;i<70;i++){const el=document.createElement("div");el.className="star-p";const s=1+Math.random()*2.5;el.style.cssText=`width:${s}px;height:${s}px;top:${Math.random()*100}vh;left:${Math.random()*100}vw;animation-duration:${1.5+Math.random()*3}s;animation-delay:${-Math.random()*3}s;box-shadow:0 0 ${s*2}px rgba(180,200,255,.9)`;document.body.appendChild(el);}})()</script>"""
    if particle == "petals":
        return """<style>.petal{position:fixed;top:-20px;font-size:1.1em;animation:petalfall linear infinite;pointer-events:none;z-index:9999;opacity:.7}@keyframes petalfall{0%{transform:translateY(-20px) rotate(0deg) translateX(0);opacity:.7}50%{transform:translateY(55vh) rotate(180deg) translateX(30px);opacity:.5}100%{transform:translateY(110vh) rotate(360deg) translateX(-10px);opacity:0}}</style><script>(function(){const p=["🌸","🌺","🌼","✿","❀"];for(let i=0;i<20;i++){const el=document.createElement("span");el.className="petal";el.textContent=p[Math.floor(Math.random()*p.length)];el.style.cssText=`left:${Math.random()*100}vw;font-size:${0.7+Math.random()*1.2}em;animation-duration:${5+Math.random()*8}s;animation-delay:${-Math.random()*8}s`;document.body.appendChild(el);}})()</script>"""
    if particle == "embers":
        return """<style>.ember{position:fixed;bottom:-10px;border-radius:50%;animation:emberrise linear infinite;pointer-events:none;z-index:9999}@keyframes emberrise{0%{transform:translateY(0) translateX(0) scale(1);opacity:.9}50%{transform:translateY(-45vh) translateX(20px) scale(.7);opacity:.6}100%{transform:translateY(-95vh) translateX(-10px) scale(.2);opacity:0}}</style><script>(function(){const c=["#FF4500","#FF8C00","#FFD700","#FF6347"];for(let i=0;i<30;i++){const el=document.createElement("div");el.className="ember";const s=2+Math.random()*4;el.style.cssText=`width:${s}px;height:${s}px;left:${Math.random()*100}vw;background:${c[Math.floor(Math.random()*c.length)]};box-shadow:0 0 ${s}px #FF4500;animation-duration:${3+Math.random()*5}s;animation-delay:${-Math.random()*5}s`;document.body.appendChild(el);}})()</script>"""
    if particle == "gold":
        return """<style>.gold-p{position:fixed;top:-10px;font-size:.9em;animation:goldfall linear infinite;pointer-events:none;z-index:9999}@keyframes goldfall{0%{transform:translateY(-20px) rotate(0deg);opacity:.9}100%{transform:translateY(110vh) rotate(720deg);opacity:0}}</style><script>(function(){const g=["✦","★","◆","·","⬥"];for(let i=0;i<35;i++){const el=document.createElement("span");el.className="gold-p";el.textContent=g[Math.floor(Math.random()*g.length)];el.style.cssText=`left:${Math.random()*100}vw;color:${["#FFD700","#C8975A","#F5C842","#FFA500"][Math.floor(Math.random()*4)]};font-size:${0.5+Math.random()*1}em;animation-duration:${4+Math.random()*6}s;animation-delay:${-Math.random()*6}s;text-shadow:0 0 8px #FFD700`;document.body.appendChild(el);}})()</script>"""
    if particle == "leaves":
        return """<style>.leaf{position:fixed;top:-20px;font-size:1em;animation:leaffall linear infinite;pointer-events:none;z-index:9999}@keyframes leaffall{0%{transform:translateY(-20px) rotate(0deg) translateX(0);opacity:.8}100%{transform:translateY(110vh) rotate(540deg) translateX(40px);opacity:0}}</style><script>(function(){const l=["🍃","🍂","🍁","🌿","🌾"];for(let i=0;i<18;i++){const el=document.createElement("span");el.className="leaf";el.textContent=l[Math.floor(Math.random()*l.length)];el.style.cssText=`left:${Math.random()*100}vw;font-size:${0.8+Math.random()*1.2}em;animation-duration:${5+Math.random()*7}s;animation-delay:${-Math.random()*7}s`;document.body.appendChild(el);}})()</script>"""
    return ""
def _theme_fx(concept: str) -> str:
    """테마별 시그니처 코딩 효과 HTML/JS/CSS"""
    if concept == "acid":
        return '<style>body::after{content:"";position:fixed;inset:0;background:repeating-linear-gradient(0deg,transparent,transparent 3px,rgba(0,0,0,.05) 3px,rgba(0,0,0,.05) 4px);pointer-events:none;z-index:9994}@keyframes glitch{0%,78%,100%{clip-path:inset(100% 0 0 0);transform:translateX(0)}79%{clip-path:inset(8% 0 58% 0);transform:translateX(-4px)}81%{clip-path:inset(48% 0 18% 0);transform:translateX(4px)}85%{clip-path:inset(100% 0 0 0)}}h1.st{position:relative}h1.st::before{content:attr(data-g);position:absolute;top:0;left:0;width:100%;height:100%;color:#ff00ff;animation:glitch 5s infinite;pointer-events:none}h1.st::after{content:attr(data-g);position:absolute;top:0;left:0;width:100%;height:100%;color:#00ffff;animation:glitch 5s infinite .3s;pointer-events:none}</style><script>document.querySelectorAll("h1.st").forEach(e=>e.setAttribute("data-g",e.textContent));</script>'
    if concept == "cinematic":
        return '<style>#fg{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:9994;opacity:.05;mix-blend-mode:overlay}#vg{position:fixed;inset:0;pointer-events:none;z-index:9993;background:radial-gradient(ellipse 85% 65% at 50% 50%,transparent 35%,rgba(0,0,0,.75) 100%)}@keyframes shutter{0%,96%,100%{opacity:1}97%{opacity:.3}98%{opacity:.8}99%{opacity:.1}}body{animation:shutter 12s infinite}</style><canvas id="fg"></canvas><div id="vg"></div><script>(()=>{const c=document.getElementById("fg");if(!c)return;const ctx=c.getContext("2d");function r(){c.width=innerWidth;c.height=innerHeight;}r();addEventListener("resize",r);function g(){const d=ctx.createImageData(c.width,c.height);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255;}ctx.putImageData(d,0,0);}g();setInterval(g,60);})();</script>'
    if concept == "stadium":
        return '<style>@keyframes s1{0%{transform:translateX(-120%) rotate(-15deg);opacity:0}8%{opacity:.14}92%{opacity:.14}100%{transform:translateX(220%) rotate(-15deg);opacity:0}}@keyframes s2{0%{transform:translateX(120%) rotate(15deg);opacity:0}8%{opacity:.1}92%{opacity:.1}100%{transform:translateX(-220%) rotate(15deg);opacity:0}}#sp1,#sp2{position:fixed;top:-30%;width:50%;height:160%;background:conic-gradient(from 90deg,transparent 155deg,rgba(255,255,255,.08) 155deg 195deg,transparent 195deg);pointer-events:none;z-index:9993}#sp1{left:0;animation:s1 7s ease-in-out infinite}#sp2{right:0;animation:s2 9s ease-in-out 1.5s infinite}</style><div id="sp1"></div><div id="sp2"></div>'
    if concept == "cosmos":
        return '<style>@keyframes mt{0%{transform:translate(0,0) rotate(45deg);opacity:0}5%{opacity:1}100%{transform:translate(600px,600px) rotate(45deg);opacity:0}}@keyframes nb{0%,100%{opacity:.05;transform:scale(1)}50%{opacity:.12;transform:scale(1.08)}}.me{position:fixed;width:2px;height:70px;background:linear-gradient(to bottom,rgba(255,255,255,0),rgba(255,255,255,.9));pointer-events:none;z-index:9993}#nb1,#nb2{position:fixed;border-radius:50%;pointer-events:none;z-index:9992;filter:blur(60px)}#nb1{top:5%;left:55%;width:600px;height:400px;background:radial-gradient(ellipse,rgba(124,58,237,.18),rgba(6,182,212,.08),transparent 70%);animation:nb 9s ease-in-out infinite}#nb2{top:55%;left:5%;width:450px;height:350px;background:radial-gradient(ellipse,rgba(6,182,212,.12),rgba(124,58,237,.06),transparent 70%);animation:nb 11s ease-in-out 2s infinite}</style><div id="nb1"></div><div id="nb2"></div><script>(()=>{function lm(){const el=document.createElement("div");el.className="me";const d=.8+Math.random()*1.5;el.style.cssText=`top:${Math.random()*40}%;left:${5+Math.random()*60}%;animation:mt ${d}s linear forwards;`;document.body.appendChild(el);setTimeout(()=>{el.remove();setTimeout(lm,2000+Math.random()*6000);},d*1000);}for(let i=0;i<4;i++)setTimeout(lm,i*1800+Math.random()*2000);})();</script>'
    if concept in ("inception", "amber", "luxury"):
        c1 = {"inception":"rgba(45,184,124,.12)","amber":"rgba(245,158,11,.1)","luxury":"rgba(200,151,90,.1)"}.get(concept,"rgba(200,151,90,.1)")
        return f'<style>@keyframes of{{0%,100%{{transform:translateY(0) scale(1);opacity:.06}}50%{{transform:translateY(-50px) scale(1.12);opacity:.13}}}}.lo{{position:fixed;border-radius:50%;pointer-events:none;z-index:9992;background:radial-gradient(circle,{c1},transparent 70%);filter:blur(40px);animation:of ease-in-out infinite}}</style><script>(()=>{{for(let i=0;i<6;i++){{const el=document.createElement("div");el.className="lo";const s=120+Math.random()*200;el.style.cssText=`width:${{s}}px;height:${{s}}px;top:${{5+Math.random()*75}}%;left:${{3+Math.random()*85}}%;animation-duration:${{7+Math.random()*9}}s;animation-delay:${{Math.random()*5}}s;`;document.body.appendChild(el);}}}})();</script>'
    if concept == "fire":
        return '<style>@keyframes flicker{0%,100%{opacity:1}92%{opacity:.65}96%{opacity:.75}}body{animation:flicker 9s infinite}#ml{position:fixed;bottom:0;left:0;right:0;height:4px;background:linear-gradient(90deg,transparent,#FF4500 15%,#FF8C00 50%,#FFD700 70%,#FF4500 85%,transparent);pointer-events:none;z-index:9998;box-shadow:0 0 24px #FF4500,0 0 48px rgba(255,69,0,.3)}</style><div id="ml"></div>'
    if concept == "brutal":
        return '<style>@keyframes hl{0%,88%,100%{opacity:0}89%{opacity:.5;transform:scaleY(1)}91%{opacity:.8;transform:scaleY(3)}95%{opacity:0}}#bhl{position:fixed;left:0;right:0;height:2px;background:#000;pointer-events:none;z-index:9997;animation:hl 6s steps(1) infinite;top:50%}</style><div id="bhl"></div>'
    if concept == "violet_pop":
        return '<style>@keyframes pp{0%{transform:scale(0);opacity:.5}100%{transform:scale(6);opacity:0}}.pc{position:fixed;border-radius:50%;background:rgba(124,58,237,.08);pointer-events:none;z-index:9992;animation:pp 1.2s ease-out forwards}</style><script>document.addEventListener("click",e=>{const el=document.createElement("div");el.className="pc";const s=20;el.style.cssText=`width:${s}px;height:${s}px;left:${e.clientX-s/2}px;top:${e.clientY-s/2}px;`;document.body.appendChild(el);setTimeout(()=>el.remove(),1200);});</script>'
    if concept in ("floral", "sakura"):
        c1 = "rgba(232,56,109,.18)" if concept == "floral" else "rgba(181,48,74,.12)"
        return f'<style>@keyframes ls{{0%,100%{{opacity:0;transform:scale(.4)}}50%{{opacity:.1;transform:scale(1)}}}}.lb{{position:fixed;border-radius:50%;pointer-events:none;z-index:9992;background:radial-gradient(circle,{c1},transparent 70%);filter:blur(25px);animation:ls ease-in-out infinite}}</style><script>(()=>{{for(let i=0;i<5;i++){{const el=document.createElement("div");el.className="lb";const s=80+Math.random()*130;el.style.cssText=`width:${{s}}px;height:${{s}}px;top:${{10+Math.random()*70}}%;left:${{10+Math.random()*75}}%;animation-duration:${{4+Math.random()*5}}s;animation-delay:${{Math.random()*3}}s;`;document.body.appendChild(el);}}}})();</script>'
    if concept == "ocean":
        return '<style>@keyframes wp{0%,100%{opacity:.04}50%{opacity:.08}}#ow{position:fixed;bottom:0;left:0;right:0;height:6px;pointer-events:none;z-index:9993;background:linear-gradient(90deg,transparent,#0EA5E9 20%,#38BDF8 50%,#0EA5E9 80%,transparent);animation:wp 4s ease-in-out infinite;filter:blur(2px)}</style><div id="ow"></div>'
    return ""
# ══════════════════════════════════════════════════════
# 섹션 빌더
# ══════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════
# [v8] 섹션 렌더러 — 핵심 섹션 전면 교체
#  - 랜덤/해시로 레이아웃이 매번 바뀌던 구조 제거 → 같은 입력이면 같은 결과
#  - 이모지 아이콘·★ 남발·하드코딩 감성 문구 제거
#  - 문구는 [[핵심어]] 강조 → 포인트 컬러로 표시
# ══════════════════════════════════════════════════════
import html as _html

def _t(v) -> str:
    """AI/사용자 문구 → 안전한 HTML (줄바꿈 → <br>, [[ ]] → 강조)"""
    s = strip_hanja(str(v or ""))
    s = s.replace("<br>", "\n").replace("<br/>", "\n")
    s = _html.escape(s, quote=False)
    s = re.sub(r'\[\[(.+?)\]\]', r'<span class="hl">\1</span>', s)
    return s.replace("\n", "<br>")

def _head(eyebrow: str, title: str, sub: str = "", align: str = "center") -> str:
    cls = "ds-head" + ("" if align == "center" else " left")
    return (f'<div class="{cls} rv">'
            + (f'<div class="ds-eyebrow">{_t(eyebrow)}</div><br>' if eyebrow else "")
            + f'<h2 class="ds-h2">{_t(title)}</h2>'
            + (f'<p class="ds-sub">{_t(sub)}</p>' if sub else "")
            + '</div>')

def _check_svg() -> str:
    return ('<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">'
            '<circle cx="12" cy="12" r="12" fill="var(--c1)"/>'
            '<path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="var(--on-c1,#fff)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def _bg_vars(bg_url, dark):   # (레거시 호환용 — 다른 코드에서 쓸 수 있어 유지)
    if not bg_url:
        return {"hero_bg": "background:var(--bg)", "overlay": "", "tc": "color:var(--text)",
                "t70c": "color:var(--t70)", "c1c": "var(--c1)", "bdc": "var(--bd)",
                "card_bg": "rgba(255,255,255,.05)" if dark else "var(--bg)",
                "btn_s": "", "top_brd": "var(--bd)", "blur": ""}
    return {"hero_bg": f"background:var(--bg) url('{bg_url}') center/cover no-repeat",
            "overlay": '<div style="position:absolute;inset:0;background:rgba(0,0,0,0.60);z-index:1;pointer-events:none"></div>',
            "tc": "color:#fff", "t70c": "color:rgba(255,255,255,.82)", "c1c": "#fff",
            "bdc": "rgba(255,255,255,.28)", "card_bg": "rgba(0,0,0,.7)",
            "btn_s": "color:#fff;border-color:rgba(255,255,255,.4)",
            "top_brd": "rgba(255,255,255,.22)", "blur": "backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);"}


def sec_banner(d, cp, T):
    title   = cp.get("bannerTitle") or d["purpose_label"] or f'{d["subject"]} 강좌'
    kicker  = cp.get("bannerKicker", "")
    lead    = cp.get("bannerLead", "")
    sub     = cp.get("bannerSub", "")
    tagline = cp.get("brandTagline", "")
    cta     = cp.get("ctaCopy") or "수강신청 하기"
    bg_url  = cp.get("bg_photo_url", "")
    kv      = st.session_state.get("kv_img_b64", "")
    active  = st.session_state.get("active_sections", [])
    second  = ('<a class="ds-btn ghost" href="#video">OT 영상 보기</a>' if "video" in active
               else '<a class="ds-btn ghost" href="#curriculum">커리큘럼 보기</a>' if "curriculum" in active else "")
    n = len(strip_hanja(title))
    size = "clamp(56px,10vw,136px)" if n <= 10 else "clamp(44px,7.5vw,104px)" if n <= 16 else "clamp(36px,5.5vw,76px)"

    # 배경 사진이 있으면 그 섹션 안에서만 글자색 변수를 흰색으로 덮어씀 → 가독성 자동 확보
    if bg_url:
        sec_style = (f"background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,.72)),url('{bg_url}') center/cover no-repeat;"
                     "--text:#fff;--t70:rgba(255,255,255,.82);--t45:rgba(255,255,255,.6);--bd:rgba(255,255,255,.35);")
    else:
        sec_style = ("background:radial-gradient(70% 55% at 50% 0%,color-mix(in srgb,var(--c1) 16%,transparent),transparent 70%),var(--bg);")

    align_center = not kv
    text_html = (
        (f'<div class="ds-badge">{_t(sub)}</div>' if sub else "")
        + (f'<p class="ds-kicker">{_t(kicker)}</p>' if kicker else "")
        + f'<h1 class="ds-wordmark st" style="font-size:{size}">{_t(title)}</h1>'
        + (f'<p class="ds-lead">{_t(lead)}</p>' if lead else "")
        + f'<div class="ds-btns" style="margin-top:40px;{"justify-content:center" if align_center else ""}">'
        + f'<a class="ds-btn" href="#cta">{_t(cta)}</a>{second}</div>'
        + (f'<div class="ds-tagline">{_t(tagline)}</div>' if tagline else "")
    )
    if kv:
        inner = (f'<div class="ds-split"><div class="rv">{text_html}</div>'
                 f'<div class="ds-kv rv d1"><img src="{kv}" alt="{_html.escape(strip_hanja(title))}"></div></div>')
    else:
        inner = f'<div class="rv" style="text-align:center;max-width:880px;margin:0 auto">{text_html}</div>'
    return (f'<section id="hero" class="ds-sec" style="min-height:min(92vh,880px);display:flex;align-items:center;'
            f'padding-top:clamp(96px,12vw,150px);padding-bottom:clamp(80px,10vw,130px);{sec_style}">'
            f'<div class="ds-in" style="width:100%">{inner}</div></section>')


def sec_why(d, cp, T):
    reasons = []
    for it in cp.get("whyReasons", []) or []:
        if isinstance(it, (list, tuple)) and len(it) >= 3:
            reasons.append((str(it[0]), str(it[1]), str(it[2])))
        elif isinstance(it, dict):
            reasons.append((str(it.get("no", "")), str(it.get("title", "")), str(it.get("desc", ""))))
    if not reasons:
        return ""
    cards = "".join(
        f'<div class="ds-card rv d{min(i+1,4)}"><span class="ds-num">{i+1:02d}</span>'
        f'<h3>{_t(tt)}</h3><p>{_t(dc)}</p></div>'
        for i, (_no, tt, dc) in enumerate(reasons[:4]))
    g = "ds-g3" if len(reasons) == 3 else "ds-g2"
    return (f'<section id="why" class="ds-sec bg2"><div class="ds-in">'
            + _head(cp.get("whyEyebrow") or "THE PROBLEM", cp.get("whyTitle") or "이런 고민, 하고 있지 않나요?", cp.get("whySub", ""))
            + f'<div class="ds-grid {g}">{cards}</div></div></section>')


def sec_intro(d, cp, T):
    label = d["purpose_label"] or d["subject"]
    title = cp.get("introTitle") or f"이게 바로,\n[[{label}]]입니다."
    desc  = cp.get("introDesc", "")
    bio   = cp.get("introBio", "")
    if not desc and not cp.get("introTitle"):
        return ""
    chips = "".join(f'<span class="ds-chip">{_t(x)}</span>' for x in [d["subject"], d.get("target", "")] + list(cp.get("bannerTags") or [])[:3] if x)
    return (f'<section id="intro" class="ds-sec"><div class="ds-in"><div class="ds-split" style="align-items:start">'
            f'<div class="rv"><div class="ds-eyebrow">{_t(cp.get("introEyebrow") or "THE SOLUTION")}</div><br>'
            f'<h2 class="ds-h2" style="font-size:clamp(30px,4vw,52px)">{_t(title)}</h2></div>'
            f'<div class="rv d1"><p style="font-size:clamp(16px,1.4vw,18px);line-height:1.95;color:var(--t70);margin:0;word-break:keep-all">{_t(desc)}</p>'
            + (f'<p class="ds-note">{_t(bio)}</p>' if bio else "")
            + (f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:24px">{chips}</div>' if chips else "")
            + '</div></div></div></section>')


def sec_curriculum(d, cp, T):
    steps = [s for s in (cp.get("curriculumSteps") or []) if isinstance(s, (list, tuple)) and len(s) >= 3]
    if not steps:
        return ""
    n = len(steps)
    g = {1: "ds-g2", 2: "ds-g2", 3: "ds-g3"}.get(n, "ds-g4" if n == 4 else "ds-g3")
    cards = ""
    for i, s in enumerate(steps):
        period = str(s[3]).strip() if len(s) > 3 else ""
        cards += (f'<div class="ds-card ds-step rv d{min(i+1,4)}" style="border-top:3px solid var(--c1)">'
                  f'<div class="ds-step-top"><span class="ds-step-no">STEP {i+1:02d}</span>'
                  + (f'<span class="ds-chip">{_t(period)}</span>' if period else "")
                  + f'</div><h3>{_t(s[1])}</h3><p>{_t(s[2])}</p></div>')
    return (f'<section id="curriculum" class="ds-sec bg2"><div class="ds-in">'
            + _head(cp.get("curriculumEyebrow") or "ROADMAP", cp.get("curriculumTitle") or f"{d['purpose_label']} 커리큘럼", cp.get("curriculumSub", ""))
            + f'<div class="ds-grid {g} ds-steps">{cards}</div></div></section>')


def sec_target(d, cp, T):
    items = [x for x in (cp.get("targetItems") or []) if str(x).strip()]
    if not items:
        return ""
    cards = "".join(f'<div class="ds-card ds-check rv d{min(i+1,4)}">{_check_svg()}<p>{_t(x)}</p></div>'
                    for i, x in enumerate(items))
    return (f'<section id="target" class="ds-sec"><div class="ds-in">'
            + _head("FOR YOU", cp.get("targetTitle") or "이런 학생에게 추천합니다")
            + f'<div class="ds-grid ds-g2" style="max-width:920px;margin:0 auto">{cards}</div></div></section>')


def _parse_reviews(cp):
    out = []
    for r in cp.get("reviews", []) or []:
        if isinstance(r, dict):
            out.append([str(r.get("quote", r.get("text", ""))), str(r.get("name", "수강생")), str(r.get("badge", ""))])
        elif isinstance(r, (list, tuple)) and r:
            row = list(r) + ["", ""]
            out.append([str(row[0]), str(row[1]), str(row[2])])
    return [x for x in out if x[0].strip()]

def sec_reviews(d, cp, T):
    reviews = _parse_reviews(cp)
    if not reviews:
        return ""
    label = d["purpose_label"] or d["subject"]
    cards = "".join(
        f'<div class="ds-card ds-quote rv d{min(i+1,4)}"><div class="ds-stars">★★★★★</div>'
        f'<p style="margin-top:14px">{_t(txt)}</p>'
        f'<div class="ds-meta"><span>{_t(nm)}</span><span>{_t(bd)}</span></div></div>'
        for i, (txt, nm, bd) in enumerate(reviews[:6]))
    g = "ds-g3" if len(reviews) % 3 == 0 else "ds-g2"
    sample_note = ('<p class="ds-sample">※ AI가 만든 예시 후기입니다. 게시 전 실제 수강평으로 교체하세요. '
                   '(왼쪽 \'문구 직접 편집 → 수강평\'에서 교체하면 이 안내는 사라집니다)</p>'
                   if cp.get("_reviews_sample") and not st.session_state.get("_exporting") else "")
    return (f'<section id="reviews" class="ds-sec bg2"><div class="ds-in">'
            + _head("REAL REVIEW", cp.get("reviewsTitle") or f"수강생이 말하는 [[{label}]]")
            + f'<div class="ds-grid {g}">{cards}</div>{sample_note}</div></section>')


def sec_faq(d, cp, T):
    faqs = []
    for item in cp.get("faqs", []) or []:
        if isinstance(item, dict):
            faqs.append([item.get("question", item.get("q", "")), item.get("answer", item.get("a", ""))])
        elif isinstance(item, (list, tuple)) and len(item) >= 2:
            faqs.append([str(item[0]), str(item[1])])
    faqs = [f for f in faqs if str(f[0]).strip()]
    if not faqs:
        return ""
    rows = "".join(f'<details{" open" if i == 0 else ""}><summary><b>Q</b><span>{_t(q)}</span></summary>'
                   f'<div class="a">{_t(a)}</div></details>' for i, (q, a) in enumerate(faqs))
    return (f'<section id="faq" class="ds-sec"><div class="ds-in">'
            + _head("FAQ", cp.get("faqTitle") or "자주 묻는 질문")
            + f'<div class="ds-faq rv">{rows}</div></div></section>')


def sec_cta(d, cp, T):
    tt    = cp.get("ctaTitle") or f"{d['purpose_label'] or d['subject']}, 지금 시작하세요"
    sub   = cp.get("ctaSub", "")
    cc    = cp.get("ctaCopy") or "수강신청 하기"
    badge = cp.get("ctaBadge", "")
    ct    = _cta_text_color(T)
    title_html = _t(tt).replace('class="hl"', 'class="hl" style="color:inherit;text-decoration:underline;text-underline-offset:.18em"')
    return (
        f'<section id="cta" class="ds-cta" style="background:{T["cta"]};--text:{ct["txt"]};--t70:{ct["txt70"]};--c1:{ct["btn_bg"]};--on-c1:{ct["btn_col"]}">'
        f'<div class="ds-in rv">'
        + (f'<div class="ds-eyebrow" style="color:{ct["txt"]}">{_t(badge)}</div><br>' if badge else "")
        + f'<h2 class="ds-h2" style="color:{ct["txt"]};font-size:clamp(28px,4vw,48px)">{title_html}</h2>'
        + (f'<p class="ds-sub" style="color:{ct["txt70"]}">{_t(sub)}</p>' if sub else "")
        + f'<div class="ds-btns" style="justify-content:center;margin-top:36px"><a class="ds-btn" href="#">{_t(cc)}</a></div>'
        + '</div></section>')


DEFAULT_NOTICE = """본 강좌의 수강 기간, 교재 배송 일정은 수강신청 페이지의 안내를 따릅니다.
이벤트 혜택은 대성마이맥 회원 정보 기준으로 지급되며, 부정 참여 시 지급이 취소될 수 있습니다.
이벤트 내용은 회사 사정에 따라 사전 고지 없이 변경 또는 조기 종료될 수 있습니다.
경품의 제세공과금은 대성마이맥이 부담합니다. (해당 시)"""

def sec_notice(d, cp, T):
    raw = st.session_state.get("notice_text") or DEFAULT_NOTICE
    items = [x.strip(" -•\t") for x in raw.splitlines() if x.strip()]
    if not items:
        return ""
    lis = "".join(f"<li>{_html.escape(x)}</li>" for x in items)
    return (f'<section id="notice" class="ds-notice"><div class="ds-in">'
            f'<h4>유의사항</h4><ul>{lis}</ul></div></section>')

def sec_video(d, cp, T):
    """[v8] OT 영상 섹션"""
    v_url = cp.get("videoUrl", "")
    m = re.search(r'(?:youtu\.be/|v=|embed/|shorts/)([A-Za-z0-9_-]{11})', v_url or "")
    v_url = f"https://www.youtube.com/embed/{m.group(1)}" if m else ""   # 일반 유튜브 링크도 자동 변환
    body = (f'<iframe src="{v_url}" title="OT 영상" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>'
            if v_url else '<span>사이드바에 유튜브 링크를 넣으면 이 자리에 영상이 들어갑니다</span>')
    label = d["purpose_label"] or d["subject"]
    return (f'<section id="video" class="ds-sec"><div class="ds-in">'
            + _head(cp.get("videoTag") or "OFFICIAL TRAILER", cp.get("videoTitle") or f"[[{label}]] 오리엔테이션", cp.get("videoSub", ""))
            + f'<div class="ds-video rv" style="max-width:920px;margin:0 auto">{body}</div></div></section>')

# ══════════════════════════════════════════════════════
# [v8] 이벤트 · 기획전 섹션 — 디자인 시스템 적용 + 지어낸 기본값(‘D-30’, ‘최대 30%’, ‘성적 보장’) 제거
# ══════════════════════════════════════════════════════
def _info_table(rows) -> str:
    trs = "".join(
        f'<div style="display:grid;grid-template-columns:140px 1fr;border-bottom:1px solid var(--bd)">'
        f'<div style="padding:16px 18px;background:var(--text);color:var(--bg);font-weight:800;font-size:14px">{_t(k)}</div>'
        f'<div style="padding:16px 20px;font-weight:600;color:var(--text);font-size:15px">{_t(v)}</div></div>'
        for k, v in rows)
    return f'<div class="rv" style="max-width:760px;margin:0 auto;border-top:2px solid var(--text)">{trs}</div>'

def sec_event_overview(d, cp, T):
    rows = []
    for row in cp.get("eventDetails") or []:
        if isinstance(row, (list, tuple)):
            r = [str(x) for x in row]
            if len(r) >= 3: rows.append((r[1], r[2]))
            elif len(r) == 2: rows.append((r[0], r[1]))
    if not rows:
        rows = [("이벤트 기간", st.session_state.get("event_info") or "[기간 입력]"), ("참여 대상", "[대상 입력]"), ("당첨자 발표", "[발표일 입력]")]
    return (f'<section id="event-overview" class="ds-sec"><div class="ds-in">'
            + _head("EVENT", cp.get("eventTitle") or "이벤트 안내", cp.get("eventDesc", ""))
            + _info_table(rows) + '</div></section>')

def _benefit_cards(items) -> str:
    out = ""
    for i, b in enumerate(items):
        if not isinstance(b, dict):
            continue
        badge = b.get("badge", "")
        out += (f'<div class="ds-card rv d{min(i+1,4)}"><div style="display:flex;justify-content:space-between;align-items:center">'
                f'<span class="ds-num">{i+1:02d}</span>'
                + (f'<span class="ds-chip" style="color:var(--c1);border-color:var(--c1)">{_t(badge)}</span>' if badge else "")
                + f'</div><h3>{_t(b.get("title",""))}</h3><p>{_t(b.get("desc",""))}</p></div>')
    return out

def sec_event_benefits(d, cp, T):
    items = [b for b in (cp.get("eventBenefits") or []) if isinstance(b, dict) and b.get("title")]
    if not items:
        return ""
    g = "ds-g3" if len(items) == 3 else "ds-g2"
    return (f'<section id="event-benefits" class="ds-sec bg2"><div class="ds-in">'
            + _head("BENEFIT", cp.get("benefitsTitle") or "참여 혜택")
            + f'<div class="ds-grid {g}">{_benefit_cards(items)}</div></div></section>')

def sec_event_deadline(d, cp, T):
    msg = cp.get("deadlineMsg", "")
    if not msg and not cp.get("deadlineTitle"):
        return ""
    ct = _cta_text_color(T)
    return (f'<section id="event-deadline" class="ds-cta" style="background:{T["cta"]};--text:{ct["txt"]};--t70:{ct["txt70"]};--c1:{ct["btn_bg"]};--on-c1:{ct["btn_col"]}">'
            f'<div class="ds-in rv"><div class="ds-eyebrow" style="color:{ct["txt"]}">NOTICE</div><br>'
            f'<h2 class="ds-h2" style="color:{ct["txt"]}">{_t(cp.get("deadlineTitle") or "마감 안내")}</h2>'
            f'<p class="ds-sub" style="color:{ct["txt70"]}">{_t(msg)}</p>'
            f'<div class="ds-btns" style="justify-content:center;margin-top:32px"><a class="ds-btn" href="#cta">{_t(cp.get("ctaCopy") or "이벤트 참여하기")}</a></div>'
            f'</div></section>')

def sec_fest_hero(d, cp, T):
    t   = cp.get("festHeroTitle") or f"{d['subject']} 기획전"
    cc  = cp.get("festHeroCopy", "")
    sub = cp.get("festHeroSub", "")
    bg_url = cp.get("bg_photo_url", "")
    style = (f"background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,.72)),url('{bg_url}') center/cover no-repeat;--text:#fff;--t70:rgba(255,255,255,.82);"
             if bg_url else "background:radial-gradient(70% 55% at 50% 0%,color-mix(in srgb,var(--c1) 16%,transparent),transparent 70%),var(--bg);")
    stats = "".join(f'<div><div style="font-family:var(--fd),var(--fk);font-size:32px;font-weight:900;color:var(--c1)">{_t(a)}</div>'
                    f'<div style="font-size:13px;color:var(--t70);margin-top:4px">{_t(b)}</div></div>'
                    for a, b in (cp.get("festHeroStats") or []) if str(a).strip())
    return (f'<section id="fest-hero" class="ds-sec" style="min-height:min(86vh,820px);display:flex;align-items:center;{style}">'
            f'<div class="ds-in rv" style="text-align:center;width:100%">'
            f'<div class="ds-badge">{_t(d["subject"])} 기획전</div>'
            + (f'<p class="ds-kicker">{_t(cc)}</p>' if cc else "")
            + f'<h1 class="ds-wordmark st" style="font-size:clamp(48px,8vw,112px)">{_t(t)}</h1>'
            + (f'<p class="ds-lead" style="max-width:680px;margin-left:auto;margin-right:auto">{_t(sub)}</p>' if sub else "")
            + (f'<div style="display:flex;gap:56px;justify-content:center;margin-top:48px">{stats}</div>' if stats else "")
            + '</div></section>')

def sec_fest_lineup(d, cp, T):
    lineup = [l for l in (cp.get("festLineup") or []) if isinstance(l, dict) and l.get("name")]
    if not lineup:
        return ""
    cards = "".join(
        f'<div class="ds-card rv d{min(i+1,4)}" style="text-align:center">'
        f'<div style="width:96px;height:96px;border-radius:50%;margin:0 auto 18px;background:var(--bg3);border:1px solid var(--bd);'
        f'display:flex;align-items:center;justify-content:center;font-size:12px;color:var(--t45)">사진</div>'
        + (f'<span class="ds-chip">{_t(l.get("tag",""))}</span>' if l.get("tag") else "")
        + f'<h3>{_t(l.get("name",""))}</h3><p>{_t(l.get("tagline",""))}</p></div>'
        for i, l in enumerate(lineup))
    g = "ds-g4" if len(lineup) >= 4 else "ds-g3" if len(lineup) == 3 else "ds-g2"
    return (f'<section id="fest-lineup" class="ds-sec bg2"><div class="ds-in">'
            + _head("LINE UP", cp.get("festLineupTitle") or "강사 라인업", cp.get("festLineupSub", ""))
            + f'<div class="ds-grid {g}">{cards}</div></div></section>')

def sec_fest_benefits(d, cp, T):
    items = [b for b in (cp.get("festBenefits") or []) if isinstance(b, dict) and b.get("title")]
    if not items:
        return ""
    g = "ds-g3" if len(items) == 3 else "ds-g2"
    return (f'<section id="fest-benefits" class="ds-sec"><div class="ds-in">'
            + _head("BENEFIT", cp.get("festBenefitsTitle") or "기획전 혜택")
            + f'<div class="ds-grid {g}">{_benefit_cards(items)}</div></div></section>')

def sec_fest_cta(d, cp, T):
    tmp = dict(cp)
    tmp["ctaTitle"] = cp.get("festCtaTitle") or f"{d['subject']} 기획전, 지금 신청하세요"
    tmp["ctaSub"]   = cp.get("festCtaSub", "")
    tmp["ctaCopy"]  = "기획전 통합 신청"
    tmp["ctaBadge"] = ""
    return sec_cta(d, tmp, T).replace('id="cta"', 'id="fest-cta"', 1)

# ═══════════════════════════════════════════════════════
# SB 시트 생성
# ═══════════════════════════════════════════════════════
def generate_sb_sheet(cp: dict, ordered_secs: list) -> str:
    LAYOUT_NAMES = {   # [v8] 레이아웃 고정 → 디자이너 전달용 이름
        "banner":     ["킥커 + 워드마크 + 설명 (키비주얼 있으면 좌우 분할)"],
        "why":        ["THE PROBLEM — 헤드라인 + 증상 카드 3개"],
        "intro":      ["THE SOLUTION — 좌: 정체 선언 / 우: 설명"],
        "video":      ["OT 영상 16:9"],
        "curriculum": ["ROADMAP — 단계 카드 가로 배열"],
        "target":     ["체크 카드 2열"],
        "reviews":    ["후기 카드 그리드"],
        "faq":        ["아코디언 1열"],
        "cta":        ["풀폭 컬러 블록 + 버튼"],
    }

    lines = [
        f"# 📋 스토리보드 시트\n",
        f"| 항목 | 내용 |",
        f"|------|------|",
        f"| 강좌명 | **{st.session_state.purpose_label}** |",
        f"| 강사 | {st.session_state.instructor_name or '—'} |",
        f"| 과목 | {st.session_state.subject} |",
        f"| 목적 | {st.session_state.purpose_type} |",
        f"| 어조 | {st.session_state.copy_tone} |",
        f"\n---\n",
    ]

    for i, sec_id in enumerate(ordered_secs):
        if sec_id == "custom_section":
            continue

        sec_label = SEC_LABELS.get(sec_id, sec_id)

        # 레이아웃 이름 결정
        layout_name = "자동 결정"
        if sec_id in LAYOUT_NAMES:
            names = LAYOUT_NAMES[sec_id]
            text_hash = sum(ord(c) for c in str(cp.get("bannerTitle", "")) + sec_id)
            layout_name = names[text_hash % len(names)]

        lines.append(f"## {i+1:02d}. {sec_label}")
        lines.append(f"> **레이아웃 컨셉:** {layout_name}\n")

        # 섹션별 핵심 카피 추출
        if sec_id == "banner":
            lines.append(f"- **킥커:** {cp.get('bannerKicker', '—')}")
            lines.append(f"- **메인 카피:** {cp.get('bannerTitle', '—')}")
            lines.append(f"- **서브 뱃지:** {cp.get('bannerSub', '—')}")
            lines.append(f"- **리드 문구:** {(cp.get('bannerLead') or '')[:80]}{'...' if len(cp.get('bannerLead') or '') > 80 else ''}")
            lines.append(f"- **CTA 버튼:** {cp.get('ctaCopy', '—')}")
            lines.append(f"- **영문 슬로건:** {cp.get('brandTagline', '—')}")
            if cp.get("bannerVisual"):
                lines.append(f"\n🎥 **비주얼 디렉션:** {cp.get('bannerVisual')}")

        elif sec_id == "intro":
            lines.append(f"- **섹션 제목:** {cp.get('introTitle', '—')}")
            lines.append(f"- **소개 본문:** {(cp.get('introDesc') or '')[:80]}...")
            lines.append(f"- **한줄 약력:** {cp.get('introBio', '—')}")
            if cp.get("introVisual"):
                lines.append(f"\n🎥 **비주얼 디렉션:** {cp.get('introVisual')}")

        elif sec_id == "why":
            lines.append(f"- **섹션 제목:** {cp.get('whyTitle', '—')}")
            lines.append(f"- **서브:** {cp.get('whySub', '—')}")
            for r in (cp.get("whyReasons") or []):
                if len(r) >= 3:
                    lines.append(f"  - 📌 **{r[1]}** — {str(r[2])[:60]}...")
            if cp.get("whyVisual"):
                lines.append(f"\n🎥 **비주얼 디렉션:** {cp.get('whyVisual')}")

        elif sec_id == "curriculum":
            lines.append(f"- **섹션 제목:** {cp.get('curriculumTitle', '—')}")
            for s in (cp.get("curriculumSteps") or []):
                if len(s) >= 3:
                    lines.append(f"  - STEP {s[0]} **{s[1]}** ({s[3] if len(s)>3 else '—'}): {str(s[2])[:50]}...")

        elif sec_id == "target":
            lines.append(f"- **섹션 제목:** {cp.get('targetTitle', '—')}")
            for t in (cp.get("targetItems") or []):
                lines.append(f"  - ✔ {str(t)[:60]}")

        elif sec_id == "reviews":
            for rv in (cp.get("reviews") or [])[:3]:
                if isinstance(rv, (list, tuple)) and len(rv) >= 3:
                    lines.append(f"  - ⭐ \"{str(rv[0])[:50]}...\" — {rv[1]} ({rv[2]})")

        elif sec_id == "cta":
            lines.append(f"- **CTA 제목:** {cp.get('ctaTitle', '—')}")
            lines.append(f"- **서브 문구:** {cp.get('ctaSub', '—')}")
            lines.append(f"- **버튼:** {cp.get('ctaCopy', '—')}")
            lines.append(f"- **뱃지:** {cp.get('ctaBadge', '—')}")

        elif sec_id == "faq":
            for fq in (cp.get("faqs") or [])[:3]:
                if len(fq) >= 2:
                    lines.append(f"  - Q: {fq[0]}")

        lines.append("\n---\n")

    return "\n".join(lines)
    
def gen_custom_sec(topic: str) -> dict:
    inst_ctx = _get_instructor_context()
    EVENT_KWS = ["이벤트", "후기", "수강평", "기대평", "경품", "추첨", "선물", "상품", "이벤", "기념"]
    is_event = any(kw in topic for kw in EVENT_KWS)

    if is_event:
        prompt = (
            f"수능 교육 랜딩페이지 이벤트 섹션 생성.\n\n"
            f"강사/과목: {inst_ctx}\n"
            f"이벤트 주제: \"{topic}\"\n"
            f"브랜드: {st.session_state.purpose_label}\n\n"
            f"규칙:\n"
            f"- title: 20자이내 임팩트 있는 이벤트 제목\n"
            f"- desc: 참여 독려 문장 40자이내\n"
            f"- prize_name: 실제 상품명 (예: [스타벅스] 아이스 아메리카노, [배스킨라빈스] 파인트)\n"
            f"- raffle_count: 추첨 인원 (예: \"30명\")\n"
            f"- event_details: 4행 이벤트 정보 (기간/대상/발표/혜택)\n"
            f"JSON만 반환:\n"
            f"{{\"tag\":\"{topic[:6]}\","
            f"\"title\":\"이벤트 제목 20자\","
            f"\"desc\":\"설명 40자\","
            f"\"event_style\":true,"
            f"\"prize_name\":\"상품명\","
            f"\"prize_img\":\"\","
            f"\"raffle_count\":\"30명\","
            f"\"event_details\":["
            f"[\"이벤트 기간\",\"{st.session_state.get('event_info') or '[기간 입력]'}\"],"
            f"[\"이벤트 대상\",\"강좌 수강생\"],"
            f"[\"당첨자 발표\",\"[발표일 입력]\"],"
            f"[\"혜택\",\"상품명\"]]"
            f"}}"
        )
    else:
        prompt = (
            f"수능 교육 랜딩페이지의 추가 섹션을 만들어.\n\n"
            f"===강사/페이지 정보===\n{inst_ctx}\n"
            f"과목: {st.session_state.subject} | 브랜드: {st.session_state.purpose_label}\n\n"
            f"===섹션 주제===\n\"{topic}\"\n\n"
            f"===중요 규칙===\n"
            f"- 반드시 \"{topic}\" 주제로만 작성. 다른 내용 절대 금지\n"
            f"- tag: \"{topic[:6]}\" 관련 짧은 레이블\n"
            f"- title: 20자 이내 제목\n"
            f"- desc: 60자 이내 설명 문장\n"
            f"- items 각 desc: 45자 이상 구체적 설명\n"
            f"- 한자 금지\n\n"
            f"JSON만 반환:\n"
            f"{{\"tag\":\"{topic[:6]}\","
            f"\"title\":\"{topic} 안내\","
            f"\"desc\":\"{topic}에 대한 60자 내외 설명\","
            f"\"items\":["
            f"{{\"icon\":\"이모지\",\"title\":\"15자이내\",\"desc\":\"45자이상 구체적 설명\"}},"
            f"{{\"icon\":\"이모지\",\"title\":\"15자이내\",\"desc\":\"45자이상\"}}]"
            f"}}"
        )

    last_err = None
    for _attempt in range(3):
        try:
            return safe_json(call_ai(prompt, max_tokens=900))
        except Exception as e:
            last_err = e
            time.sleep(1)
    raise last_err
    
def _sec_event_promo(d: dict, c: dict, T: dict) -> str:
    """대성마이맥 스타일 이벤트 섹션 (상품+추첨배지+블랙라벨 정보표+입력폼) (가독성 및 색상 개선 버전)"""
    tag          = strip_hanja(c.get("tag", "이벤트"))
    title        = strip_hanja(c.get("title", "이벤트"))
    desc         = strip_hanja(c.get("desc", ""))
    prize_name   = strip_hanja(c.get("prize_name", ""))
    prize_img    = str(c.get("prize_img", ""))
    raffle_count = strip_hanja(str(c.get("raffle_count", "30명")))
    details      = c.get("event_details", [])
    
    # 1. 상품 이미지 & 원형 뱃지 (뱃지 색상 및 그림자 강조)
    num_only = ''.join(filter(str.isdigit, raffle_count)) if raffle_count else ""
    prize_visual = f'<div style="position:relative; display:inline-block; margin:0 auto;">'
    if raffle_count:
        prize_visual += (
            f'<div style="position:absolute; top:-10px; left:-20px; width:68px; height:68px; '
            f'background:#111; color:#fff; border-radius:50%; display:flex; flex-direction:column; '
            f'align-items:center; justify-content:center; box-shadow:0 6px 15px rgba(0,0,0,.3); z-index:2">'
            f'<span style="font-family:var(--fh); font-weight:900; font-size:22px; line-height:1">{num_only if num_only else "🎁"}</span>'
            f'<span style="font-size:11px; font-weight:700; margin-top:2px">{"명 추첨" if num_only else "추첨"}</span>'
            f'</div>'
        )
    if prize_img and prize_img.startswith("http"):
        prize_visual += f'<img src="{prize_img}" alt="{prize_name}" style="height:200px; object-fit:contain; position:relative; z-index:1">'
    else:
        prize_visual += (
            f'<div style="width:200px; height:200px; border-radius:50%; background:#fcfcfc; '
            f'border:2px dashed #ddd; display:flex; flex-direction:column; align-items:center; '
            f'justify-content:center; padding:20px; text-align:center; position:relative; z-index:1; box-shadow:inset 0 0 20px rgba(0,0,0,.02)">'
            f'<div style="font-size:56px; filter:drop-shadow(0 10px 10px rgba(0,0,0,.05))">🎁</div>'
            f'</div>'
        )
    prize_visual += f'</div>'

    # 2. 이벤트 정보 테이블 (블랙 라벨 스타일) (가독성 대폭 개선)
    detail_rows = "".join(
        f'<div style="display:flex; margin-bottom:4px; box-shadow:0 2px 8px rgba(0,0,0,.08); border-radius:4px; overflow:hidden;">'
        # 왼쪽 라벨 (진한 차콜, 흰색 글씨)
        f'<div style="width:110px; background:#1a1a1a; color:#fff; padding:12px; font-size:12.5px; '
        f'font-weight:700; display:flex; align-items:center; justify-content:center; letter-spacing:-0.02em; border-right:1px solid #333;">'
        f'{strip_hanja(str(row[0]))}</div>'
        # 오른쪽 값 (아주 연한 회색 배경, 진한 글씨 - 가독성 확보)
        f'<div style="flex:1; background:#f5f5f5; color:#222; padding:12px 18px; '
        f'font-size:13.5px; font-weight:600; display:flex; align-items:center;">{strip_hanja(str(row[1]))}</div>'
        f'</div>'
        for row in details if isinstance(row, (list, tuple)) and len(row) >= 2
    )

    # 3. 수강후기/기대평 입력 폼 (가독성 및 버튼 색상 개선)
    input_form = (
        f'<div style="background:#fff; padding:20px 24px; margin-top:32px; box-shadow:0 8px 30px rgba(0,0,0,.06); border:1px solid #eee; border-radius:4px;">'
        f'<div style="display:flex; align-items:center; gap:8px; margin-bottom:16px;">'
        f'<span style="display:inline-flex; align-items:center; justify-content:center; width:16px; height:16px; '
        f'background:#D32F2F; color:#fff; border-radius:50%; font-size:11px; font-weight:900; line-height:1">!</span>'
        f'<span style="font-size:11.5px; color:#D32F2F; font-weight:600; letter-spacing:-0.02em;">'
        f'수강후기/기대평은 3개 이상의 강의 수강 시 작성할 수 있습니다. 단, 2개 이하의 강의로 구성된 강좌는 모든 강의를 수강해야 합니다.</span>'
        f'</div>'
        f'<div style="display:flex; gap:0; border:1px solid #ddd; border-radius:2px; overflow:hidden;">'
        f'<input type="text" placeholder="{title} 남기고 상품 받자!" '
        f'style="flex:1; padding:16px 20px; border:none; font-size:14px; outline:none; background:#fafafa; color:#333;" readonly>'
        # 버튼을 완전한 '블랙 라벨' 스타일로 검은색으로 변경
        f'<button style="background:#111; color:#fff; border:none; padding:0 36px; font-weight:800; font-size:14px; cursor:pointer; transition:background 0.2s;" '
        f'onmouseover="this.style.background=\'#000\'" onmouseout="this.style.background=\'#111\'">작성하기</button>'
        f'</div>'
        f'</div>'
    )

    prize_name_html = f'<div style="margin-top:20px; font-size:14px; font-weight:800; color:#333; text-align:center;">{prize_name}</div>' if prize_name else ""

    # 4. 전체 HTML 조립 (헤더 색상 개선 및 섹션 배경색 고정)
    return (
        # 'sec alt' 클래스 대신 스타일을 직접 지정하여 흰색 배경으로 고정
        f'<section class="sec" style="background:#fff" id="custom-section">'
        f'<div style="max-width:860px; margin:0 auto">'
        f'<div class="rv" style="text-align:center; margin-bottom:48px">'
        # 태그 라인 색상 및 배경 개선
        f'<div style="display:inline-flex; align-items:center; gap:8px; border:1px solid #aaa; color:#666; '
        f'font-size:11px; font-weight:800; padding:6px 20px; border-radius:100px; margin-bottom:20px; '
        f'letter-spacing:0.1em; background:#fafafa;">{tag} EVENT</div>'
        # 제목 및 설명 색상 개선
        f'<h2 style="font-family:\'Black Han Sans\', var(--fh); font-size:clamp(32px, 5vw, 48px); font-weight:900; '
        f'line-height:1.15; letter-spacing:-0.03em; color:#111; margin-bottom:16px;">{title}</h2>'
        f'<p style="font-size:15.5px; line-height:1.85; color:#444; font-weight:500; '
        f'max-width:600px; margin:0 auto">{desc}</p>'
        f'</div>'
        # 이벤트 카드 배경색 및 테두리 개선
        f'<div class="rv d1" style="background:#F4F4F4; padding:40px; border-radius:var(--r,8px); box-shadow:0 12px 40px rgba(0,0,0,.15); border:1px solid #ddd;">'
        f'<div style="display:grid; grid-template-columns:1fr 1.3fr; gap:40px; align-items:center;">'
        f'<div style="text-align:center;">'
        f'{prize_visual}'
        f'{prize_name_html}'
        f'</div>'
        f'<div>{detail_rows}</div>'
        f'</div>'
        f'</div>'
        f'<div class="rv d2">{input_form}</div>'
        f'</div></section>'
    )


def sec_custom(d, cp, T):
    """기타 섹션 — 메인 분기 처리"""
    c = cp.get("custom_section_data", {})
    if not c: return ""
    
    # 안전장치: AI가 event_style을 안 주더라도, 상품명이나 이벤트 표가 있으면 무조건 이벤트 폼으로 렌더링
    is_event = c.get("event_style") or "event_details" in c or "prize_name" in c or "raffle_count" in c
    
    if is_event:
        return _sec_event_promo(d, c, T)

    # 이벤트가 아닌 일반 섹션 (이전의 카드/텍스트 레이아웃)
    tag   = strip_hanja(c.get("tag", "추가 안내"))
    title = strip_hanja(c.get("title", "추가 섹션"))
    items = c.get("items", [])
    desc  = strip_hanja(c.get("desc", ""))

    if items:
        ih = "".join(
            f'<div class="card rv d{min(i+1,3)}">'
            f'<div style="display:flex;align-items:center;gap:12px;margin-bottom:12px">'
            f'<div style="width:40px;height:40px;min-width:40px;border-radius:var(--r,4px);'
            f'background:var(--c1);display:flex;align-items:center;justify-content:center;'
            f'font-size:18px">{it.get("icon","✦")}</div>'
            f'<div style="font-family:var(--fh);font-size:14px;font-weight:700" class="st">'
            f'{strip_hanja(it.get("title",""))}</div></div>'
            f'<p style="font-size:12.5px;line-height:1.9;color:var(--t70)">'
            f'{strip_hanja(it.get("desc",""))}</p>'
            f'</div>'
            for i, it in enumerate(items)
        )
        cols = f"repeat({min(len(items),3)},1fr)"
        body = f'<div style="display:grid;grid-template-columns:{cols};gap:14px" class="rv d1">{ih}</div>'
    else:
        body = f'<div class="rv d1"><p style="font-size:14px;line-height:1.9;color:var(--t70)">{desc}</p></div>'

    return (
        f'<section class="sec" id="custom-section">'
        f'<div style="max-width:1200px;margin:0 auto">'
        f'<div class="rv"><div class="tag-line">{tag}</div>'
        f'<h2 class="sec-h2 st">{title}</h2></div>'
        f'{body}</div></section>'
    )


# ══════════════════════════════════════════════════════
# 추가 고급 섹션들 (ABPS / OVS 시안 수준)
# ══════════════════════════════════════════════════════
def sec_before_after(d, cp, T):
    """수강 전후 비교 — 3가지 다이내믹 레이아웃"""
    t   = strip_hanja(cp.get('baTitle', '공부 방식이 이렇게 달라집니다'))
    sub = strip_hanja(cp.get('baSub', f"{d['purpose_label']} 이후의 변화"))
    befores = cp.get('baBeforeItems', [f"{d['subject']} 지문이 무슨 말인지 몰라 다 읽는다", '시간이 부족해 뒷문제를 찍는다', '시험장에서 실수가 계속 나온다'])
    afters = cp.get('baAfterItems', ['구조가 보여서 필요한 부분만 읽는다', '시간이 남아 검토까지 완료한다', '배운 대로 정확히 풀어낸다'])
    
    v = (sum(ord(c) for c in t) % 3) + 1

    if v == 1:
        # [스타일 1: 세련된 벤토박스형 교차 배열 (Modern Grid)]
        bh_ah_combined = ""
        for i in range(min(len(befores), len(afters))):
            bh_ah_combined += (
                f'<div class="rv d{i+1}" style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px;">'
                f'<div style="background:var(--bg2); border:1px solid var(--bd); padding:24px; border-radius:var(--r,8px); display:flex; align-items:flex-start; gap:12px;">'
                f'<div style="width:24px; height:24px; border-radius:50%; background:rgba(200,50,50,0.1); color:#D32F2F; display:flex; align-items:center; justify-content:center; font-size:12px; font-weight:900; flex-shrink:0;">✕</div>'
                f'<p style="font-size:14.5px; line-height:1.7; color:var(--t70); margin:0;">{strip_hanja(befores[i])}</p>'
                f'</div>'
                f'<div style="background:var(--c1); padding:24px; border-radius:var(--r,8px); display:flex; align-items:flex-start; gap:12px; box-shadow:0 8px 20px rgba(0,0,0,0.1);">'
                f'<div style="width:24px; height:24px; border-radius:50%; background:rgba(255,255,255,0.2); color:#fff; display:flex; align-items:center; justify-content:center; font-size:12px; font-weight:900; flex-shrink:0;">✓</div>'
                f'<p style="font-size:14.5px; line-height:1.7; color:#fff; font-weight:600; margin:0;">{strip_hanja(afters[i])}</p>'
                f'</div></div>'
            )
        return (
            f'<section class="sec" id="before-after">'
            f'<div style="max-width:1000px; margin:0 auto;">'
            f'<div class="rv" style="text-align:center; margin-bottom:56px;">'
            f'<div class="tag-line" style="justify-content:center;">BEFORE & AFTER</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(32px, 4.5vw, 56px); font-weight:900; color:var(--text); margin-bottom:16px;">{t}</h2>'
            f'<p style="font-size:16px; color:var(--t70);">{sub}</p>'
            f'</div>'
            f'<div style="display:flex; justify-content:space-between; padding:0 24px; margin-bottom:16px; font-family:var(--fh); font-weight:900; font-size:14px; color:var(--t45); letter-spacing:0.1em;">'
            f'<span>수강 전의 한계</span><span>수강 후의 변화</span></div>'
            f'<div>{bh_ah_combined}</div>'
            f'</div></section>'
        )

    elif v == 2:
        # [스타일 2: 애플 Mac 비교표 스타일 (Sleek Table)]
        rows = ""
        for i in range(min(len(befores), len(afters))):
            rows += (
                f'<div class="rv d{min(i+1,4)}" style="display:grid; grid-template-columns:1fr 40px 1fr; align-items:center; padding:24px 0; border-bottom:1px solid var(--bd);">'
                f'<div style="text-align:right; font-size:15px; color:var(--t70); padding-right:20px;">{strip_hanja(befores[i])}</div>'
                f'<div style="width:32px; height:32px; border-radius:50%; background:var(--bg3); display:flex; align-items:center; justify-content:center; color:var(--c1); font-weight:900; margin:0 auto;">›</div>'
                f'<div style="font-size:15px; font-weight:700; color:var(--text); padding-left:20px;">{strip_hanja(afters[i])}</div>'
                f'</div>'
            )
        return (
            f'<section class="sec alt" id="before-after">'
            f'<div style="max-width:900px; margin:0 auto; text-align:center;">'
            f'<div class="rv" style="margin-bottom:64px;">'
            f'<div class="tag-line" style="justify-content:center;">놀라운 변화</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(36px, 5vw, 60px); font-weight:900; color:var(--text); margin-bottom:16px;">{t}</h2>'
            f'<p style="font-size:16px; color:var(--t70);">{sub}</p>'
            f'</div>'
            f'<div style="background:var(--bg); border:1px solid var(--bd); border-radius:var(--r,12px); padding:24px 40px; box-shadow:0 8px 30px rgba(0,0,0,0.03);">'
            f'<div style="display:grid; grid-template-columns:1fr 40px 1fr; padding-bottom:16px; border-bottom:2px solid var(--text); font-family:var(--fh); font-weight:900; font-size:18px;">'
            f'<div style="color:var(--t45); text-align:right; padding-right:20px;">BEFORE</div><div></div><div style="color:var(--c1); text-align:left; padding-left:20px;">AFTER</div>'
            f'</div>'
            f'{rows}'
            f'</div></div></section>'
        )

    else:
        # [스타일 3: 기존 다크/라이트 대조형 블록 다듬기]
        bh = "".join(
            f'<div style="display:flex;gap:12px;margin-bottom:20px;align-items:flex-start">'
            f'<div style="color:#FF5252;font-weight:900;font-size:16px;flex-shrink:0">✕</div>'
            f'<p style="font-size:14.5px;line-height:1.75;color:rgba(255,255,255,0.82);'
            f'margin:0;font-weight:500">{strip_hanja(b)}</p></div>'
            for b in befores
        )
        # ✅ after: var(--bg3) 배경이므로 var(--text) 사용
        ah = "".join(
            f'<div style="display:flex;gap:12px;margin-bottom:20px;align-items:flex-start">'
            f'<div style="color:var(--c1);font-weight:900;font-size:16px;flex-shrink:0">✓</div>'
            f'<p style="font-size:14.5px;line-height:1.75;color:var(--text);'
            f'margin:0;font-weight:600;opacity:0.85">{strip_hanja(a)}</p></div>'
            for a in afters
        )
        
        return (
            f'<section class="sec" id="before-after">'
            f'<div style="max-width:1000px;margin:0 auto;">'
            f'<div class="rv" style="text-align:center;margin-bottom:56px;">'
            f'<div class="tag-line" style="justify-content:center;">수강 전과 후</div>'
            f'<h2 style="font-family:var(--fh);font-size:clamp(32px,5vw,56px);'
            f'font-weight:900;color:var(--text);margin-bottom:16px;">{t}</h2>'
            f'<p style="font-size:16px;color:var(--text);opacity:0.65;">{sub}</p>'
            f'</div>'
            f'<div class="rv d1" style="display:grid;grid-template-columns:1fr 48px 1.2fr;'
            f'align-items:stretch;border-radius:var(--r,12px);overflow:hidden;'
            f'box-shadow:0 12px 40px rgba(0,0,0,0.15);">'
            # BEFORE 패널 — 어두운 배경, 흰 글씨
            f'<div style="background:#111111;padding:48px 40px;">'
            f'<div style="font-family:var(--fh);font-size:22px;font-weight:900;'
            f'color:rgba(255,255,255,0.4);margin-bottom:28px;letter-spacing:0.1em">BEFORE</div>'
            f'{bh}</div>'
            # 화살표
            f'<div style="background:var(--c1);display:flex;align-items:center;'
            f'justify-content:center;color:#ffffff;font-size:22px;font-weight:900;">→</div>'
            # AFTER 패널 — 밝은 배경, 어두운 글씨
            f'<div style="background:var(--bg3);padding:48px 40px;">'
            f'<div style="font-family:var(--fh);font-size:22px;font-weight:900;'
            f'color:var(--c1);margin-bottom:28px;letter-spacing:0.1em">AFTER</div>'
            f'{ah}</div>'
            f'</div></div></section>'
        )
        ah = ''.join(f'<div style="display:flex; gap:12px; margin-bottom:20px;"><div style="color:var(--c1); font-weight:900;">✓</div><p style="font-size:14.5px; line-height:1.7; color:var(--text); font-weight:600; margin:0;">{strip_hanja(a)}</p></div>' for a in afters)
        
        return (
            f'<section class="sec" id="before-after">'
            f'<div style="max-width:1000px; margin:0 auto;">'
            f'<div class="rv" style="text-align:center; margin-bottom:56px;">'
            f'<div class="tag-line" style="justify-content:center;">수강 전과 후</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(32px, 5vw, 56px); font-weight:900; color:var(--text); margin-bottom:16px;">{t}</h2>'
            f'<p style="font-size:16px; color:var(--t70);">{sub}</p>'
            f'</div>'
            f'<div class="rv d1" style="display:grid; grid-template-columns:1fr auto 1.2fr; align-items:stretch; border-radius:var(--r,12px); overflow:hidden; box-shadow:0 12px 40px rgba(0,0,0,0.1);">'
            f'<div style="background:#111; padding:48px 40px;">'
            f'<div style="font-family:var(--fh); font-size:24px; font-weight:900; color:#fff; margin-bottom:32px;">BEFORE</div>{bh}</div>'
            f'<div style="background:var(--c1); width:48px; display:flex; align-items:center; justify-content:center; color:#fff; font-size:24px; font-weight:900;">→</div>'
            f'<div style="background:var(--bg3); padding:48px 40px;">'
            f'<div style="font-family:var(--fh); font-size:24px; font-weight:900; color:var(--c1); margin-bottom:32px;">AFTER</div>{ah}</div>'
            f'</div></div></section>'
        )


def sec_grade_stats(d, cp, T):
    """학습 변화 흐름 — 수강 전~수능 당일까지의 4단계 여정 시각화"""
    t   = strip_hanja(cp.get("gradeTitle", f"{d['purpose_label']}으로 달라지는 것들"))
    sub = strip_hanja(cp.get("gradeSub",   f"{d['subject']} 공부의 방식이 이렇게 바뀝니다"))

    # ✅ 금지된 타 커리큘럼명 필터
    _plabel = st.session_state.get("purpose_label", "")
    _BANNED_NAMES = ["인셉션", "O.V.S", "OVS", "파노라마", "뉴런", "R'gorithm",
                     "Starting Block", "KICE Anatomy", "세젤쉬", "All Of KICE",
                     "VIC-FLIX", "KISS Logic", "KISSAVE", "KISSCHEMA"]
    def _clean_card_text(text: str) -> str:
        for bn in _BANNED_NAMES:
            if bn.lower() not in _plabel.lower():
                text = text.replace(bn, _plabel if _plabel else "")
        return text

    reasons = cp.get("whyReasons", [])
    cards   = []
    for r in reasons[:3]:
        if isinstance(r, (list, tuple)) and len(r) >= 3:
            cards.append((
                str(r[0]),
                _clean_card_text(str(r[1])),
                _clean_card_text(str(r[2]))
            ))
    if not cards:
        cards = [
            ("🎯", "출제 원리 파악",  "감이 아닌 원리로 접근하면 어떤 유형도 흔들리지 않습니다"),
            ("⚡", "실전 속도 향상",  "훈련된 눈으로 지문을 읽으면 시간이 남기 시작합니다"),
            ("📊", "기출 완전 분석",  "최근 기출의 패턴을 꿰뚫으면 다음 수능이 보입니다"),
        ]

    STAGES = [
        ("수강 전",    f"{d['subject']} 공부, 어디서부터 해야 할지 막막하다",       False),
        ("1~2주차",   "개념의 틀이 잡히고 지문 구조가 보이기 시작한다",              False),
        ("3~4주차",   "기출 패턴이 눈에 익고 답이 보이는 경험을 한다",             False),
        ("수능 당일",  f"배운 대로 정확히 풀어내는 자신감으로 시험장에 들어간다",    True),
    ]

    flow_html = ""
    for i, (stage, desc, is_final) in enumerate(STAGES):
        # ✅ Python 변수로 미리 색상 결정 (f-string 안에 if 금지)
        card_bg     = "var(--c1)"    if is_final else "var(--bg3)"
        card_border = "var(--c1)"    if is_final else "var(--bd)"
        stage_col   = "rgba(255,255,255,0.6)" if is_final else "var(--c1)"
        desc_col    = "rgba(255,255,255,0.92)" if is_final else "var(--text)"
        desc_weight = "700"          if is_final else "500"
        desc_opacity= "1"            if is_final else "0.72"
        arrow_html  = (
            f'<div style="position:absolute;top:50%;right:-13px;'
            f'transform:translateY(-50%);font-size:18px;'
            f'color:var(--c1);z-index:2;font-weight:900">›</div>'
            if i < 3 else ''
        )
        flow_html += (
            f'<div class="rv d{min(i+1,4)}" '
            f'style="flex:1;min-width:150px;position:relative">'
            f'<div style="padding:24px 18px;height:100%;'
            f'background:{card_bg};'
            f'border-radius:var(--r,4px);'
            f'border:2px solid {card_border}">'
            f'<div style="font-size:9px;font-weight:800;letter-spacing:.14em;'
            f'text-transform:uppercase;color:{stage_col};margin-bottom:10px">'
            f'{stage}</div>'
            f'<p style="font-size:13px;line-height:1.75;margin:0;'
            f'font-weight:{desc_weight};'
            f'color:{desc_col};opacity:{desc_opacity}">{desc}</p>'
            f'</div>'
            + arrow_html
            + f'</div>'
        )

    card_html = "".join(
        f'<div class="card rv d{min(i+1,3)}" style="padding:28px">'
        f'<div style="font-size:36px;margin-bottom:14px">{ic}</div>'
        f'<div style="font-size:15px;font-weight:800;color:var(--text);margin-bottom:8px">'
        f'{strip_hanja(tt)}</div>'
        f'<p style="font-size:13px;line-height:1.85;color:var(--t70);margin:0">'
        f'{strip_hanja(dc)}</p>'
        f'</div>'
        for i, (ic, tt, dc) in enumerate(cards)
    )

    return (
        f'<section class="sec alt" id="grade-stats">'
        f'<div style="max-width:1100px;margin:0 auto">'
        f'<div class="rv" style="text-align:center;margin-bottom:40px">'
        f'<div class="tag-line" style="justify-content:center">학습 변화</div>'
        f'<h2 class="sec-h2 st" style="text-align:center">{t}</h2>'
        f'<p class="sec-sub" style="text-align:center;margin:0 auto">{sub}</p>'
        f'</div>'
        # 변화 흐름 타임라인
        f'<div class="rv d1" style="display:flex;gap:24px;align-items:stretch;'
        f'flex-wrap:wrap;margin-bottom:40px">{flow_html}</div>'
        # 핵심 카드
        f'<div style="display:grid;grid-template-columns:repeat({min(len(cards),3)},1fr);'
        f'gap:14px" class="rv d2">{card_html}</div>'
        f'</div></section>'
    )


def sec_method(d, cp, T):
    """시그니처 학습법 시각화 — ABPS 'Apply to text' 스타일"""
    t    = strip_hanja(cp.get("methodTitle", f"{d['purpose_label']} 학습법"))
    sub  = strip_hanja(cp.get("methodSub",   "이 방식으로 접근하면 지문이 완전히 달리 보입니다"))
    methods_raw = cp.get("methodSteps",[])
    ip = st.session_state.get("inst_profile") or {}
    plabel = st.session_state.get("purpose_label", "")
    
    # ✅ 핵심 수정: 현재 브랜드명과 일치하는 메서드만 사용
    all_methods = [strip_hanja(m) for m in (ip.get("signatureMethods") or []) if m and m not in ("없음","")]
    plabel_lower = plabel.replace(" ", "").lower()
    sig = [m for m in all_methods if m.replace(" ","").lower() in plabel_lower or plabel_lower in m.replace(" ","").lower()]
    # 일치하는 메서드가 없으면 빈 리스트 (다른 커리큘럼명 사용 금지)
    
    if not methods_raw:
        methods_raw = [
            {"step": s, "label": f"{i+1}단계", "desc": f"{s} 방식으로 {d['subject']} 지문에 접근합니다."}
            for i, s in enumerate(sig[:4])
        ] if sig else [
            {"step":"STEP 01","label":"파악","desc":f"{d['subject']} 구조를 파악합니다."},
            {"step":"STEP 02","label":"분석","desc":"핵심 논리를 분석합니다."},
            {"step":"STEP 03","label":"적용","desc":"실전 문제에 즉시 적용합니다."},
        ]
    steps_html = ""
    for i, m in enumerate(methods_raw):
        s  = strip_hanja(str(m.get("step",  f"STEP {i+1:02d}")))
        lb = strip_hanja(str(m.get("label", f"{i+1}단계")))
        dc = strip_hanja(str(m.get("desc",  "")))
        steps_html += (
            f'<div class="rv d{min(i+1,4)}" style="display:flex;gap:0;align-items:stretch;margin-bottom:10px">'
            # 좌: 스텝 번호 블록
            f'<div style="min-width:90px;background:var(--c1);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:18px 12px;border-radius:var(--r,4px) 0 0 var(--r,4px)">'
            f'<div style="font-family:var(--fh);font-size:11px;font-weight:900;color:rgba(255,255,255,.6);letter-spacing:.1em">{s}</div>'
            f'<div style="font-family:var(--fh);font-size:17px;font-weight:900;color:#fff;margin-top:2px">{lb}</div>'
            f'</div>'
            # 우: 설명
            f'<div style="flex:1;background:var(--bg3);padding:18px 24px;border-radius:0 var(--r,4px) var(--r,4px) 0;border:1px solid var(--bd);border-left:none;display:flex;align-items:center">'
            f'<p style="font-size:14px;line-height:1.8;color:var(--text);margin:0;font-weight:500">{dc}</p>'
            f'</div></div>'
        )
    return (
        f'<section class="sec alt" id="method">'
        f'<div style="display:grid;grid-template-columns:1fr 1.4fr;gap:72px;align-items:center;max-width:1200px;margin:0 auto">'
        f'<div class="rv" style="position:sticky;top:60px">'
        f'<div class="tag-line">학습법</div>'
        f'<h2 class="sec-h2 st">{t}</h2>'
        f'<p class="sec-sub">{sub}</p>'
        f'<div style="margin-top:24px;padding:20px 24px;border:1.5px solid var(--c1);border-radius:var(--r,4px)">'
        f'<div style="font-size:10px;font-weight:800;letter-spacing:.14em;color:var(--c1);text-transform:uppercase;margin-bottom:8px">핵심 공식</div>'
        f'<div style="font-family:var(--fh);font-size:clamp(18px,2vw,24px);font-weight:900;color:var(--text)">'
        + (" → ".join(sig[:3]) if sig else f"{d['subject']} 완성 공식")
        + f'</div></div></div>'
        f'<div class="rv d1">{steps_html}</div>'
        f'</div></section>'
    )


def sec_package(d, cp, T):
    """구매 패키지 섹션 — 세련된 다단 그리드(Bento Box) 스타일"""
    t    = strip_hanja(cp.get("pkgTitle",   f"{d['purpose_label']} 구성 안내"))
    sub  = strip_hanja(cp.get("pkgSub",     "지금 신청하면 아래 구성이 모두 포함됩니다"))
    pkgs = cp.get("packages",[
        {"icon":"📗","name":"본교재 (KEY STEP)","desc":"최신 기출 트렌드가 완벽히 반영된 메인 교재","badge":"필수"},
        {"icon":"📝","name":"워크북 (복습용)","desc":"수업 내용을 체화하고 약점을 보완하는 복습 과제장","badge":"포함"},
        {"icon":"🎯","name":"실전 하프 모의고사","desc":"매주 실전 감각을 극대화하는 미니 모의고사 3회분","badge":"포함"},
        {"icon":"💬","name":"1:1 밀착 Q&A","desc":"연구진이 직접 답변하는 프라이빗 질문 게시판","badge":"특전"},
    ])
    
    # 🌟 레이아웃을 2단 그리드 카드 형태로 고급스럽게 변경
    ph = "".join(
        f'<div class="card rv d{min(i+1,4)}" style="display:flex; flex-direction:column; justify-content:space-between; padding:32px; background:{"var(--bg)" if i%2!=0 else "var(--bg3)"}; border:1px solid var(--bd); border-radius:var(--r, 8px); height:100%; transition:transform 0.3s, box-shadow 0.3s;">'
        f'<div>'
        f'<div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:24px;">'
        f'<div style="font-size:42px; line-height:1; filter:drop-shadow(0 4px 6px rgba(0,0,0,0.1));">{p.get("icon","📦") if isinstance(p,dict) else "📦"}</div>'
        + (lambda _b: f'<span style="font-size:11px; font-weight:800; background:{"var(--c1)" if _b=="필수" else "transparent"}; color:{"#fff" if _b=="필수" else "var(--t70)"}; padding:6px 14px; border-radius:var(--r-btn,100px); border:1.5px solid {"var(--c1)" if _b=="필수" else "var(--bd)"}; letter-spacing:0.05em;">{_b}</span>')(strip_hanja(str(p.get("badge","포함") if isinstance(p,dict) else "포함"))) +
        f'</div>'
        f'<h3 style="font-family:var(--fh); font-size:20px; font-weight:900; color:var(--text); margin-bottom:12px; letter-spacing:-0.02em;">{strip_hanja(str(p.get("name","") if isinstance(p,dict) else p))}</h3>'
        f'<p style="font-size:14px; line-height:1.75; color:var(--t70); margin:0; word-break:keep-all;">{strip_hanja(str(p.get("desc","") if isinstance(p,dict) else ""))}</p>'
        f'</div>'
        f'</div>'
        for i, p in enumerate(pkgs)
    )
    
    return (
        f'<section class="sec alt" id="package">'
        f'<div style="max-width:1100px; margin:0 auto;">'
        f'<div class="rv" style="text-align:center; margin-bottom:56px;">'
        f'<div class="tag-line" style="justify-content:center">패키지 구성</div>'
        f'<h2 class="sec-h2 st" style="text-align:center">{t}</h2>'
        f'<p class="sec-sub" style="text-align:center; margin:0 auto">{sub}</p>'
        f'</div>'
        f'<div class="rv d1" style="display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:20px;">{ph}</div>'
        f'</div></section>'
    )

# ═══════════════════════════════════════════════════════
# 강좌 소개 섹션 렌더러
# ═══════════════════════════════════════════════════════
def sec_course_intro(d, cp, T):
    """강좌 소개 섹션 — 3가지 다이내믹 레이아웃 (벤토박스 / 에디토리얼 / 스플릿)"""
    c = cp.get("course_copy") or st.session_state.get("course_copy") or {}
    if not c:
        return ""   # [v8] 강좌 정보가 없으면 섹션 자체를 숨김

    title   = strip_hanja(c.get("courseTitle", "강좌 소개"))
    sub     = strip_hanja(c.get("courseSub", ""))
    desc    = strip_hanja(c.get("courseDesc", ""))
    points  = c.get("coursePoints", [])
    dur     = strip_hanja(c.get("courseDuration", ""))
    level   = strip_hanja(c.get("courseLevel", ""))
    tags    = [strip_hanja(t) for t in c.get("courseTag", [])]

    v = (sum(ord(c) for c in str(title or "") + str(sub or "")) % 3) + 1
    
    # 메타 뱃지 & 태그 조립
    meta = ""
    if dur: meta += f'<span style="display:inline-flex;align-items:center;gap:6px;background:var(--bg3);padding:6px 16px;border-radius:var(--r-btn,100px);font-size:11px;font-weight:700;color:var(--text);border:1px solid var(--bd);margin-right:8px">⏱ {dur}</span>'
    if level: meta += f'<span style="display:inline-flex;align-items:center;gap:6px;background:var(--c1);padding:6px 16px;border-radius:var(--r-btn,100px);font-size:11px;font-weight:700;color:#fff;margin-right:8px">🎯 {level}</span>'
    tag_html = "".join(f'<span style="font-size:11px;font-weight:800;padding:6px 14px;border:1.5px solid var(--bd);border-radius:var(--r-btn,100px);color:var(--t70);margin-right:6px;margin-bottom:6px;display:inline-block">#{tg}</span>' for tg in tags[:4])

    if v == 1:
        # [스타일 1: 비대칭 벤토박스 (Bento Box) 레이아웃]
        ph = ""
        for i, pt in enumerate(points[:3]):
            if not isinstance(pt, dict): continue
            ph += (
                f'<div class="card rv d{i+2}" style="padding:32px; background:{"var(--bg3)" if i%2==0 else "var(--bg)"}; border-radius:var(--r, 8px); border:1px solid var(--bd);">'
                f'<div style="font-size:36px; margin-bottom:16px;">{pt.get("icon","✦")}</div>'
                f'<h4 style="font-family:var(--fh); font-size:18px; font-weight:800; color:var(--text); margin-bottom:12px;">{strip_hanja(pt.get("title",""))}</h4>'
                f'<p style="font-size:13.5px; line-height:1.8; color:var(--t70); margin:0;">{strip_hanja(pt.get("desc",""))}</p>'
                f'</div>'
            )
        
        return (
            f'<section class="sec alt" id="course-intro">'
            f'<div style="max-width:1100px; margin:0 auto">'
            f'<div class="rv d1" style="display:grid; grid-template-columns:1.2fr 1fr; gap:40px; align-items:center; margin-bottom:40px;">'
            f'<div><div class="tag-line">COURSE INFO</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(36px, 5vw, 64px); font-weight:900; color:var(--text); letter-spacing:-0.03em; margin-bottom:16px; line-height:1.1;">{title}</h2>'
            f'<p style="font-size:16px; color:var(--t70); margin-bottom:24px; font-weight:500;">{sub}</p>'
            f'<div style="display:flex; flex-wrap:wrap; margin-bottom:16px;">{meta}</div>'
            f'<div style="display:flex; flex-wrap:wrap;">{tag_html}</div></div>'
            f'<div style="background:var(--c1); padding:40px; border-radius:var(--r, 8px); color:var(--bg);">'
            f'<div style="font-size:40px; margin-bottom:20px; opacity:0.8;">"</div>'
            f'<p style="font-size:16px; line-height:1.9; font-weight:600; margin:0;">{desc}</p>'
            f'</div></div>'
            f'<div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:16px;">{ph}</div>'
            f'</div></section>'
        )

    elif v == 2:
        # [스타일 2: 에디토리얼 프리미엄 (중앙 정렬 + 거대 타이포그래피)]
        ph = ""
        for i, pt in enumerate(points[:3]):
            if not isinstance(pt, dict): continue
            ph += (
                f'<div class="rv d{i+2}" style="text-align:center; padding:24px 16px;">'
                f'<div style="width:64px; height:64px; background:var(--bg3); border-radius:50%; display:flex; align-items:center; justify-content:center; margin:0 auto 20px; font-size:28px; border:1px solid var(--bd);">{pt.get("icon","✦")}</div>'
                f'<h4 style="font-family:var(--fh); font-size:18px; font-weight:900; color:var(--text); margin-bottom:12px;">{strip_hanja(pt.get("title",""))}</h4>'
                f'<p style="font-size:14px; line-height:1.8; color:var(--t70); margin:0;">{strip_hanja(pt.get("desc",""))}</p>'
                f'</div>'
            )
        
        return (
            f'<section class="sec" id="course-intro">'
            f'<div style="max-width:900px; margin:0 auto; text-align:center;">'
            f'<div class="rv d1">'
            f'<div class="tag-line" style="justify-content:center;">강좌 핵심 소개</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(40px, 6vw, 72px); font-weight:900; color:var(--text); letter-spacing:-0.04em; margin-bottom:24px; line-height:1.1;">{title}</h2>'
            f'<div style="display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-bottom:40px;">{meta}</div>'
            f'<p style="font-size:18px; line-height:1.9; color:var(--t70); margin-bottom:60px; max-width:700px; margin-left:auto; margin-right:auto;">{desc}</p>'
            f'</div>'
            f'<div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:12px; border-top:1px solid var(--bd); padding-top:40px;">{ph}</div>'
            f'</div></section>'
        )

    else:
        # [스타일 3: 스플릿 스크롤 (Sticky Left, Scroll Right)]
        ph = ""
        for i, pt in enumerate(points):
            if not isinstance(pt, dict): continue
            ph += (
                f'<div class="rv d{min(i+1,4)}" style="display:flex; gap:24px; padding:32px; background:var(--bg); border:1px solid var(--bd); border-radius:var(--r, 8px); margin-bottom:16px; box-shadow:0 4px 20px rgba(0,0,0,0.03);">'
                f'<div style="font-size:48px; flex-shrink:0; filter:drop-shadow(0 4px 6px rgba(0,0,0,0.1));">{pt.get("icon","✦")}</div>'
                f'<div><h4 style="font-family:var(--fh); font-size:19px; font-weight:800; color:var(--text); margin-bottom:8px;">{strip_hanja(pt.get("title",""))}</h4>'
                f'<p style="font-size:14px; line-height:1.8; color:var(--t70); margin:0;">{strip_hanja(pt.get("desc",""))}</p></div>'
                f'</div>'
            )
        
        return (
            f'<section class="sec alt" id="course-intro">'
            f'<div style="display:grid; grid-template-columns:1fr 1.3fr; gap:60px; align-items:start; max-width:1200px; margin:0 auto;">'
            f'<div class="rv d1" style="position:sticky; top:100px;">'
            f'<div class="tag-line">COURSE OVERVIEW</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(32px, 4vw, 56px); font-weight:900; color:var(--text); letter-spacing:-0.03em; margin-bottom:16px; line-height:1.15;">{title}</h2>'
            f'<p style="font-size:16px; color:var(--t70); margin-bottom:32px; font-weight:600;">{sub}</p>'
            f'<p style="font-size:14px; line-height:1.9; color:var(--t45); margin-bottom:32px;">{desc}</p>'
            f'<div style="display:flex; flex-wrap:wrap; gap:8px; margin-bottom:24px;">{meta}</div>'
            f'<div style="display:flex; flex-wrap:wrap;">{tag_html}</div>'
            f'</div>'
            f'<div>{ph}</div>'
            f'</div></section>'
        )


# ═══════════════════════════════════════════════════════
# 교재 소개·판매 섹션 렌더러
# ═══════════════════════════════════════════════════════
def sec_textbook_sale(d, cp, T):
    """교재 소개·판매 섹션 — 3가지 다이내믹 프리미엄 레이아웃"""
    c = cp.get("textbook_copy") or st.session_state.get("textbook_copy") or {}
    if not c:
        return ""   # [v8] 교재 정보가 없으면 섹션 자체를 숨김

    title    = strip_hanja(c.get("tbTitle", "교재 소개"))
    sub      = strip_hanja(c.get("tbSub", ""))
    desc     = strip_hanja(c.get("tbDesc", ""))
    books    = c.get("tbBooks", [])
    features = c.get("tbFeatures", [])
    buy_title = strip_hanja(c.get("tbBuyTitle", "지금 바로 구매하기"))
    buy_desc  = strip_hanja(c.get("tbBuyDesc", ""))

    BADGE_COLORS = {
        "필수": ("var(--c1)", "var(--bg)"),
        "추천": ("var(--bg3)", "var(--c1)"),
        "심화": ("var(--bg2)", "var(--t70)"),
    }
    BOOK_EMOJIS = ["📗","📘","📙","📕","📓","📔"]

    text_hash = sum(ord(ch) for ch in title + sub)
    v = (text_hash % 3) + 1

    if v == 1:
        # [스타일 1: 다크 모드 팝아웃 (강렬한 대비)]
        book_html = ""
        for i, bk in enumerate(books[:4]):
            if not isinstance(bk, dict): continue
            bg_c, tx_c = BADGE_COLORS.get(strip_hanja(bk.get("badge","필수")), ("var(--c1)", "var(--bg)"))
            book_html += (
                f'<div class="rv d{i+2}" style="background:#111; border:1px solid #333; border-radius:var(--r,8px); padding:32px; text-align:center; position:relative; overflow:hidden;">'
                f'<div style="position:absolute; top:-20px; left:-20px; font-size:120px; opacity:0.05; filter:grayscale(100%);">{BOOK_EMOJIS[i % len(BOOK_EMOJIS)]}</div>'
                f'<div style="font-size:48px; margin-bottom:20px; position:relative; z-index:1; filter:drop-shadow(0 10px 15px rgba(0,0,0,0.5));">{BOOK_EMOJIS[i % len(BOOK_EMOJIS)]}</div>'
                f'<span style="display:inline-block; font-size:10px; font-weight:800; background:{bg_c}; color:{tx_c}; padding:4px 12px; border-radius:100px; margin-bottom:12px; position:relative; z-index:1;">{strip_hanja(bk.get("badge","필수"))}</span>'
                f'<h4 style="font-family:var(--fh); font-size:18px; font-weight:900; color:#fff; margin-bottom:12px; position:relative; z-index:1;">{strip_hanja(bk.get("name",""))}</h4>'
                f'<p style="font-size:13px; line-height:1.7; color:#aaa; margin:0; position:relative; z-index:1;">{strip_hanja(bk.get("desc",""))}</p>'
                f'</div>'
            )
        
        feat_html = "".join(f'<span style="display:inline-flex; align-items:center; gap:8px; background:rgba(255,255,255,0.1); padding:8px 20px; border-radius:100px; font-size:13px; font-weight:600; color:#eee; border:1px solid rgba(255,255,255,0.2);"><span style="font-size:16px;">{ft.get("icon","✦")}</span>{strip_hanja(ft.get("feature",""))}</span>' for ft in features if isinstance(ft, dict))

        return (
            f'<section class="sec" id="textbook-sale" style="background:#050505; color:#fff;">'
            f'<div style="max-width:1100px; margin:0 auto;">'
            f'<div class="rv d1" style="text-align:center; margin-bottom:56px;">'
            f'<div class="tag-line" style="color:var(--c1); justify-content:center;">TEXTBOOK & MATERIALS</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(32px, 5vw, 56px); font-weight:900; color:#fff; margin-bottom:16px; letter-spacing:-0.03em;">{title}</h2>'
            f'<p style="font-size:16px; color:#888; max-width:600px; margin:0 auto;">{desc}</p>'
            f'</div>'
            f'<div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:16px; margin-bottom:48px;">{book_html}</div>'
            f'<div class="rv d3" style="display:flex; flex-wrap:wrap; justify-content:center; gap:12px; margin-bottom:56px;">{feat_html}</div>'
            f'<div class="rv d4" style="text-align:center; padding:48px; background:linear-gradient(135deg, #111, #0a0a0a); border-radius:var(--r, 8px); border:1px solid #222;">'
            f'<h3 style="font-family:var(--fh); font-size:24px; font-weight:900; color:#fff; margin-bottom:12px;">{buy_title}</h3>'
            f'<p style="font-size:14px; color:#888; margin-bottom:24px;">{buy_desc}</p>'
            f'<a class="btn-p" href="#cta" style="font-size:15px; padding:16px 48px; box-shadow:0 10px 30px rgba(0,0,0,0.5);">교재 패키지 구매하기 →</a>'
            f'</div>'
            f'</div></section>'
        )

    elif v == 2:
        # [스타일 2: 카탈로그형 좌우 스플릿 (Editorial Catalog)]
        book_html = ""
        for i, bk in enumerate(books):
            if not isinstance(bk, dict): continue
            bg_c, tx_c = BADGE_COLORS.get(strip_hanja(bk.get("badge","필수")), ("var(--bg3)", "var(--c1)"))
            book_html += (
                f'<div class="rv d{min(i+1,4)}" style="display:flex; gap:20px; align-items:center; padding:24px 0; border-bottom:1px solid var(--bd);">'
                f'<div style="font-size:48px; filter:drop-shadow(0 8px 12px rgba(0,0,0,0.1));">{BOOK_EMOJIS[i % len(BOOK_EMOJIS)]}</div>'
                f'<div style="flex:1;">'
                f'<div style="display:flex; align-items:center; gap:12px; margin-bottom:6px;">'
                f'<h4 style="font-family:var(--fh); font-size:18px; font-weight:900; color:var(--text); margin:0;">{strip_hanja(bk.get("name",""))}</h4>'
                f'<span style="font-size:10px; font-weight:800; background:{bg_c}; color:{tx_c}; padding:4px 10px; border-radius:4px;">{strip_hanja(bk.get("badge","필수"))}</span>'
                f'</div>'
                f'<p style="font-size:13.5px; line-height:1.7; color:var(--t70); margin:0;">{strip_hanja(bk.get("desc",""))}</p>'
                f'</div></div>'
            )
        
        feat_html = "".join(f'<div style="display:flex; align-items:center; gap:12px; margin-bottom:16px;"><div style="width:32px; height:32px; background:var(--bg3); border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:16px;">{ft.get("icon","✦")}</div><span style="font-size:14.5px; font-weight:600; color:var(--text);">{strip_hanja(ft.get("feature",""))}</span></div>' for ft in features if isinstance(ft, dict))

        return (
            f'<section class="sec" id="textbook-sale">'
            f'<div style="display:grid; grid-template-columns:1fr 1.2fr; gap:60px; max-width:1100px; margin:0 auto;">'
            f'<div class="rv d1" style="padding-right:20px;">'
            f'<div class="tag-line">교재 안내</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(32px, 4vw, 56px); font-weight:900; color:var(--text); margin-bottom:20px; line-height:1.2;">{title}</h2>'
            f'<p style="font-size:15px; line-height:1.9; color:var(--t70); margin-bottom:40px;">{desc}</p>'
            f'<div style="padding:28px; background:var(--bg2); border-radius:var(--r,8px); margin-bottom:40px;">'
            f'<div style="font-size:11px; font-weight:800; color:var(--c1); margin-bottom:20px; letter-spacing:0.1em;">KEY FEATURES</div>'
            f'{feat_html}</div>'
            f'<div style="padding-top:32px; border-top:2px solid var(--text);">'
            f'<h3 style="font-family:var(--fh); font-size:22px; font-weight:900; color:var(--text); margin-bottom:8px;">{buy_title}</h3>'
            f'<p style="font-size:13px; color:var(--t70); margin-bottom:24px;">{buy_desc}</p>'
            f'<a class="btn-p" href="#cta" style="width:100%; justify-content:center; padding:18px;">교재 신청하기</a>'
            f'</div></div>'
            f'<div class="rv d2" style="background:var(--bg3); padding:40px; border-radius:var(--r,8px); border:1px solid var(--bd);">{book_html}</div>'
            f'</div></section>'
        )

    else:
        # [스타일 3: 가로 스크롤 카드형 (심플 & 모던)]
        book_html = ""
        for i, bk in enumerate(books):
            if not isinstance(bk, dict): continue
            bg_c, tx_c = BADGE_COLORS.get(strip_hanja(bk.get("badge","필수")), ("var(--bg3)", "var(--text)"))
            book_html += (
                f'<div class="rv d{min(i+1,4)}" style="min-width:280px; flex:1; background:var(--bg); border:1px solid var(--bd); border-radius:var(--r,8px); padding:32px 24px; text-align:center; box-shadow:0 8px 24px rgba(0,0,0,0.04);">'
                f'<div style="display:inline-flex; align-items:center; justify-content:center; width:80px; height:80px; background:var(--bg3); border-radius:50%; margin-bottom:24px; font-size:40px;">{BOOK_EMOJIS[i % len(BOOK_EMOJIS)]}</div>'
                f'<div style="margin-bottom:16px;"><span style="font-size:10px; font-weight:800; background:{bg_c}; color:{tx_c}; padding:4px 12px; border-radius:100px; border:1px solid var(--bd);">{strip_hanja(bk.get("badge","필수"))}</span></div>'
                f'<h4 style="font-family:var(--fh); font-size:18px; font-weight:800; color:var(--text); margin-bottom:12px;">{strip_hanja(bk.get("name",""))}</h4>'
                f'<p style="font-size:13px; line-height:1.7; color:var(--t70); margin:0;">{strip_hanja(bk.get("desc",""))}</p>'
                f'</div>'
            )

        feat_html = "".join(f'<div style="display:flex; flex-direction:column; align-items:center; text-align:center; padding:24px;"><div style="font-size:32px; margin-bottom:12px;">{ft.get("icon","✦")}</div><div style="font-size:14px; font-weight:700; color:var(--text);">{strip_hanja(ft.get("feature",""))}</div></div>' for ft in features if isinstance(ft, dict))

        return (
            f'<section class="sec alt" id="textbook-sale">'
            f'<div style="max-width:1200px; margin:0 auto;">'
            f'<div class="rv d1" style="text-align:center; margin-bottom:48px;">'
            f'<div class="tag-line" style="justify-content:center;">교재 구성</div>'
            f'<h2 style="font-family:var(--fh); font-size:clamp(32px, 5vw, 56px); font-weight:900; color:var(--text); margin-bottom:16px; letter-spacing:-0.03em;">{title}</h2>'
            f'<p style="font-size:16px; color:var(--t70); margin-bottom:48px;">{sub}</p>'
            f'</div>'
            f'<div style="display:flex; gap:16px; overflow-x:auto; padding-bottom:24px; scrollbar-width:none; -ms-overflow-style:none;">{book_html}</div>'
            f'<div class="rv d3" style="display:grid; grid-template-columns:repeat(3, 1fr); gap:16px; background:var(--bg); border:1px solid var(--bd); border-radius:var(--r,8px); margin-top:32px; margin-bottom:48px;">{feat_html}</div>'
            f'<div class="rv d4" style="text-align:center; padding:40px; background:var(--bg3); border-radius:var(--r,8px);">'
            f'<h3 style="font-family:var(--fh); font-size:22px; font-weight:900; color:var(--text); margin-bottom:12px;">{buy_title}</h3>'
            f'<p style="font-size:14px; color:var(--t70); margin-bottom:24px;">{buy_desc}</p>'
            f'<a class="btn-p" href="#cta" style="font-size:15px; padding:16px 40px;">지금 신청하기 →</a>'
            f'</div>'
            f'</div></section>'
        )


# ═══════════════════════════════════════════════════════
# 강사 철학 섹션 렌더러 (보너스)
# ═══════════════════════════════════════════════════════
def sec_instructor_philosophy(d, cp, T):
    """강사 철학 — 서사형 풀와이드 섹션"""
    ip = st.session_state.get("inst_profile") or {}
    plabel = st.session_state.get("purpose_label", "")
    name   = d.get("name","")

    # ── 브랜드명과 무관한 시그니처 메서드 차단 ──
    raw_methods = [m for m in (ip.get("signatureMethods") or []) if m and m != "없음"]
    if plabel and raw_methods:
        plabel_clean = plabel.replace(" ", "").lower()
        method_match = any(
            m.replace(" ", "").lower() in plabel_clean or
            plabel_clean in m.replace(" ", "").lower()
            for m in raw_methods
        )
        if not method_match:
            # 브랜드명과 무관 → 슬로건/설명도 차단
            ip = {}  # 빈 dict로 덮어씌워 모든 누수 차단

    slogan = strip_hanja(ip.get("slogan",""))
    desc   = strip_hanja(ip.get("desc",""))
    style  = strip_hanja(ip.get("teachingStyle",""))
    methods = [strip_hanja(m) for m in (ip.get("signatureMethods") or []) if m and m != "없음"]

    if not slogan and not desc:
        return ""

    ptype = st.session_state.get("purpose_type", "신규 커리큘럼")
    purpose_label = st.session_state.get("purpose_label", "")
    if ptype == "신규 커리큘럼" and purpose_label:
        # 신규 커리큘럼이면 강의 브랜드명(강좌명)을 핵심 공식으로 사용
        method_flow = purpose_label
    elif methods:
        # ✅ 현재 브랜드명과 일치하는 메서드만 사용
        plabel_clean = plabel.replace(" ", "").lower()
        matched = [m for m in methods if m.replace(" ","").lower() in plabel_clean or plabel_clean in m.replace(" ","").lower()]
        method_flow = " → ".join(matched[:3]) if matched else plabel
    else:
        method_flow = f"{d['subject']} 완성"
        
    return (
        f'<section class="sec" id="instructor-philosophy" '
        f'style="background:var(--bg);overflow:hidden;position:relative">'
        # 배경 데코
        f'<div style="position:absolute;top:-100px;right:-100px;width:500px;height:500px;'
        f'border-radius:50%;background:var(--c1);opacity:.03;pointer-events:none"></div>'
        f'<div style="max-width:900px;margin:0 auto;position:relative;z-index:1">'
        # 큰 따옴표 + 슬로건
        f'<div class="rv" style="text-align:center;margin-bottom:48px">'
        f'<div style="font-size:80px;line-height:1;color:var(--c1);opacity:.2;'
        f'font-family:var(--fh);margin-bottom:-20px">"</div>'
        f'<p style="font-size:clamp(20px,3vw,32px);font-weight:800;line-height:1.5;'
        f'color:var(--text);font-style:italic;margin-bottom:20px">{slogan}</p>'
        f'<div style="display:flex;align-items:center;justify-content:center;gap:10px">'
        f'<div style="width:40px;height:2px;background:var(--c1)"></div>'
        f'<span style="font-size:12px;font-weight:700;color:var(--c1);'
        f'letter-spacing:.12em">{name} 선생님</span>'
        f'<div style="width:40px;height:2px;background:var(--c1)"></div>'
        f'</div></div>'
        # 철학 상세
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px" class="rv d1">'
        f'<div style="padding:28px;border:1px solid var(--bd);border-radius:var(--r,4px)'
        f';border-left:4px solid var(--c1)">'
        f'<div style="font-size:10px;font-weight:800;color:var(--c1);'
        f'letter-spacing:.14em;text-transform:uppercase;margin-bottom:12px">강의 철학</div>'
        f'<p style="font-size:14px;line-height:1.9;color:var(--t70)">{desc}</p>'
        f'</div>'
        f'<div style="padding:28px;border:1px solid var(--bd);border-radius:var(--r,4px)">'
        f'<div style="font-size:10px;font-weight:800;color:var(--c1);'
        f'letter-spacing:.14em;text-transform:uppercase;margin-bottom:12px">학습 방법론</div>'
        f'<p style="font-size:14px;line-height:1.9;color:var(--t70)">{style}</p>'
        f'<div style="margin-top:16px;padding:12px 16px;background:var(--bg3);'
        f'border-radius:var(--r,4px)">'
        f'<div style="font-size:11px;font-weight:800;color:var(--c1);margin-bottom:6px">핵심 공식</div>'
        f'<div style="font-family:var(--fh);font-size:15px;font-weight:900;'
        f'color:var(--text)">{method_flow}</div>'
        f'</div></div>'
        f'</div>'
        f'</div></section>'
    )

# ══════════════════════════════════════════════════════
# HTML 빌더 [v8]
#  - 사선 구분선·고정 내비·다크모드 토글·'📸 저장' 버튼 제거(다운로드한 HTML에도 박혀 있었음)
#  - 파티클·글리치 같은 효과는 사이드바 '배경 효과' 체크 시에만
#  - 한글 폰트 Pretendard 통일, 테마 폰트는 워드마크/영문 라벨 전용
# ══════════════════════════════════════════════════════
def _font_vars(T: dict) -> str:
    """테마 --fh(영문 디스플레이 폰트)를 --fd로 옮기고, --fh는 한글 폰트로 바꿈 + 포인트색 위 글자색 계산"""
    v = T["vars"].replace("--fh:", "--fd:")
    v += "--fh:var(--fk);"
    if "--on-c1:" not in v:
        m = re.search(r'--c1:\s*(#[0-9A-Fa-f]{3,6})', v)
        on = "#0A0A0A" if (m and _hex_luminance(m.group(1)) > 0.45) else "#FFFFFF"
        v += f"--on-c1:{on};"
    return v

RENDERERS = {}   # build_html 안에서 채움 (사이드바에서 섹션 목록 필터용)

def build_html(secs: list, exporting: bool = False) -> str:
    st.session_state["_exporting"] = exporting
    T  = get_theme()
    cp = dict(st.session_state.custom_copy or {})
    if st.session_state.get("uploaded_bg_b64"):
        cp["bg_photo_url"] = st.session_state.uploaded_bg_b64
    elif st.session_state.bg_photo_url:
        cp["bg_photo_url"] = st.session_state.bg_photo_url
    d = {"name": st.session_state.instructor_name or "",
         "subject": st.session_state.subject,
         "purpose_label": st.session_state.purpose_label,
         "target": st.session_state.target}
    if st.session_state.concept == "custom" and st.session_state.custom_theme:
        T["heroStyle"] = st.session_state.custom_theme.get("heroStyle", "typographic")
    else:
        T["heroStyle"] = THEMES.get(st.session_state.concept, {}).get("heroStyle", "typographic")
    mp = {
        "banner": sec_banner, "intro": sec_intro, "why": sec_why, "curriculum": sec_curriculum,
        "target": sec_target, "reviews": sec_reviews, "faq": sec_faq, "cta": sec_cta, "notice": sec_notice,
        "video": sec_video, "before_after": sec_before_after, "method": sec_method, "package": sec_package,
        "grade_stats": sec_grade_stats,
        "event_overview": sec_event_overview, "event_benefits": sec_event_benefits,
        "event_deadline": sec_event_deadline, "fest_hero": sec_fest_hero,
        "fest_lineup": sec_fest_lineup, "fest_benefits": sec_fest_benefits,
        "fest_cta": sec_fest_cta, "custom_section": sec_custom,
        "course_intro": sec_course_intro, "textbook_sale": sec_textbook_sale,
        "instructor_philosophy": sec_instructor_philosophy,
    }
    RENDERERS.update(mp)
    sections_html = []
    for s in secs:
        if s in mp:
            try:
                h = mp[s](d, cp, T)
            except Exception as e:     # 한 섹션 오류가 페이지 전체를 깨뜨리지 않도록
                h = "" if exporting else f'<div style="padding:16px;color:#c00;font-size:12px">[{s}] 렌더 오류: {_html.escape(str(e))}</div>'
            if h:
                sections_html.append(h)
    body = "\n".join(sections_html)
    # 레거시 섹션에 남은 [[강조]]도 일괄 변환
    body = re.sub(r'\[\[(.+?)\]\]', r'<span class="hl">\1</span>', body)

    ttl = strip_hanja(str(cp.get("bannerTitle", cp.get("festHeroTitle", d["purpose_label"]))))
    ttl = re.sub(r'\[\[|\]\]', '', ttl)
    fx = ""
    if st.session_state.get("fx_on"):
        concept_key = st.session_state.concept if st.session_state.concept != "custom" else "custom"
        fx = _particle_js(T.get("particle", "none")) + _theme_fx(concept_key)
    dark_card = ".card{background:var(--bg2)!important}" if T["dark"] else ""
    return (
        '<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"/>'
        '<meta name="viewport" content="width=device-width,initial-scale=1.0"/>'
        f'<title>{_html.escape(d["name"])} {d["subject"]} · {_html.escape(ttl)}</title>'
        '<link rel="preconnect" href="https://fonts.googleapis.com"/>'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>'
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css"/>'
        f'<link href="{T["fonts"]}" rel="stylesheet"/>'
        f'<style>:root{{{_font_vars(T)}}}{BASE_CSS}{T["extra_css"]}{dark_card}{DS_CSS}</style>'
        f'</head><body>{body}{fx}'
        '<script>'
        'const ro=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("on");ro.unobserve(e.target);}});},{threshold:.06,rootMargin:"0px 0px -40px 0px"});'
        'document.querySelectorAll(".rv,.rv-left,.rv-right,.reveal-text").forEach(el=>ro.observe(el));'
        '</script></body></html>'
    )

# ══════════════════════════════════════════════════════
# UI CSS (사이드바 + 메인)
# ══════════════════════════════════════════════════════
st.markdown("""<style>
[data-testid="stSidebar"] {background:#07080F; border-right:1px solid #161A28;}
[data-testid="stSidebar"] label, [data-testid="stSidebar"] p,
[data-testid="stSidebar"] span:not(.stCheckbox span),
[data-testid="stSidebar"] .stCaption {color:#8A9AB8 !important; font-size:12px !important;}
[data-testid="stSidebar"] h3 {color:#E0E8F8 !important; font-size:16px !important; font-weight:800 !important;}
[data-testid="stSidebar"] hr {border-color:#171D2F !important;}

/* 입력창 글씨 하얗게 보이게 만들기 */
[data-testid="stSidebar"] input, 
[data-testid="stSidebar"] textarea, 
[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: #1A2038 !important; 
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #343C58 !important;
    border-radius: 6px !important;
}
[data-testid="stSidebar"] input::placeholder,
[data-testid="stSidebar"] textarea::placeholder {
    color: #8A9AB8 !important;
    -webkit-text-fill-color: #8A9AB8 !important;
}

/* 드롭다운(팝업) UI 완벽 해결 */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul {
    background-color: #1A2038 !important;
    border-color: #343C58 !important;
}
div[data-baseweb="popover"] li {
    color: #FFFFFF !important;
    background-color: transparent !important;
    font-size: 13px !important;
}
div[data-baseweb="popover"] li:hover, 
div[data-baseweb="popover"] li[aria-selected="true"] {
    background-color: #FF6B35 !important;
    color: #FFFFFF !important;
}

/* 멀티셀렉트(섹션 순서) 태그 칩 */
span[data-baseweb="tag"] {
  background-color: #232A40 !important;
  color: #FFFFFF !important;
  border: 1px solid #343C58 !important;
  border-radius: 6px !important;
  padding: 4px 10px !important;
}

.stButton>button {border-radius:6px !important; font-weight:700 !important;
  border:1px solid #232A40 !important; background:#0D1220 !important; color:#8A9AB8 !important;
  transition:all .15s !important; font-size:12px !important;}
.stButton>button:hover {background:#161E38 !important; color:#C0CDE8 !important;}
.stButton>button[kind="primary"] {background:linear-gradient(135deg,#FF6B35,#E84393) !important;
  color:#fff !important; border:none !important;}
.sec-hdr {font-size:9.5px; font-weight:800; letter-spacing:.14em; text-transform:uppercase; color:#3A4868; padding:10px 16px 5px;}
</style>""", unsafe_allow_html=True)


def _model_quality_note():
    m = st.session_state.get("_last_model", "")
    if m:
        st.caption(f"사용 모델: `{m}`")
        if m != GROQ_MODELS[0]:
            st.warning("메인 모델(gpt-oss-120b)이 응답하지 않아 보조 모델로 생성됐어요. 문구 품질이 떨어질 수 있으니 잠시 후 다시 생성해 보세요.")

# ── [v11] 구형 생성기(강좌 소개·교재·기타 섹션)도 품질 검사 + 교정 패스를 거치도록 감쌈 ──
def _wrap_quality(fn):
    def inner(*a, **k):
        r = fn(*a, **k)
        if isinstance(r, dict) and r:
            plabel = st.session_state.get("purpose_label", "")
            r = polish_copy(r, build_copy_brief(st.session_state.get("_last_ctx", "")))
            r = proofread_copy(r, plabel)
        return r
    return inner
gen_course_copy   = _wrap_quality(gen_course_copy)
gen_textbook_copy = _wrap_quality(gen_textbook_copy)
gen_custom_sec    = _wrap_quality(gen_custom_sec)

# ══════════════════════════════════════════════════════════════════════
# [v9] 📝 강좌 특징 HTML 모드 — 관리자 페이지 '강좌 특징' 영역 삽입용
#
#  구조:  원고 ──(AI: 구조화·오탈자 교정만)──▶ 편집용 마크업 ──(파이썬: 고정 디자인)──▶ 인라인 CSS HTML
#   · 디자인은 AI가 아니라 코드가 그리므로, 한 번 승인된 디자인은 매번 똑같이 나옵니다.
#   · 마크업은 화면에서 직접 고칠 수 있고, 부분 수정 요청 시 해당 챕터만 바뀝니다.
#   · 원고에 없는 숫자/문장, 빠진 문장을 자동으로 찾아 알려줍니다.
# ══════════════════════════════════════════════════════════════════════
import html as _fhtml

FEAT_DEFAULT_COLORS = {
    "main": "#263A53",   # Deep Navy — 포인트(제목·구분선)
    "body": "#202B38",   # Charcoal — 본문
    "sub":  "#657182",   # Slate Gray — 보조
    "bg":   "#F5F7FA",   # Soft Gray — 배경 박스
    "hl":   "#E4EAF2",   # 하이라이트
}
FEAT_POINT_PRESETS = {
    "기본 네이비": "#263A53",
    "딥 그린": "#24493F",
    "버건디": "#5B2A34",
    "딥 퍼플": "#3D3460",
    "다크 틸": "#1F4B57",
    "웜 브라운": "#4A3B2C",
}
FEAT_FONT = "Arial, sans-serif"

FEAT_MARKUP_GUIDE = """\
@title 강좌명
@subtitle 서브 타이틀
@intro 도입 문단 (선택)

# 챕터 제목            → 번호 + 구분선이 붙는 챕터
## 소제목
일반 문장은 그대로 쓰면 문단이 됩니다. (빈 줄로 문단 구분)
> 핵심 메시지          → 라인 박스
>> 핵심 메시지         → 배경 박스
- 항목                 → 글머리표 목록
1. 항목                → 번호 목록
[카드] 제목 | 설명 | 부가 정보   → 연속된 [카드] 줄이 2~3단 박스로
| 구분 | 내용 |                  → 표 (첫 줄은 머리글)
**굵게**   ==하이라이트==  (하이라이트는 전체 2~3곳만)"""


# ── 색상 유틸 ──────────────────────────────────────────────
def _feat_mix(hex_color: str, ratio: float, base: str = "#FFFFFF") -> str:
    """hex_color를 base와 섞음 (ratio = hex_color 비율)"""
    def _rgb(h):
        h = h.lstrip("#")
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    try:
        a, b = _rgb(hex_color), _rgb(base)
    except Exception:
        return base
    return "#" + "".join(f"{round(x * ratio + y * (1 - ratio)):02X}" for x, y in zip(a, b))

def feat_palette(point: str) -> dict:
    c = dict(FEAT_DEFAULT_COLORS)
    point = (point or "").strip()
    if re.fullmatch(r"#[0-9A-Fa-f]{6}", point) and point.upper() != c["main"].upper():
        c["main"] = point.upper()
        c["hl"] = _feat_mix(point, 0.14)          # 포인트 컬러에 맞춘 연한 하이라이트
    c["line"] = "#DDE2E8"
    c["card_bd"] = "#D5DBE3"
    return c


# ── 마크업 → 블록 ──────────────────────────────────────────
def feat_parse(markup: str) -> dict:
    doc = {"title": "", "subtitle": "", "intro": [], "chapters": []}
    cur = None            # 현재 챕터
    blocks = None         # 현재 블록 목록 (챕터 전이면 intro_blocks)
    intro_blocks = []
    para = []

    def flush_para():
        nonlocal para
        if para:
            blocks.append({"type": "p", "text": " ".join(para).strip()})
            para = []

    blocks = intro_blocks
    lines = (markup or "").replace("\r\n", "\n").split("\n")
    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if not s:
            flush_para(); i += 1; continue
        if s.startswith("@title"):
            doc["title"] = s[6:].strip(); i += 1; continue
        if s.startswith("@subtitle"):
            doc["subtitle"] = s[9:].strip(); i += 1; continue
        if s.startswith("@intro"):
            flush_para()
            intro_blocks.append({"type": "p", "text": s[6:].strip()}); i += 1; continue
        if s.startswith("## "):
            flush_para()
            blocks.append({"type": "h4", "text": s[3:].strip()}); i += 1; continue
        if s.startswith("# "):
            flush_para()
            cur = {"title": s[2:].strip(), "blocks": []}
            doc["chapters"].append(cur)
            blocks = cur["blocks"]; i += 1; continue
        if s.startswith(">>"):
            flush_para()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">>"):
                buf.append(lines[i].strip()[2:].strip()); i += 1
            blocks.append({"type": "bgbox", "text": "<br>".join(buf)}); continue
        if s.startswith(">"):
            flush_para()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">") and not lines[i].strip().startswith(">>"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            blocks.append({"type": "linebox", "text": "<br>".join(buf)}); continue
        if re.match(r"^[-•·]\s+", s):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^[-•·]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-•·]\s+", "", lines[i].strip())); i += 1
            blocks.append({"type": "ul", "items": items}); continue
        if re.match(r"^\d+[.)]\s+", s):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^\d+[.)]\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+[.)]\s+", "", lines[i].strip())); i += 1
            blocks.append({"type": "ol", "items": items}); continue
        if s.startswith("[카드]"):
            flush_para()
            cards = []
            while i < len(lines) and lines[i].strip().startswith("[카드]"):
                parts = [p.strip() for p in lines[i].strip()[4:].split("|")]
                cards.append((parts + ["", "", ""])[:3]); i += 1
            blocks.append({"type": "cards", "items": cards}); continue
        if s.startswith("|"):
            flush_para()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in row if c):   # |---|---| 구분줄 무시
                    rows.append(row)
                i += 1
            if rows:
                blocks.append({"type": "table", "rows": rows})
            continue
        para.append(s); i += 1
    flush_para()
    doc["intro"] = intro_blocks
    return doc


# ── 인라인 서식 (**굵게**, ==하이라이트==) ──────────────────
def _feat_inline(text: str, c: dict, allow_emph: bool = True) -> str:
    keep_br = text.split("<br>")
    out = []
    for t in keep_br:
        t = _fhtml.escape(t, quote=False)
        if allow_emph:
            t = re.sub(r"==(.+?)==", rf'<span style="background-color:{c["hl"]};padding:1px 0;">\1</span>', t)
            t = re.sub(r"\*\*(.+?)\*\*", rf'<strong style="font-weight:bold;color:{c["body"]};">\1</strong>', t)
        else:   # 정보 전달 영역(표·카드 본문): 강조 표시는 지우고 글자만 남김
            t = re.sub(r"==(.+?)==", r"\1", t)
            t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
        out.append(t)
    return "<br>".join(out)


# ── 블록 → 인라인 CSS HTML ─────────────────────────────────
def feat_render(doc: dict, point: str = "#263A53", max_width: int = 860, mobile_stack: bool = False) -> str:
    c = feat_palette(point)
    F = f"font-family:{FEAT_FONT};"
    P = f"{F}font-size:16px;line-height:1.8;color:{c['body']};margin:0 0 14px 0;word-break:keep-all;"

    def render_block(b):
        t = b["type"]
        if t == "p":
            return f'<p style="{P}">{_feat_inline(b["text"], c)}</p>'
        if t == "h4":
            return (f'<h4 style="{F}font-size:18px;font-weight:bold;color:{c["main"]};line-height:1.5;'
                    f'margin:28px 0 10px 0;">{_feat_inline(b["text"], c, False)}</h4>')
        if t == "linebox":
            return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
                    f'style="width:100%;border-collapse:collapse;margin:20px 0;"><tr>'
                    f'<td style="{F}border:1px solid {c["main"]};border-left:4px solid {c["main"]};padding:18px 22px;'
                    f'font-size:17px;line-height:1.7;color:{c["body"]};font-weight:bold;word-break:keep-all;">'
                    f'{_feat_inline(b["text"], c)}</td></tr></table>')
        if t == "bgbox":
            return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
                    f'style="width:100%;border-collapse:collapse;margin:20px 0;"><tr>'
                    f'<td style="{F}background-color:{c["bg"]};padding:22px 26px;font-size:16px;line-height:1.8;'
                    f'color:{c["body"]};word-break:keep-all;">{_feat_inline(b["text"], c)}</td></tr></table>')
        if t in ("ul", "ol"):
            tag = t
            lis = "".join(f'<li style="{F}font-size:16px;line-height:1.8;color:{c["body"]};margin:0 0 6px 0;">'
                          f'{_feat_inline(x, c)}</li>' for x in b["items"])
            return f'<{tag} style="{F}margin:0 0 16px 0;padding-left:22px;">{lis}</{tag}>'
        if t == "cards":
            items = b["items"]
            n = len(items)
            cols = 2 if n in (2, 4) else 3 if n >= 3 else 1
            def card(ci):
                title, desc, meta = ci
                return (f'<div style="{F}font-size:17px;font-weight:bold;color:{c["main"]};line-height:1.45;margin:0 0 10px 0;">{_feat_inline(title, c, False)}</div>'
                        + (f'<div style="{F}font-size:15px;line-height:1.75;color:{c["body"]};">{_feat_inline(desc, c, False)}</div>' if desc else "")
                        + (f'<div style="{F}font-size:13px;line-height:1.6;color:{c["sub"]};margin-top:12px;padding-top:10px;border-top:1px solid {c["line"]};">{_feat_inline(meta, c, False)}</div>' if meta else ""))
            if mobile_stack:   # 좁은 화면에서 자동으로 세로 정렬 (flex-wrap)
                basis = {1: "100%", 2: "300px", 3: "220px"}[cols]
                cells = "".join(
                    f'<div style="flex:1 1 {basis};box-sizing:border-box;border:1px solid {c["card_bd"]};'
                    f'border-top:3px solid {c["main"]};padding:22px 20px;background-color:#FFFFFF;">{card(ci)}</div>'
                    for ci in items)
                return f'<div style="display:flex;flex-wrap:wrap;gap:12px;margin:20px 0;">{cells}</div>'
            # 기본: 표 구조 (관리자 에디터 호환성 최우선) — 카드 사이는 빈 칸(td)으로 간격
            gap_td = '<td width="12" style="width:12px;border:0;padding:0;font-size:0;">&nbsp;</td>'
            colw = f"{(100 - 2 * (cols - 1)) // cols}%"
            rows_html = ""
            for r in range(0, n, cols):
                row = items[r:r + cols]
                tds = []
                for k in range(cols):
                    if k < len(row):
                        tds.append(f'<td valign="top" width="{colw}" style="width:{colw};vertical-align:top;'
                                   f'border:1px solid {c["card_bd"]};border-top:3px solid {c["main"]};padding:22px 20px;background-color:#FFFFFF;">'
                                   f'{card(row[k])}</td>')
                    else:
                        tds.append(f'<td width="{colw}" style="width:{colw};border:0;"></td>')
                rows_html += "<tr>" + gap_td.join(tds) + "</tr>"
                if r + cols < n:
                    rows_html += f'<tr><td colspan="{2 * cols - 1}" style="height:12px;border:0;padding:0;font-size:0;">&nbsp;</td></tr>'
            return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
                    f'style="width:100%;border-collapse:collapse;margin:20px 0;table-layout:fixed;">'
                    f'{rows_html}</table>')
        if t == "table":
            rows = b["rows"]
            ncol = max(len(r) for r in rows)
            head = rows[0] + [""] * (ncol - len(rows[0]))
            ths = "".join(f'<th style="{F}background-color:{c["main"]};color:#FFFFFF;font-size:15px;font-weight:bold;'
                          f'padding:12px 14px;border:1px solid {c["main"]};text-align:center;">{_feat_inline(h, c, False)}</th>' for h in head)
            trs = ""
            for r in rows[1:]:
                r = r + [""] * (ncol - len(r))
                trs += "<tr>" + "".join(
                    f'<td style="{F}font-size:15px;line-height:1.7;color:{c["body"]};padding:12px 14px;border:1px solid {c["card_bd"]};'
                    f'{"background-color:" + c["bg"] + ";font-weight:bold;text-align:center;" if j == 0 else ""}vertical-align:top;">'
                    f'{_feat_inline(x, c, False)}</td>' for j, x in enumerate(r)) + "</tr>"
            return (f'<table width="100%" cellpadding="0" cellspacing="0" border="0" '
                    f'style="width:100%;border-collapse:collapse;margin:18px 0;"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>')
        return ""

    parts = [f'<div style="{F}max-width:{max_width}px;margin:0 auto;padding:48px 20px 56px 20px;background-color:#FFFFFF;color:{c["body"]};">']
    # 헤더
    if doc.get("subtitle"):
        parts.append(f'<p style="{F}font-size:16px;line-height:1.6;color:{c["sub"]};margin:0 0 8px 0;">{_feat_inline(doc["subtitle"], c, False)}</p>')
    if doc.get("title"):
        parts.append(f'<h2 style="{F}font-size:30px;font-weight:bold;line-height:1.35;color:{c["main"]};margin:0 0 24px 0;">{_feat_inline(doc["title"], c, False)}</h2>')
    parts.append(f'<hr style="border:0;border-top:3px solid {c["main"]};margin:0 0 28px 0;height:0;">')
    for b in doc.get("intro", []):
        parts.append(render_block(b))
    # 챕터
    for idx, ch in enumerate(doc.get("chapters", []), 1):
        parts.append(f'<hr style="border:0;border-top:1px solid {c["line"]};margin:44px 0 32px 0;height:0;">')
        parts.append(f'<p style="{F}font-size:14px;font-weight:bold;color:{c["main"]};margin:0 0 6px 0;">{idx:02d}</p>')
        parts.append(f'<h3 style="{F}font-size:23px;font-weight:bold;line-height:1.4;color:{c["main"]};margin:0 0 18px 0;">{_feat_inline(ch["title"], c, False)}</h3>')
        for b in ch["blocks"]:
            parts.append(render_block(b))
    parts.append("</div>")
    return "\n".join(parts)


def feat_preview_html(fragment: str, title: str) -> str:
    """② 디자인 미리보기 — 관리자 '강좌 특징' 영역과 비슷한 환경(흰 배경, 외부 CSS 없음)"""
    return ('<!DOCTYPE html>\n<html lang="ko">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            f'<title>{_fhtml.escape(title or "강좌 특징")} - 디자인 미리보기</title>\n</head>\n'
            '<body style="margin:0;padding:0;background-color:#FFFFFF;">\n'
            '<!-- ▼▼ 관리자 페이지 HTML 탭에 들어가는 부분 (강좌_특징_관리자코드.txt와 동일) ▼▼ -->\n'
            f'{fragment}\n'
            '<!-- ▲▲ 여기까지 ▲▲ -->\n</body>\n</html>\n')


# ── 원고 대비 검사 ────────────────────────────────────────
def _feat_plain(s: str) -> str:
    s = re.sub(r"\*\*|==|\[카드\]|^[#>@\-\d.)\s]+", "", s)
    return re.sub(r"[^\w가-힣]", "", s)

def _feat_bigrams(s: str, n: int = 4) -> set:
    """글자 n-gram 집합 (4글자 단위 — 조사·어미 교정 정도는 통과, 문장 추가·삭제는 잡힘)"""
    s = _feat_plain(s)
    return {s[k:k + n] for k in range(len(s) - n + 1)}

def feat_check(manuscript: str, markup: str) -> dict:
    src_plain = _feat_plain(manuscript)
    src_bi = _feat_bigrams(manuscript)
    res = {"new_numbers": [], "new_lines": [], "missing": [], "hl_count": 0, "bold_count": 0}
    # 원고에 없는 숫자
    src_nums = set(re.findall(r"\d+(?:[.,]\d+)?", manuscript))
    for n in sorted(set(re.findall(r"\d+(?:[.,]\d+)?", markup)) - src_nums):
        # 챕터 자동번호(01, 02)·목록 번호는 제외
        if not re.search(rf"(^|\n)\s*{re.escape(n)}[.)]\s", markup):
            res["new_numbers"].append(n)
    # 원고에서 온 게 아닐 수 있는 문장
    for line in markup.splitlines():
        s = line.strip()
        if not s or s.startswith(("@title", "@subtitle", "#")) or re.fullmatch(r"\|[\s\-:|]+\|", s):
            continue   # 제목·소제목은 원고 단어로 새로 붙이는 게 허용되므로 검사 제외
        txt = re.sub(r"^(#+|>>|>|[-•·]|\d+[.)]|\[카드\]|@intro)\s*", "", s)
        bi = _feat_bigrams(txt)
        if len(bi) >= 6:
            overlap = len(bi & src_bi) / len(bi)
            if overlap < 0.5:
                res["new_lines"].append((txt[:80], round(overlap * 100)))
    # 원고 문장 중 결과에 거의 안 보이는 것 (누락 의심)
    out_bi = _feat_bigrams(markup, 3)
    for sent in re.split(r"(?<=[.!?。,])\s+|\n+", manuscript):
        sent = sent.strip()
        bi = _feat_bigrams(sent, 3)
        if len(bi) >= 6 and len(bi & out_bi) / len(bi) < 0.4:
            res["missing"].append(sent[:90])
    res["hl_count"] = len(re.findall(r"==(.+?)==", markup))
    res["bold_count"] = len(re.findall(r"\*\*(.+?)\*\*", markup))
    return res


# ── AI: 원고 → 마크업 ─────────────────────────────────────
FEAT_SYSTEM_RULES = """당신은 대성마이맥 강좌 상세 페이지의 웹 콘텐츠 에디터입니다.
강좌 소개 원고를 '강좌 특징' 영역용 편집 마크업으로 정리합니다. 디자인은 코드가 하므로 당신은 '구조'와 '최소 교정'만 합니다.

[절대 원칙]
1. 원고의 기획 의도와 핵심 메시지를 유지합니다.
2. 문장 수정은 오탈자, 중복 표현, 문맥 개선으로만 최소화합니다. 문장을 새로 쓰거나 요약해서 없애지 않습니다.
3. 원고에 없는 강좌 구성, 학습 효과, 교재 정보, 숫자, 수식어를 추가하지 않습니다.
4. 원고의 모든 내용이 결과에 들어가야 합니다. 순서는 정보 위계에 맞게 묶는 정도만 조정합니다.
5. 제목·소제목은 원고에 있으면 그대로, 없으면 원고 문장에서 단어를 가져와 짧게 붙입니다(새 주장 금지).

[마크업 문법]
@title 강좌명
@subtitle 서브 타이틀
@intro 도입 문단 (선택, 여러 줄 가능)
# 챕터 제목                 (원고의 큰 덩어리마다 하나. 보통 3~6개)
## 소제목
일반 문단은 그대로 (빈 줄로 구분)
> 핵심 메시지 (라인 박스)   — 챕터의 결론·핵심 문장. 페이지 전체 2~4곳
>> 핵심 메시지 (배경 박스) — 인용·요약·강조할 묶음
- 목록 / 1. 번호 목록
[카드] 제목 | 설명 | 부가정보   — 교재 라인업·단계·구성처럼 나란히 비교할 2~6개 항목
| 머리글 | 머리글 |  다음 줄부터 | 값 | 값 |   — 일정·구성표
**굵게**: 본문의 중요한 문장·핵심 키워드에만 제한적으로 (챕터당 0~2개)
==하이라이트==: 페이지 전체에서 2~3곳만
교재 구성·표·카드 같은 정보 영역에는 굵게·하이라이트를 쓰지 않습니다.
"""

def feat_ai_convert(title: str, subtitle: str, manuscript: str, direction: str, extra: str) -> dict:
    prompt = (
        f"{FEAT_SYSTEM_RULES}\n"
        f"[강좌명] {title}\n[서브 타이틀] {subtitle}\n"
        f"[디자인 방향] {direction or '기본 네이비'}\n"
        f"[추가 요청사항] {extra or '없음'}\n\n"
        f"[강좌 소개 원고]\n<<<\n{manuscript}\n>>>\n\n"
        "아래 JSON 하나만 반환하세요:\n"
        '{"markup": "@title ...\\n@subtitle ...\\n\\n# ...", '
        '"changes": [{"before": "원고 표현", "after": "고친 표현", "reason": "오탈자/중복/문맥"}]}'
    )
    raw = call_ai(prompt, max_tokens=6000, temperature=0.3)
    data = safe_json(raw)
    markup = str(data.get("markup", "")).strip()
    if not markup:
        raise ValueError("AI 응답에 마크업이 비어 있습니다. 다시 시도해주세요.")
    if not re.search(r"^@title", markup, re.M) and title:
        markup = f"@title {title}\n" + (f"@subtitle {subtitle}\n" if subtitle else "") + "\n" + markup
    return {"markup": markup, "changes": data.get("changes") or []}

def feat_split_chapters(markup: str):
    """마크업 → (머리 부분, [챕터 텍스트...])"""
    parts = re.split(r"(?m)^(?=# )", markup)
    head = parts[0] if parts and not parts[0].startswith("# ") else ""
    chapters = [p for p in parts if p.startswith("# ")]
    return head, chapters

def feat_ai_partial(markup: str, target_idx: int, request: str, manuscript: str) -> str:
    """지정한 챕터(또는 머리 부분)만 고치고 나머지는 글자 하나 안 바뀌게 다시 이어 붙임"""
    head, chs = feat_split_chapters(markup)
    target = head if target_idx < 0 else chs[target_idx]
    prompt = (
        f"{FEAT_SYSTEM_RULES}\n"
        "아래 [수정 대상] 마크업 조각만 [수정 요청]대로 고치세요. 요청과 무관한 문장·구조는 그대로 둡니다.\n"
        f"[수정 요청] {request}\n\n[원고 — 사실 확인용]\n<<<\n{manuscript}\n>>>\n\n"
        f"[수정 대상]\n<<<\n{target}\n>>>\n\n"
        'JSON 하나만 반환: {"markup": "고친 조각 전체"}'
    )
    new = str(safe_json(call_ai(prompt, max_tokens=3000, temperature=0.3)).get("markup", "")).strip()
    if not new:
        raise ValueError("수정 결과가 비어 있습니다.")
    if target_idx >= 0 and not new.startswith("# "):
        new = chs[target_idx].splitlines()[0] + "\n" + new
    new = new.rstrip() + "\n\n"
    if target_idx < 0:
        head = new
    else:
        chs[target_idx] = new
    return head + "".join(chs)

def feat_plain_markup(title: str, subtitle: str, manuscript: str) -> str:
    """AI 없이: 원고를 그대로 문단으로 옮긴 기본 마크업 (직접 # > [카드] 등을 붙여 다듬는 용도)"""
    body = "\n\n".join(p.strip() for p in re.split(r"\n\s*\n", manuscript.strip()) if p.strip())
    return f"@title {title}\n@subtitle {subtitle}\n\n{body}\n"


# ── 화면 ──────────────────────────────────────────────────
_FEAT_DEFAULTS = {
    "f_title": "", "f_subtitle": "", "f_manuscript": "", "f_extra": "",
    "f_point": "#263A53", "f_direction": "", "f_markup": "", "f_changes": [],
    "f_maxw": 860, "f_stack": False, "f_approved": False,
}

def render_feature_mode():
    for k, v in _FEAT_DEFAULTS.items():
        if k not in st.session_state:
            st.session_state[k] = v

    with st.sidebar:
        st.markdown('<div class="sec-hdr">🔑 Groq API</div>', unsafe_allow_html=True)
        if not st.session_state.api_key:
            _k = st.text_input("API Key", type="password", placeholder="gsk_...", key="f_api_in")
            if _k:
                st.session_state.api_key = _k
        else:
            st.caption("✓ API 키 연결됨")

        st.markdown('<div class="sec-hdr">🎨 포인트 컬러</div>', unsafe_allow_html=True)
        preset = st.selectbox("프리셋", ["직접 지정"] + list(FEAT_POINT_PRESETS.keys()),
                              index=1, key="f_preset", disabled=st.session_state.f_approved)
        if preset != "직접 지정":
            st.session_state.f_point = FEAT_POINT_PRESETS[preset]
        st.session_state.f_point = st.color_picker("포인트 컬러", st.session_state.f_point,
                                                   disabled=st.session_state.f_approved or preset != "직접 지정")
        st.caption("본문·배경·보조 컬러는 가이드 고정값(Charcoal #202B38 / Soft Gray #F5F7FA / Slate Gray #657182)")

        st.markdown('<div class="sec-hdr">📐 레이아웃</div>', unsafe_allow_html=True)
        st.session_state.f_maxw = st.slider("최대 너비(px)", 720, 1000, st.session_state.f_maxw, 20,
                                            disabled=st.session_state.f_approved)
        st.session_state.f_stack = st.checkbox("모바일에서 카드 세로 정렬", st.session_state.f_stack,
                                               disabled=st.session_state.f_approved,
                                               help="끄면 표(table) 구조로, 관리자 에디터 호환성이 가장 높습니다. "
                                                    "켜면 좁은 화면에서 카드가 자동으로 아래로 떨어집니다.")
        st.session_state.f_approved = st.checkbox("🔒 디자인 승인됨 (컬러·레이아웃 잠금)", st.session_state.f_approved,
                                                  help="승인된 디자인은 바뀌지 않도록 설정을 잠급니다. 문구 수정은 계속 가능합니다.")

        st.markdown('<div class="sec-hdr">💾 작업 저장 / 불러오기</div>', unsafe_allow_html=True)
        proj = {k: st.session_state[k] for k in ("f_title", "f_subtitle", "f_manuscript", "f_extra", "f_point",
                                                 "f_direction", "f_markup", "f_maxw", "f_stack", "f_approved")}
        st.download_button("작업 파일 저장 (.json)", json.dumps(proj, ensure_ascii=False, indent=1).encode("utf-8"),
                           file_name=f"강좌특징_{st.session_state.f_title or '작업'}.json", mime="application/json",
                           use_container_width=True)
        up = st.file_uploader("작업 파일 불러오기", type=["json"], key="f_proj_up", label_visibility="collapsed")
        if up is not None and st.session_state.get("_f_loaded") != up.name + str(up.size):
            try:
                data = json.loads(up.getvalue().decode("utf-8"))
                for k, v in data.items():
                    if k in _FEAT_DEFAULTS:
                        st.session_state[k] = v
                st.session_state["_f_loaded"] = up.name + str(up.size)
                st.session_state.pop("f_markup_area", None)
                st.rerun()
            except Exception as e:
                st.error(f"불러오기 실패: {e}")

    st.markdown("### 📝 강좌 특징 HTML 만들기")
    st.caption("원고를 넣으면 관리자 페이지 '강좌 특징' 영역에 바로 붙여넣을 HTML(.txt)과 디자인 미리보기(.html)를 만듭니다.")

    L, R = st.columns([1, 1.25], gap="large")
    with L:
        st.markdown("**① 원고 입력**")
        st.session_state.f_title = st.text_input("강좌명", st.session_state.f_title, placeholder="예: 2028 KISS LOGIC")
        st.session_state.f_subtitle = st.text_input("서브 타이틀", st.session_state.f_subtitle,
                                                    placeholder="예: 복잡한 구문을 걷어내는 수능 영어 독해 기본서")
        st.session_state.f_manuscript = st.text_area("강좌 소개 원고", st.session_state.f_manuscript, height=260,
                                                     placeholder="기존 이미지형 강좌 소개에 들어간 원고를 그대로 붙여넣으세요.")
        st.session_state.f_direction = st.text_input("디자인 방향 (선택)", st.session_state.f_direction,
                                                     placeholder="별도 요청 없으면 기본 네이비")
        st.session_state.f_extra = st.text_area("추가 요청사항 (선택)", st.session_state.f_extra, height=70,
                                                placeholder="예: 교재 라인업은 3단 박스로, 마지막에 수강 대상 정리")

        b1, b2 = st.columns(2)
        with b1:
            go_ai = st.button("✨ AI로 구조화", type="primary", use_container_width=True)
        with b2:
            go_plain = st.button("AI 없이 원고 그대로", use_container_width=True)
        if go_ai or go_plain:
            if not st.session_state.f_manuscript.strip():
                st.warning("원고를 먼저 입력해주세요.")
            elif go_plain:
                st.session_state.f_markup = feat_plain_markup(st.session_state.f_title, st.session_state.f_subtitle,
                                                              st.session_state.f_manuscript)
                st.session_state.f_changes = []
                st.session_state.pop("f_markup_area", None)   # 편집창 내용도 새 값으로 교체
                st.rerun()
            elif not st.session_state.api_key:
                st.warning("사이드바에 API 키를 입력해주세요.")
            else:
                with st.spinner("원고를 챕터·박스 구조로 정리하는 중..."):
                    try:
                        r = feat_ai_convert(st.session_state.f_title, st.session_state.f_subtitle,
                                            st.session_state.f_manuscript, st.session_state.f_direction,
                                            st.session_state.f_extra)
                        st.session_state.f_markup = r["markup"]
                        st.session_state.f_changes = r["changes"]
                        st.session_state.pop("f_markup_area", None)
                        st.rerun()
                    except Exception as e:
                        st.error(f"구조화 실패: {e}")

        if st.session_state.f_markup:
            st.markdown("**② 편집 마크업** — 여기서 직접 고치면 오른쪽 미리보기에 바로 반영됩니다")
            with st.expander("마크업 문법 보기", expanded=False):
                st.code(FEAT_MARKUP_GUIDE, language=None)
            st.session_state.f_markup = st.text_area("마크업", st.session_state.f_markup, height=420,
                                                     label_visibility="collapsed", key="f_markup_area")

            # 부분 수정
            st.markdown("**③ 부분 수정 요청** — 고른 부분만 바뀌고 나머지는 그대로 유지됩니다")
            head, chs = feat_split_chapters(st.session_state.f_markup)
            opts = ["머리 부분 (강좌명·서브타이틀·도입)"] + [f"{i + 1:02d}. {c.splitlines()[0][2:].strip()}" for i, c in enumerate(chs)]
            tgt = st.selectbox("수정할 부분", range(len(opts)), format_func=lambda i: opts[i], key="f_tgt")
            req = st.text_input("수정 요청", placeholder="예: 교재 3권을 3단 카드로 바꿔줘 / 두 번째 문단 오탈자만 확인",
                                key="f_req")
            if st.button("이 부분만 수정", use_container_width=True):
                if not req.strip():
                    st.warning("수정 요청을 입력해주세요.")
                elif not st.session_state.api_key:
                    st.warning("API 키가 필요합니다.")
                else:
                    with st.spinner("선택한 부분만 수정하는 중..."):
                        try:
                            st.session_state.f_markup = feat_ai_partial(st.session_state.f_markup, tgt - 1, req,
                                                                        st.session_state.f_manuscript)
                            st.session_state.pop("f_markup_area", None)
                            st.rerun()
                        except Exception as e:
                            st.error(f"수정 실패: {e}")

    with R:
        if not st.session_state.f_markup:
            st.info("왼쪽에 원고를 넣고 'AI로 구조화'를 누르면 여기에 미리보기가 나타납니다.")
            return
        doc = feat_parse(st.session_state.f_markup)
        fragment = feat_render(doc, st.session_state.f_point, st.session_state.f_maxw, st.session_state.f_stack)
        preview = feat_preview_html(fragment, doc.get("title") or st.session_state.f_title)
        name = re.sub(r'[\\/:*?"<>|\s]+', "_", doc.get("title") or st.session_state.f_title or "강좌")

        d1, d2 = st.columns(2)
        with d1:
            st.download_button("① 관리자 HTML 코드 (.txt)", fragment.encode("utf-8"),
                               file_name=f"{name}_강좌특징_관리자코드.txt", mime="text/plain; charset=utf-8",
                               type="primary", use_container_width=True)
        with d2:
            st.download_button("② 디자인 미리보기 (.html)", preview.encode("utf-8"),
                               file_name=f"{name}_강좌특징_미리보기.html", mime="text/html; charset=utf-8",
                               use_container_width=True)

        # 원고 대비 검사
        chk = feat_check("\n".join([st.session_state.f_manuscript, st.session_state.f_title,
                                     st.session_state.f_subtitle, st.session_state.f_extra]), st.session_state.f_markup)
        warns = []
        if chk["new_numbers"]:
            warns.append(f"원고에 없는 숫자: {', '.join(chk['new_numbers'][:8])}")
        if chk["hl_count"] > 3:
            warns.append(f"하이라이트 {chk['hl_count']}곳 (가이드: 2~3곳)")
        if chk["new_lines"]:
            warns.append(f"원고와 많이 다른 문장 {len(chk['new_lines'])}개")
        if chk["missing"]:
            warns.append(f"빠졌을 수 있는 원고 문장 {len(chk['missing'])}개")
        if warns:
            st.warning("검토 필요 · " + " / ".join(warns))
        else:
            st.success(f"원고 대비 검사 통과 · 하이라이트 {chk['hl_count']}곳 · 굵게 {chk['bold_count']}곳")
        with st.expander("검사 상세 · 교정 내역", expanded=bool(chk["new_lines"] or chk["missing"])):
            if chk["new_lines"]:
                st.markdown("**원고와 많이 다른 문장** (원고 일치율)")
                for t, p in chk["new_lines"]:
                    st.caption(f"· {t}  —  {p}%")
            if chk["missing"]:
                st.markdown("**결과에 잘 안 보이는 원고 문장**")
                for t in chk["missing"]:
                    st.caption(f"· {t}")
            if st.session_state.f_changes:
                st.markdown("**AI 교정 내역**")
                for ch in st.session_state.f_changes:
                    if isinstance(ch, dict):
                        st.caption(f"· {ch.get('before', '')} → {ch.get('after', '')}  ({ch.get('reason', '')})")
            if not (chk["new_lines"] or chk["missing"] or st.session_state.f_changes):
                st.caption("특이사항 없음")

        tab1, tab2 = st.tabs(["미리보기", "HTML 코드"])
        with tab1:
            vw = st.radio("화면", ["PC", "모바일"], horizontal=True, label_visibility="collapsed", key="f_vw")
            if hasattr(st, "iframe"):
                st.iframe(preview, height=900, width=390 if vw == "모바일" else "stretch")
            else:
                import streamlit.components.v1 as components
                components.html(preview, height=900, width=390 if vw == "모바일" else None, scrolling=True)
        with tab2:
            st.caption("오른쪽 위 복사 버튼으로 전체 복사 → 관리자 페이지 HTML 탭에 붙여넣기")
            st.code(fragment, language="html")


# ══════════════════════════════════════════════════════════════════════
# [v10] ✨ 시안형 PR 페이지 (에디토리얼 모드)
#
#  실제 대성마이맥 PR 시안(Deviser · The GUIDANCE · REAL CLOSING · CONTACT)의 문법을 코드로 옮긴 모드.
#   1) AI가 '컨셉 키트'(컨셉 단어·동사·「키워드」·대구)를 먼저 정하고
#   2) 블록 라이브러리에서 이번 강좌에 맞는 구성을 골라 문구를 채움 → 페이지마다 구성이 달라짐
#   3) 디자인은 스타일 팩(세리프 워드마크 + 단일 포인트 컬러)이 담당 → 매번 달라도 늘 정돈됨
#  가격·혜택·기간은 MD 입력값만 쓰고, AI는 숫자를 지어내지 않습니다.
# ══════════════════════════════════════════════════════════════════════
import html as _ehtml
import math
import random as _erandom

ED_PACKS = {
    # head: 한글 제목 서체 — sans(Pretendard 800) / serif(명조, 프리미엄·클래식 팩에서 큰 제목에만). 본문은 항상 Pretendard.
    "noir_navy":    {"name": "누아르 네이비 (Deviser형)",   "dark": "#0D0E11", "alt": "#EEF0F4", "accent": "#2C4A8C", "accent2": "#1E3570",
                     "en": "'Playfair Display'", "wm": "silver", "head": "serif"},
    "silver_mono":  {"name": "실버 모노 (GUIDANCE형)",      "dark": "#1B1B1C", "alt": "#F2F2F2", "accent": "#5E5E5E", "accent2": "#2B2B2B",
                     "en": "'Montserrat'", "wm": "fade", "head": "sans"},
    "dusty_rose":   {"name": "더스티 로즈 (CONTACT형)",     "dark": "#2F2E2F", "alt": "#F3EFEE", "accent": "#A57A80", "accent2": "#8A6066",
                     "en": "'Playfair Display'", "wm": "white", "head": "serif"},
    "blue_final":   {"name": "딥 블루 (REAL CLOSING형)",    "dark": "#0C1120", "alt": "#E8EDF6", "accent": "#2F5BEA", "accent2": "#1C3FB8",
                     "en": "'Space Grotesk'", "wm": "white", "head": "sans"},
    "ocean_mint":   {"name": "오션 민트 (입문·청량)",        "dark": "#06161C", "alt": "#E8F5F4", "accent": "#0E9AA7", "accent2": "#0B6E7A",
                     "en": "'Bebas Neue'", "wm": "white", "head": "sans"},
    "navy_lime":    {"name": "네이비 + 라임 (국치독형)",     "dark": "#0B1230", "alt": "#EEF2FB", "accent": "#2E5BFF", "accent2": "#1A2F8A",
                     "en": "'Montserrat'", "wm": "white", "head": "sans", "pop": "#5CF26B"},
    "forest_ivory": {"name": "포레스트 아이보리",            "dark": "#13221C", "alt": "#F2F0E8", "accent": "#4E7A5C", "accent2": "#365A42",
                     "en": "'Montserrat'", "wm": "silver", "head": "sans"},
    "burgundy":     {"name": "버건디 클래식",                "dark": "#1A0E11", "alt": "#F5EEEF", "accent": "#8C2F42", "accent2": "#6C2232",
                     "en": "'Playfair Display'", "wm": "white", "head": "serif"},
}
# [v21] 아트 디렉션 테마 — 실제 PR 페이지처럼 한 페이지는 하나의 세계관(색·서체·장식·히어로·섹션 톤)으로 통일
ED_THEMES = {
    "gold_night": {"name": "미드나잇 골드 (Visual Schema형)", "pack": "gold_night_pk", "tone": "dark",
                   "heroes": ["fullbleed", "spotlight", "layered_type", "wordmark_photo", "split_name"]},
    "mono_editorial": {"name": "모노 에디토리얼 (The GUIDANCE형)", "pack": "mono_pk", "tone": "mixed",
                       "heroes": ["bottom_wordmark", "framed_spaced", "wordmark_photo", "poster_grid", "layered_type"]},
    "neon_dusk": {"name": "네온 더스크 (All of KICE형)", "pack": "neon_pk", "tone": "dark",
                  "heroes": ["split_name", "fullbleed", "name_slogan", "typo_stack", "spotlight"]},
    "bright_studio": {"name": "브라이트 스튜디오 (유대종·이미지형)", "pack": "bright_pk", "tone": "light",
                      "heroes": ["toggle_on", "pill_bar", "poster_grid", "name_slogan", "diagonal"]},
}
ED_THEME_PACKS = {
    "gold_night_pk": {"name": "미드나잇 골드", "dark": "#0B0C16", "alt": "#121424", "accent": "#C9A45C", "accent2": "#E6CF9A",
                      "en": "'Playfair Display'", "wm": "gold", "head": "serif", "pop": "#E6CF9A"},
    "mono_pk": {"name": "모노", "dark": "#141414", "alt": "#F3F2EF", "accent": "#3A3A3A", "accent2": "#141414",
                "en": "'Playfair Display'", "wm": "silver", "head": "serif", "pop": "#141414"},
    "neon_pk": {"name": "네온", "dark": "#140E33", "alt": "#1D1446", "accent": "#A77BFF", "accent2": "#FF77B8",
                "en": "'Playfair Display'", "wm": "white", "head": "sans", "pop": "#C9B2FF"},
    "bright_pk": {"name": "브라이트", "dark": "#101731", "alt": "#F3F5FB", "accent": "#3D5BFF", "accent2": "#1E2E8F",
                  "en": "'Montserrat'", "wm": "white", "head": "sans", "pop": "#55E07A"},
}
ED_THEME_CSS = {
 "gold_night": """
.ed-sec,.ed-alt,.ed-sec.ed-alt{{background:var(--dark);color:#fff;--ink:#F3EEDF;--muted:rgba(243,238,223,.62);--line:rgba(201,164,92,.28);--line-strong:rgba(201,164,92,.55)}}
#dm-promo-wrap > div:nth-child(even) > .ed-sec{{background:var(--alt)}}
.ed-h,.ed-cl-h,.ed-ns-h,.ed-sn-head{{color:#F3EEDF}}
.ed-wm,.ed-wm-silver,.ed-wm-white,.ed-lt-en,.ed-cl-en{{background:linear-gradient(180deg,#F6E7C1 0%,#C9A45C 55%,#8A6B2E 100%);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:0}}
.ed-wm{{font-family:'Playfair Display',serif;font-weight:600}}
.ed-rule{{background:linear-gradient(90deg,transparent,var(--accent),transparent)}}
.ed-tg-c,.ed-pcard,.ed-fl-s,.ed-st-c,.ed-colcard,.ed-combo-box,.ed-statbox,.ed-pass{{background:rgba(255,255,255,.02)!important;border:1px solid var(--line)!important;border-radius:10px;box-shadow:none}}
.ed-tg-c b,.ed-fl-s b,.ed-col h4,.ed-pkw,.ed-pass-top h4,.ed-price b{{color:#F3EEDF}}
.ed-bignum2,.ed-feat-n,.ed-fl-no,.ed-plabel,.ed-st-n{{color:var(--accent)}}
.ed-tg-ck{{background:transparent;border:1px solid var(--accent);color:var(--accent)}}
.ed-hbtn.fill{{background:linear-gradient(180deg,#E6CF9A,#B88F45);color:#1a1405}}.ed-hbtn.ghost{{border-color:var(--accent);color:var(--accent2)}}
.ed-anchor{{background:rgba(11,12,22,.9);border-bottom:1px solid var(--line)}}.ed-anchor a{{color:var(--accent2)}}
.ed-hero:after{{content:"";position:absolute;left:50%;top:50%;width:min(720px,90vw);aspect-ratio:1;transform:translate(-50%,-50%);pointer-events:none;opacity:.35;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'%3E%3Cg fill='none' stroke='%23C9A45C' stroke-width='.4'%3E%3Ccircle cx='100' cy='100' r='96'/%3E%3Ccircle cx='100' cy='100' r='78' stroke-dasharray='1 2'/%3E%3Ccircle cx='100' cy='100' r='52'/%3E%3Cpath d='M100 2v196M2 100h196M31 31l138 138M169 31L31 169'/%3E%3C/g%3E%3C/svg%3E") center/contain no-repeat}}
.ed-hero>*{{position:relative;z-index:1}}
.ed-buy{{background:linear-gradient(180deg,#E6CF9A,#B88F45);color:#1a1405}}.ed-disc{{background:var(--accent);color:#1a1405}}.ed-price{{background:rgba(255,255,255,.03)}}
.ed-notice{{background:#07080F}}
""",
 "mono_editorial": """
.ed-h,.ed-cl-h{{font-family:'Noto Serif KR',serif;font-weight:600;letter-spacing:-.02em}}
.ed-pill{{display:inline-block;border:1px solid #9a9a9a;color:#555;background:transparent;font-size:12px}}
.ed-rule{{background:#141414;max-width:420px}}
.ed-sec{{padding:110px 24px}}
.ed-tg-c,.ed-pcard,.ed-fl-s,.ed-st-c,.ed-colcard,.ed-combo-box,.ed-statbox{{border-radius:0!important;box-shadow:none!important;border:1px solid #d6d4cf!important;border-top:2px solid #141414!important}}
.ed-bignum2,.ed-feat-n,.ed-fl-no,.ed-plabel,.ed-st-n,.ed-pkw{{color:#141414}}.ed-tg-ck{{background:#141414}}
.ed-hbtn{{border-radius:0}}.ed-hbtn.fill{{background:#141414}}.ed-dark .ed-hbtn.fill,.ed-hero.ed-dark .ed-hbtn.fill{{background:#fff;color:#141414}}
.ed-anchor{{background:rgba(20,20,20,.92)}}
.ed-wm{{font-family:'Playfair Display',serif;font-weight:500}}
""",
 "neon_dusk": """
.ed-sec,.ed-alt,.ed-sec.ed-alt{{background:linear-gradient(180deg,var(--dark),var(--alt));color:#fff;--ink:#F4F1FF;--muted:rgba(244,241,255,.66);--line:rgba(167,123,255,.28);--line-strong:rgba(167,123,255,.5)}}
.ed-h{{color:#fff}}.ed-h span,.ed-acc2{{color:var(--pop)}}
.ed-tg-c,.ed-pcard,.ed-fl-s,.ed-st-c,.ed-colcard,.ed-combo-box,.ed-statbox,.ed-pass{{background:rgba(255,255,255,.05)!important;border:1px solid var(--line)!important;border-radius:16px!important;box-shadow:0 0 40px rgba(167,123,255,.08)}}
.ed-tg-c b,.ed-fl-s b,.ed-col h4,.ed-pkw,.ed-pass-top h4,.ed-price b{{color:#fff}}
.ed-bignum2,.ed-feat-n,.ed-fl-no,.ed-plabel,.ed-st-n{{background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}}
.ed-tg-ck,.ed-hbtn.fill,.ed-buy{{background:linear-gradient(90deg,var(--accent),var(--accent2));color:#fff}}
.ed-wm-silver,.ed-wm-white{{background:linear-gradient(180deg,#fff,#d9c9ff);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 24px rgba(167,123,255,.45))}}
.ed-hero{{background:radial-gradient(80% 70% at 70% 20%,rgba(255,119,184,.25),transparent 60%),radial-gradient(70% 60% at 20% 30%,rgba(167,123,255,.35),transparent 60%),var(--dark)!important}}
.ed-anchor{{background:rgba(20,14,51,.85)}}.ed-price{{background:rgba(255,255,255,.04)}}
""",
 "bright_studio": """
.ed-sec{{background:#fff}}.ed-alt{{background:var(--alt)}}
.ed-tg-c,.ed-pcard,.ed-fl-s,.ed-st-c,.ed-colcard,.ed-combo-box,.ed-statbox{{border:0!important;border-radius:18px!important;box-shadow:0 10px 30px rgba(30,46,143,.08)!important;background:#fff!important}}
.ed-h{{font-weight:800}}.ed-hbtn{{border-radius:12px}}
.ed-bignum2,.ed-feat-n,.ed-fl-no,.ed-plabel{{color:var(--accent)}}
.ed-pill{{display:inline-block;background:var(--accent);color:#fff;border:0;border-radius:99px;padding:6px 14px}}
""",
}
ED_PACKS.update(ED_THEME_PACKS)   # 테마 전용 팩도 일반 팩 목록에서 고를 수 있게

ED_EN_FONTS = {"'Playfair Display'": "Playfair+Display:wght@500;600;700", "'Montserrat'": "Montserrat:wght@500;600;700;800",
               "'Space Grotesk'": "Space+Grotesk:wght@500;600;700", "'Bebas Neue'": "Bebas+Neue"}
ED_HERO_VARIANTS = {
    "wordmark_photo": "중앙 워드마크 + 강사 사진 (Deviser형)",
    "bottom_wordmark": "하단 대형 워드마크 + 풀사진 (GUIDANCE형)",
    "split_motif": "좌 모티프 / 우 워드마크 (CONTACT형)",
    "framed_spaced": "자간 넓은 타이틀 + 액자 사진 (REAL CLOSING형)",
    "fullbleed": "풀배경 이미지 + 중앙 워드마크",
    "light_editorial": "밝은 배경 + 좌 타이포 / 우 키비주얼",
    "name_slogan": "강사 중심 — 좌 슬로건·버튼 / 우 강사 사진",
    "typo_stack": "흐르는 대형 타이포 3줄 (아웃라인·채움 교차)",
    "diagonal": "사선 분할 — 좌 타이포 / 우 이미지 패널",
    "poster_grid": "에디토리얼 포스터 — 격자선 + 좌하단 대형 워드마크",
    "spotlight": "어두운 무대 + 마우스 따라오는 조명",
    "teaser": "티저 — COMING SOON / 오픈일 + 대형 카피",
    "split_name": "이름 분할 대형 타이포 + 사진 겹침 (고연승형)",
    "tri_split": "3분할 — 좌 소문구·재생 / 중 사진 / 우 대형 카피 (손승연형)",
    "toggle_on": "밝은 그라데이션 + 문장 속 ON 스위치 (유대종형)",
    "pill_bar": "밝은 중앙 사진 + 대형 카피 + 하단 버튼 바 (이미지형)",
    "logo_badge": "흰 배경 + 대형 로고 타이포 + 회전 스티커 (LIM IT형)",
    "layered_type": "흐린 한글 문장 위에 겹친 대형 세리프 영문 (BELIEVE IT형)",
}
ED_LAYOUT_BLOCKS = {"prologue": "가운데 정렬 / 이미지+텍스트 2단 / 풀배경 이미지",
                    "points": "지그재그 / 3열 키워드 카드 / 세로 타임라인",
                    "quote": "밝은 배경 / 어두운 배경 / 좌우 분할",
                    "three_col": "이미지 띠 / 카드형 / 지그재그 행",
                    "statement": "밝은 배경 / 어두운 배경 / 괄호 띠",
                    "reviews": "카드 캐러셀 / 말풍선 벽 / 별점 띠",
                    "credentials": "회전 이력 / 연도 타임라인",
                    "stats": "카드 격자 / 흐르는 띠 (가운데 강조)",
                    "quick_nav": "가로 카드"}
ED_COPIED_PHRASES = ["과정은 주도적으로", "결과는 압도적으로", "Make It Real with", "Just Dive In", "한 책, 한 강의로 끝",
                     "남들과 같은 방향이 아닌", "결국은 이미지", "오늘부터, 유대종", "왜 첫 문장에서 손이 멈출까", "빈칸은 감이 아니라 근거", "주어부터 찾는 습관", "통합의 시대를 설계", "파이널은 밸런스 싸움", "허점은 닫고", "감각은 열고", "A distinct INSIGHT",
                     "A clear GUIDELINE", "완성도를 설계", "깊이감을 설계", "무엇을 알고, 어디까지 이해하고",
                     "1등급의 시작이자", "만점의 서막", "주장하지 않습니다", "증언과 수치로", "수많은 선택에는 분명한 이유", "모든 것을 건 당신",
                     "모든 것을 준비한 우리", "먼저 맛보는 CLASS", "선택에 망설임이 없도록", "따져볼수록", "늘 그랬듯, 시작부터", "가장 단순한 수능 영어",
                     "우리 모두는 션팀", "Keep It Short and Simple", "Thoughtful Destroyer", "가장 빛날 너의 계절"]

ED_STYLE_GUIDE = """
[대성마이맥 PR 시안 문법 — 구조만 참고한다. 아래 '패턴'을 이 강좌 내용으로 새로 써야 하며, 다른 강좌의 문장을 가져오지 않는다]
A. [실제 마이맥 페이지의 제목 문법 — 구조만 빌리고 문장은 이 강좌로 새로 쓴다]
   · 쉼표 대구로 무게 싣기: 'A의 시작이자, B의 서막.' 같은 구조
   · 주장 대신 증명: '~는 주장하지 않습니다. ~로 증명할 뿐입니다.' 같은 구조 (근거가 입력 정보에 있을 때만)
   · 학생의 속말 → 답: 작은 회색 질문('어떤 강의를 들어야 할까?') 다음에 굵은 답 한 줄
   · 망설임 해소: '선택에 망설임이 없도록, 먼저 ~' 같은 구조 (OT·맛보기·교재 미리보기가 있을 때)
   · 약속형 마무리: '늘 그랬듯, 시작부터, 끝까지 ~' 처럼 담백한 다짐
   · 히어로 맨 윗줄은 강좌를 한 문장으로 소개하는 평서문 (예: '가장 단순한 수능 영어, 우리 모두는 ○○' 같은 결)
   ✗ 강좌명에 동사를 붙인 말장난('PUSH-UP을 밀어올리다', '센스의 밀어올리기')은 쓰지 않는다. 컨셉 동사를 제목마다 억지로 변주하지 않는다.
B. 영문 타이틀 + 한글 서술 한 줄의 짝. 영문은 강좌 내용과 직접 관련된 단어로, 페이지 안에서 같은 영문 패턴을 두 번 쓰지 않는다.
C. 대구는 페이지 전체에서 1번만. 두 구절이 모두 '이 강좌가 실제로 하는 일'이어야 한다. 말이 안 되는 대구(예: '해설은 멈춘다')는 쓰지 않는다.
D. 「키워드」 3개는 이 과목의 실제 학습 내용을 가리키는 짧은 말(강좌 정보에서 고른다)로 정하고 기획 의도 포인트마다 하나씩 붙인다. 비유어(파도·보드 등)를 키워드로 쓰지 않는다.

[★ 메타포 사용 규칙 — AI 티가 나는 가장 큰 원인]
1. 컨셉 비유어(파도·보드·계단·설계도 같은 단어)는 히어로, 프롤로그 제목, 「키워드」, 마지막 한 줄에만 쓴다. 페이지 전체에서 5번 이하.
2. 설명(desc)·본문(body)·목록은 비유 없이 '실제로 무엇을 배우고 어떻게 공부하는지'를 평이하게 쓴다.
   ✗ "파도처럼 흐르는 개념을 배웁니다" → ✓ "개념을 어떤 순서로 익힐지 기준을 세웁니다"
   ✗ "보드 위 균형처럼 정확히 적용한다" → ✓ "배운 개념을 실제 기출 문항에 바로 적용합니다"
3. '~처럼 ~한다', 'A는 B, 우리는 C다' 같은 직유·은유 문장은 페이지 전체에서 1개 이하.

[자연스러움 규칙]
- 학생이 실제로 하는 말, 수업에서 실제로 하는 일로 쓴다. 광고 문구처럼 꾸미지 않는다.
- 지어낸 1인칭 수강생 고백("나는 ~가 필요했습니다")을 쓰지 않는다.
- 짧은 서술형 종결(~합니다, ~입니다)이 기본. 본문은 2~3문장 안쪽.
- 숫자·가격·기간·비율은 [강좌 정보]에 있는 것만. 없으면 그 블록을 쓰지 않는다.
- 쓰지 않는 표현: 체계적인, 최고의, 함께라면, ~와 함께하면, ~가 두렵지 않습니다, 해답을 찾으세요, 자신감을 얻는다, 비법, 여정, 첫걸음, 잠재력, 한계를 넘어, ~하는 당신, ~해드립니다.
- 히어로 아래 설명은 '이 강좌를 들으면 무엇이 달라지는지'를 학생의 실제 장면으로 쓴다. 광고 맺음말(함께하면 ~합니다)로 끝내지 않는다.
"""

ED_CRAFT_GUIDE = """
[세련된 카피 — 시니어 카피라이터가 실제로 고민하는 지점. 예시 문장은 그대로 쓰지 말 것]
1. 먼저 '이 강좌를 들을 학생이 속으로 하는 말'을 찾는다. 히어로·프롤로그는 그 말에서 출발한다.
   좋은 방향: 시험장에서 실제로 멈추는 순간을 짚는 질문 — 예) 단어는 다 아는데, 왜 첫 문장에서 손이 멈출까 (그대로 쓰지 말 것)
   컨셉 비유는 그 고민에 '답하는 쪽'에만 짧게 붙인다. 비유를 두 개 이상 겹치지 않는다(조각배·보드·파도를 한 문장에 함께 쓰는 식 ✗).
   (방향 예: "해석은 되는데 답이 안 보인다면" 처럼 학생이 실제로 겪는 상황)
2. 형용사 대신 구체적인 행동을 쓴다. '확실한 실력' ✗ → '처음 보는 문항에서도 무엇부터 확인할지 안다' ✓
3. 이 강좌에만 맞는 말인지 확인한다. 강좌명만 바꿔 다른 강좌에 붙여도 말이 되면 다시 쓴다.
4. 재정의(학생이 잘못 알고 있는 것을 바로잡는 문장)는 페이지 전체에서 1번. 'A가 아니라 B' 구조를 반복하지 않는다.
5. 리듬: 짧은 문장 다음에 조금 긴 문장. 제목은 10~22자. 명사로 끝나는 제목과 '~합니다'로 끝나는 설명을 섞는다.
   같은 어미(~다, ~는, ~까)로 끝나는 제목이 세 번 연달아 나오지 않게 한다.
6. 덜어내기: 같은 뜻이 두 번 나오면 하나를 지운다. 매우·정말·완벽한·확실한·제대로 같은 강조어는 쓰지 않는다.
7. 근거 없는 약속(반드시 오른다, 등급 보장)은 쓰지 않는다. 마지막 한 줄은 느낌표·명령형 대신 담백하게 끝낸다.
"""

ED_FULL_ORDER = ["hero", "quick_nav", "credentials", "prologue", "statement", "stats", "points", "flow", "quote", "three_col",
                 "marquee", "course_stages", "index_tiles", "combo", "feature_stat", "balance", "reviews", "manifesto", "target",
                 "video", "lineup", "pass_box", "benefit", "closing"]
ED_FULL_ORDER[ED_FULL_ORDER.index("points") + 1:ED_FULL_ORDER.index("points") + 1] = ["cascade"]
ED_FULL_ORDER[ED_FULL_ORDER.index("credentials") + 1:ED_FULL_ORDER.index("credentials") + 1] = ["orbit"]
ED_FULL_ORDER[ED_FULL_ORDER.index("manifesto") + 1:ED_FULL_ORDER.index("manifesto") + 1] = ["letter"]
ED_AUTO_BLOCKS = {"quick_nav", "marquee", "notice"}            # AI 없이 자동으로 채우는 블록
ED_DATA_BLOCKS = {"quick_nav", "credentials", "stats", "reviews", "marquee", "faq", "notice"}   # 문구가 비어도 입력 데이터로 표시

# 핵심 문구(후보를 여러 개 써 볼 가치가 있는 칸)와 그 역할
ED_KEY_FIELDS = {
    "hero": {"kicker": "히어로 워드마크 위 한 줄 (첫인상)", "sub": "히어로 한 줄 정의"},
    "prologue": {"title": "프롤로그 제목 (컨셉 명사구)", "sub": "프롤로그 부제", "closing": "프롤로그 마무리 한 줄"},
    "statement": {"line": "섹션 사이 큰 선언 문장", "sub": "선언을 받는 한 줄"},
    "quote": {"title": "기획 의도 질문형 제목", "closing": "기획 의도 마무리"},
    "three_col": {"title_ko": "특징 섹션 한글 제목"},
    "manifesto": {"kicker": "메시지 섹션 윗줄", "title": "메시지 섹션 선언형 제목", "closing": "메시지 마무리 한 줄"},
    "index_tiles": {"title": "라인업 제목"}, "combo": {"title": "구성 다이어그램 제목"},
    "feature_stat": {"title": "구성 수치 섹션 제목"}, "lineup": {"title_ko": "교재 섹션 한글 제목"},
    "video": {"title": "OT 영상 제목"},
    "target": {"title": "수강 대상 섹션 제목"},
    "hero_extra": {},
    "credentials": {"title": "강사 이력 섹션 제목"}, "stats": {"title": "실적 섹션 제목"},
    "flow": {"title": "3단계 흐름 제목", "result": "흐름의 도착점 한 줄"}, "reviews": {"title": "후기 섹션 제목"},
    "closing": {"title": "페이지 마지막 선언", "en": "클로징 영문 한 줄"},
}
ED_KEY_FIELDS["hero"].update({"slogan": "히어로 대구 슬로건", "en_line": "히어로 영문 한 줄"})
ED_KEY_FIELDS.update({"cascade": {"title": "고민→해결 섹션 제목"}, "orbit": {"title": "강점 배지 섹션 제목"}, "letter": {"title": "강사 편지 제목", "last": "편지 마지막 한 줄"}})

# 편집 화면에 보이는 칸 이름 (영문 키 → 한글)
ED_FIELD_LABELS = {
    "kicker": "윗줄 문구", "sub": "부제 · 한 줄 설명", "title": "제목", "title_ko": "한글 제목", "title_en": "영문 제목",
    "closing": "마무리 한 줄", "line": "선언 문장", "body": "본문", "wordmark": "워드마크 (강좌명)", "script": "필기체 영단어",
    "notes": "사진 주변 짧은 문구", "band": "띠 문구", "lead": "첫 문장", "chapter": "챕터 라벨", "nav": "메뉴 이름",
    "eyebrow": "영문 윗줄", "points": "포인트 목록", "items": "항목 목록", "tiles": "타일 목록", "stages": "단계 목록",
    "label": "영문 라벨", "box": "강조 박스 문장", "stat": "핵심 수치", "tags": "태그", "caption": "설명 한 줄",
    "bridge": "연결 문장", "checks": "체크리스트", "slogan": "슬로건 (/로 줄바꿈)", "en_line": "영문 한 줄", "en": "영문 한 줄", "steps": "단계 목록", "result": "도착점 한 줄", "pairs": "고민·해결 목록", "badges": "배지 목록", "last": "마지막 한 줄", "pre": "앞말", "badge": "라벨", "question": "질문 한 줄", "words": "키워드 (한 줄에 하나)", "features": "특징 목록", "books": "교재 목록", "structure": "구성 목록", "rows": "혜택 표",
    "pill": "영문 라벨", "conclusion": "결론", "left": "왼쪽 (A)", "right": "오른쪽 (B)", "no": "번호",
}

# 정보가 있어야 쓸 수 있는 섹션 — 어디에 무엇을 적으면 되는지
ED_NEEDS_HELP = {
    "feature_stat": "① 강좌 정보 › 기획 메모에 회차·문항 수를 적어주세요. 예: 총 20강 · 160문항 · 주 2회",
    "balance": "① 강좌 정보 › 기획 메모에 비율을 적어주세요. 예: 개념 40% · 실전 60%",
    "index_tiles": "① 강좌 정보 › 강좌 라인업 칸에 강좌명을 한 줄에 하나씩, 3개 이상 적어주세요.",
    "course_stages": "① 강좌 정보 › 강좌 라인업 칸에 강좌명과 단계를 적어주세요. 예: KEY STEP (기초)",
    "lineup": "① 강좌 정보 › 교재 정보 칸에 교재명·구성을 적거나, 사이드바에 교재 이미지를 올려주세요.",
    "video": "사이드바 › 🎬 OT 영상에 유튜브 링크를 넣어주세요.",
    "pass_box": "② 구매 · 혜택 › 상품명을 적어주세요.",
    "benefit": "② 구매 · 혜택 › 혜택·이벤트 칸을 채워주세요.",
    "credentials": "① 강좌 정보 › 강사 이력 칸에 한 줄에 하나씩 적어주세요.",
    "stats": "① 강좌 정보 › 숫자 실적 칸에 '98 | % | 강의 만족도'처럼 적어주세요. (출처가 있는 숫자만)",
    "reviews": "① 강좌 정보 › 실제 수강후기 칸에 '강좌 | 이름 | 후기' 형식으로 붙여넣어 주세요.",
    "faq": "STEP 01 › 자주 묻는 질문 칸에 '질문 | 답' 형식으로 한 줄씩 적어주세요.",
    "combo": "STEP 01 › 교재 정보 칸에 교재명·구성을 적어주세요.",
}

ED_BLOCK_SPECS = {
    "hero": ('히어로(항상 첫 블록)',
             '{"type":"hero","variant":"(코드가 자동 선택)","badge":"짧은 라벨 (예: 2028 수능을 위한 선택 — 그대로 쓰지 말 것)","question":"학생에게 던지는 짧은 질문 한 줄 (선택)",'
             '"slogan":"대구형 슬로건 두 구절, 사이에 / (예: 과정은 주도적으로 / 결과는 압도적으로 — 그대로 쓰지 말 것)",'
             '"en_line":"영문 한 줄 (예: Make It Real with ○○ / Just Dive In — 강좌·강사에 맞게 새로)","kicker":"히어로 맨 윗줄 — 강좌를 소개하는 평서문 한 줄 (예: 가장 단순한 수능 영어, 우리 모두는 션팀 — 그대로 쓰지 말 것. 강좌명+동사 말장난 금지)",'
             '"script":"워드마크 앞 필기체 영단어(선택, 예: The)","wordmark":"강좌명 영문 그대로","sub":"한 줄 정의 (20~34자)",'
             '"band":"사진 위 띠 문구 — 대구 (framed_spaced용, 예: 허점은 닫고, 감각은 열고)","notes":["사진 주변 짧은 문구 2~4개 (12~22자)"],'
             '"body":["히어로 하단 문장 2~3줄 (framed_spaced용)"]}'),
    "prologue": ('프롤로그 — 왜 이 강좌인가',
                 '{"type":"prologue","layout":"a|b|c","nav":"프롤로그","script":"Prologue","title":"학생이 겪는 문제나 이 강좌의 출발점을 말하는 제목 (예: 단어를 알아도 해석이 막히는 이유)","sub":"한 줄",'
                 '"body":["문단 1 (40~80자)","문단 2 (40~80자)"],"closing":"마무리 한 줄 — 담백한 다짐"}'),
    "index_tiles": ('강좌 라인업 목차 타일 (강좌가 3개 이상일 때)',
                    '{"type":"index_tiles","nav":"라인업","eyebrow":"영문 (예: DEVISING The METHOD)","title":"라인업 제목, 핵심어 [[ ]]","sub":"한 줄",'
                    '"tiles":["강좌/교재명 — 입력 정보에 있는 것만"]}'),
    "course_stages": ('단계별 강좌 소개 (이론/훈련/실전 등)',
                      '{"type":"course_stages","nav":"커리큘럼","stages":[{"no":"01","label":"단계명 (예: 이론)","items":[{"badge":"1st Signature 등 (선택)","name":"강좌명(입력값)","title":"강좌 한 줄 정의","desc":"30~70자"}]}]}'),
    "points": ('기획 의도 포인트 3개 + 「키워드」 (지그재그)',
               '{"type":"points","layout":"a|b|c","nav":"기획 의도","title_en":"강좌명 영문","title_ko":"기획 의도","points":[{"label":"영문 라벨 (예: Contact Point 01)","desc":"설명 1~2문장 (30~60자)","keyword":"컨셉 「키워드」 단어 하나","line":"키워드가 들어가는 한 줄 (예: 추론형 실력 향상으로 향하는)"}]}'),
    "quote": ('기획 의도 인용형 (큰 따옴표 + 질문형 제목)',
              '{"type":"quote","layout":"a|b|c","nav":"기획 의도","chapter":"Chapter 01. 기획 의도","title":"질문형 대구 제목 (예: 무엇을 알고, 어디까지 이해하고, 어떻게 적용할 것인가)",'
              '"lead":"첫 줄 (첫 글자를 크게)","body":["문장 1","문장 2"],"closing":"굵게 마무리 1~2문장"}'),
    "three_col": ('영문 타이틀 + 3열 특징',
                  '{"type":"three_col","layout":"a|b|c","nav":"특징","chapter":"Chapter 02. 설계의 기준","title_en":"영문 라벨 1~2단어 (예: FEATURES — 작은 글씨로만 쓰임)","_x":"(예: A distinct INSIGHT)","title_ko":"서술 한 줄 (예: 과목의 본질을 꿰뚫다)",'
                  '"items":[{"no":"01","small":"작은 설명 한 줄","title":"특징명 4~8자","desc":"20~50자"}]}'),
    "balance": ('A vs B 비율 바 (입력 정보에 비율이 있을 때만)',
                '{"type":"balance","nav":"밸런스","pill":"영문 라벨","title":"단언형 제목 (예: 파이널은 밸런스 싸움이다)","sub":"한 줄",'
                '"left":{"name":"A","sub":"설명","pct":"입력값"},"right":{"name":"B","sub":"설명","pct":"입력값"},'
                '"left_title":"A쪽 진단 한 줄","left_tags":["태그"],"right_title":"B쪽 진단 한 줄","right_tags":["태그"],"conclusion":"결론 1~2문장"}'),
    "combo": ('A + B 조합 다이어그램 (교재·유형 구성)',
              '{"type":"combo","nav":"구성","no":"01","title":"제목","left":{"tag":"A 이름","items":["항목"]},"right":{"tag":"B 이름","items":["항목"]},'
              '"left_result":"A 설명 한 줄","right_result":"B 설명 한 줄"}'),
    "feature_stat": ('핵심 구성 수치 + 특징 3개 (수치가 입력 정보에 있을 때)',
                     '{"type":"feature_stat","nav":"구성","no":"02","title":"제목","stat":"입력 수치 (예: 20 Sessions · 160 Questions)","tags":["태그"],"caption":"한 줄",'
                     '"bridge":"아래 특징으로 이어지는 한 줄","features":[{"title":"특징","desc":"설명 한 줄"}]}'),
    "manifesto": ('대구 선언 + 강조 박스 (강사 사진과 함께)',
                  '{"type":"manifesto","nav":"메시지","kicker":"대구 한 줄","title":"선언형 제목","box":"강조 박스 문장","body":["문장","문장"],"closing":"마무리 한 줄"}'),
    "statement": ('한 줄 선언 (섹션 사이 전환용, 큰 타이포)',
                  '{"type":"statement","layout":"a|b|c","pre":"(괄호 띠용) 괄호 앞 짧은 말 (예: 마침내)","line":"이 강좌의 핵심을 평이하게 말하는 한 문장 (18~32자)","sub":"그 문장을 받는 한 줄 (20~40자)"}'),
    "target": ('수강 대상 — 이런 학생에게 (체크리스트)',
               '{"type":"target","nav":"수강 대상","chapter":"Chapter 04. 수강 대상","title":"대상 학생을 부르는 제목 (예: 이런 학생이라면 지금 시작하세요 ✗ → 구체적인 상황으로)",'
               '"sub":"한 줄","checks":[{"title":"학생이 실제로 겪는 상황 한 줄 (15~30자)","desc":"이 강좌가 그 상황에서 해주는 일 (20~45자)"}],"closing":"(선택) 한 줄"}  — checks는 4개, [강좌 정보]의 대상·메모에 근거'),
    "quick_nav": ('바로가기 카드 (히어로 아래 · 자동)', '{"type":"quick_nav"}  — AI 작성 없음, 켜진 섹션으로 이동하는 카드 4개'),
    "credentials": ('강사 이력 (입력된 이력만 · 회전 표시)', '{"type":"credentials","nav":"강사 소개","title":"이력 섹션 제목 — 강사의 지향을 한 문장으로 (이력 내용은 쓰지 않는다)","sub":"한 줄"}'),
    "stats": ('숫자 실적 카운트업 (입력된 숫자만)', '{"type":"stats","title":"실적 섹션 제목 (숫자를 직접 쓰지 않는다)","sub":"한 줄"}'),
    "flow": ('3단계 흐름 (화살표 · 진단→교정→상승형)', '{"type":"flow","nav":"학습 흐름","title":"흐름 제목","steps":[{"label":"단계 이름 2~5자","desc":"그 단계에서 하는 일 (20~40자)"}],"result":"마지막 도착점 한 줄 (등급·점수 약속 금지)"}  — steps 3개'),
    "reviews": ('수강후기 캐러셀 (입력된 후기 원문만)', '{"type":"reviews","nav":"수강후기","title":"후기 섹션 제목 — 질문형 (예: 수업을 듣고 무엇이 달라졌을까요? — 그대로 쓰지 말 것)","sub":"한 줄"}'),
    "cascade": ('고민 → 해결 계단 (고민 카드 3개에서 화살표로 해결 카드)', '{"type":"cascade","nav":"해결","pre":"짧은 윗줄","title":"섹션 제목","pairs":[{"worry":"학생의 고민 한 줄 (질문형, 15~28자)","tag":"해결 라벨 2~6자","fix":"강좌가 그 고민에 하는 일 (25~50자, 강좌 정보 근거)"}]}  — pairs 3개'),
    "orbit": ('강점 배지 (사진 주위 육각 배지 3개)', '{"type":"orbit","title":"강점을 묶는 한 문장 (예: 수험생이 이 강좌를 고르는 이유 — 그대로 쓰지 말 것)","badges":[{"small":"근거 짧게 (강좌 정보에 있는 것만)","big":"강점 2~4자"}]}  — badges 3개'),
    "letter": ('강사 편지 (긴 글 + 서명 · 강사 확인 필요)', '{"type":"letter","nav":"메시지","title":"편지 제목","body":["강사가 학생에게 하는 말 4~7문단, 문단당 1~2문장 — 강좌 정보·메모에 있는 생각만, 이력·성과 지어내기 금지"],"last":"마지막 한 줄 (굵게)"}'),
    "closing": ('클로징 (대형 타이포 + 버튼 2개)', '{"type":"closing","en":"짧은 영문 한 줄","title":"마지막 선언 (15~30자)","sub":"한 줄 (선택)"}'),
    "marquee": ('흐르는 키워드 띠 (섹션 사이 장식 · 가로로 흐름)',
                '{"type":"marquee","words":["영문 또는 짧은 한글 키워드 4~6개 — 강좌명·컨셉어·학습 내용어"]}'),
    "video": ('OT 영상', '{"type":"video","nav":"OT","chapter":"Chapter 00. 오리엔테이션","title":"컨셉 명사구 (예: 설계자의 가이드)","label":"영문 (예: Orientation)"}'),
    "lineup": ('교재 라인업·구성 (교재 정보가 있을 때)',
               '{"type":"lineup","nav":"교재","chapter":"Chapter 03. 교재 구성","title_en":"영문 라벨 1~2단어 (예: TEXTBOOK)","title_ko":"서술 한 줄",'
               '"books":[{"name":"교재명(입력값)","items":["구성(입력값)"]}],"structure":[{"no":"01","name":"섹션명","desc":"설명"}]}'),
    "pass_box": ('구매 박스 (가격은 MD 입력값을 코드가 채움)', '{"type":"pass_box","nav":"구매하기","title":"구매 섹션 제목 (예: 2028 Deviser 교재패스)"}'),
    "faq": ('FAQ — 자주 묻는 질문 (입력한 Q&A만)', '{"type":"faq","nav":"FAQ","title":"FAQ 섹션 제목 (예: 자주 묻는 질문)","sub":"한 줄 (선택)"}  — 질문·답은 MD 입력값을 코드가 채움, AI는 제목만'),
    "notice": ('유의사항 (입력한 문구 그대로)', '{"type":"notice"}  — AI 작성 없음'),
    "benefit": ('혜택 안내 (혜택 정보가 있을 때)', '{"type":"benefit","nav":"혜택","title":"혜택 제목","rows":[["항목","입력값"]]}'),
}

def _ed_esc(s) -> str:
    s = strip_hanja(str(s or ""))
    s = _ehtml.escape(s, quote=False)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="ed-acc">\1</span>', s)
    s = re.sub(r"「(.+?)」", r'<span class="ed-acc">「\1」</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s.replace("\n", "<br>")

def _ed_spaced(s: str) -> str:
    """한 글자씩 띄운 타이틀 (Deviser 하단 '통 합 의 시 대 를 …' 느낌)"""
    return " ".join(list(strip_hanja(str(s or "")).replace(" ", " ")))


# ── 블록 렌더러 ───────────────────────────────────────────
def _ed_head(chapter="", title="", sub="", en=False, dark=False) -> str:
    return ('<div class="ed-head">'
            + (f'<span class="ed-pill">{_ed_esc(chapter)}</span>' if chapter else "")
            + (f'<h2 class="ed-h{" ed-en" if en else ""}">{_ed_esc(title)}</h2>' if title else "")
            + (f'<p class="ed-hsub">{_ed_esc(sub)}</p>' if sub else "")
            + '<div class="ed-rule"></div></div>')

def _ed_motif_kind(motif: str) -> str:
    m = motif or ""
    if re.search(r"계단|단계|디딤|step|stair", m, re.I): return "stairs"
    if re.search(r"파도|물결|서핑|surf|wave|바다|흐름", m, re.I): return "waves"
    if re.search(r"설계|도면|청사진|blueprint|devis|구조|격자|grid", m, re.I): return "blueprint"
    if re.search(r"빛|광|light|ray|별|star|태양|sun", m, re.I): return "rays"
    return "arcs"

def _ed_motif_svg_raw(color: str, motif: str = "", w: str = "100%", maxw: int = 420, op: float = 1.0) -> str:
    """컨셉 모티프 SVG — 계단 / 파도 / 설계도 / 빛줄기 / 동심 원호(기본)"""
    kind = _ed_motif_kind(motif)
    g = ""
    if kind == "stairs":
        for i in range(8):
            x0, y0 = 40 + i * 48, 420 - i * 46
            o = 0.18 + i * 0.1
            g += (f'<path d="M{x0} {y0} H{x0 + 48} V{y0 - 46}" fill="none" stroke="{color}" stroke-opacity="{min(o,1):.2f}" stroke-width="2"/>'
                  f'<path d="M{x0} {y0 + 14} H{x0 + 48} V{y0 - 32}" fill="none" stroke="{color}" stroke-opacity="{min(o,1) * .35:.2f}" stroke-width="1"/>')
        g += f'<circle cx="424" cy="52" r="7" fill="{color}"/>'
    elif kind == "waves":
        for i in range(12):
            y = 120 + i * 22; amp = 18 + i * 2.2; ph = i * 14
            g += (f'<path d="M0 {y} C {60+ph} {y-amp}, {150+ph} {y+amp}, {230} {y} S {400-ph} {y-amp}, 460 {y}" fill="none" '
                  f'stroke="{color}" stroke-opacity="{0.12 + i * 0.06:.2f}" stroke-width="{1 + (i % 3) * .4:.1f}"/>')
    elif kind == "blueprint":
        for k in range(0, 461, 23):
            g += (f'<line x1="{k}" y1="0" x2="{k}" y2="460" stroke="{color}" stroke-opacity="{.22 if k % 115 == 0 else .07}" stroke-width="1"/>'
                  f'<line x1="0" y1="{k}" x2="460" y2="{k}" stroke="{color}" stroke-opacity="{.22 if k % 115 == 0 else .07}" stroke-width="1"/>')
        g += (f'<circle cx="230" cy="230" r="150" fill="none" stroke="{color}" stroke-opacity=".6" stroke-width="1.4"/>'
              f'<circle cx="230" cy="230" r="90" fill="none" stroke="{color}" stroke-opacity=".35" stroke-dasharray="6 6"/>'
              f'<line x1="40" y1="420" x2="420" y2="40" stroke="{color}" stroke-opacity=".5"/>')
    elif kind == "rays":
        for k in range(28):
            a = math.radians(k * (180 / 27))
            g += (f'<line x1="230" y1="430" x2="{230 + 420 * math.cos(a):.1f}" y2="{430 - 420 * math.sin(a):.1f}" '
                  f'stroke="{color}" stroke-opacity="{.08 + (k % 4) * .06:.2f}" stroke-width="1"/>')
        g += f'<circle cx="230" cy="430" r="40" fill="{color}" fill-opacity=".25"/>'
    else:
        g = "".join(f'<circle cx="230" cy="230" r="{120 + i * 7}" fill="none" stroke="{color}" stroke-opacity="{0.15 + i * 0.035:.2f}" stroke-width="1.2" '
                    f'stroke-dasharray="{560 + i * 30} 2000" transform="rotate({40 + i * 3} 230 230)"/>' for i in range(16))
    return f'<svg viewBox="0 0 460 460" width="{w}" style="max-width:{maxw}px;opacity:{op}" aria-hidden="true">{g}</svg>'

def _ed_motif_svg(*a, **k) -> str:
    """[v20] 이미지 자리를 도형으로 채우지 않는다 (예전 호출부 호환용 빈 값)"""
    return ""

def _ed_deco_motif(x, pos: str = "br", color: str = "var(--accent)", op: float = .5, size: int = 520) -> str:
    """섹션 안 장식: 모티프 SVG를 모서리에 은은하게"""
    if not x.get("deco", True):
        return ""
    p = {"br": "right:-60px;bottom:-60px", "bl": "left:-60px;bottom:-60px", "tr": "right:-60px;top:-40px", "tl": "left:-60px;top:-40px"}[pos]
    return f'<div class="ed-deco" style="{p};width:{size}px">{_ed_motif_svg_raw(color, x.get("motif", ""), "100%", size, op)}</div>'

def _ed_deco_word(x, word: str = "", pos: str = "tr", dark: bool = False) -> str:
    """섹션 안 장식: 아웃라인 대형 영문 (컨셉 단어)"""
    if not x.get("deco", True):
        return ""
    w = strip_hanja(word or x.get("concept_en") or "").upper()[:12]
    if not w:
        return ""
    p = {"tr": "right:-10px;top:30px", "tl": "left:-10px;top:30px", "br": "right:-10px;bottom:10px", "bl": "left:-10px;bottom:10px"}[pos]
    return f'<div class="ed-deco-word{" on-dark" if dark else ""}" style="{p}">{_ehtml.escape(w)}</div>'

def _ed_img(x, slot):
    return (x.get("imgs") or {}).get(slot) or ""

def ed_r_hero(b, x):
    v = b.get("variant") or "wordmark_photo"
    wm, kicker, sub, script = b.get("wordmark") or x["label"], b.get("kicker", ""), b.get("sub", ""), b.get("script", "")
    photo, book = x.get("photo"), (x.get("books") or [None])[0]
    hero_bg, kv = _ed_img(x, "hero_bg"), _ed_img(x, "key_visual")
    notes = [n for n in (b.get("notes") or []) if str(n).strip()][:4]
    n = len(strip_hanja(wm))
    wm_size = "clamp(64px,11vw,150px)" if n <= 9 else "clamp(52px,8vw,112px)" if n <= 16 else "clamp(40px,6vw,80px)"
    bg_layer = (f"linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.15) 40%,rgba(0,0,0,.75)),url('{hero_bg}') center/cover no-repeat," if hero_bg else "")

    if v == "fullbleed":
        bg = f"background:{bg_layer}radial-gradient(60% 60% at 50% 40%,color-mix(in srgb,var(--accent) 30%,transparent),transparent 70%),var(--dark);"
        nts = "".join(f"<span>{_ed_esc(t)}</span>" for t in notes[:3])
        return (f'<section class="ed-hero ed-dark" style="{bg}min-height:min(92vh,880px);display:flex;align-items:center;text-align:center">'
                f'<div class="ed-in" style="width:100%">'
                f'<p class="ed-spaced" style="margin-bottom:26px">{_ed_esc(_ed_spaced(kicker))}</p>'
                + (f'<div class="ed-script" style="font-size:clamp(48px,6vw,84px);color:#fff;line-height:1;margin-bottom:-.2em">{_ed_esc(script)}</div>' if script else "")
                + f'<h1 class="ed-wm ed-wm-silver" style="font-size:{wm_size}">{_ed_esc(wm)}</h1>'
                + (f'<p class="ed-sub-l" style="font-size:clamp(16px,1.6vw,20px);margin-top:22px">{_ed_esc(sub)}</p>' if sub else "")
                + (f'<div class="ed-hero-notes">{nts}</div>' if nts else "")
                + '</div></section>')

    if v == "light_editorial":
        right = (f'<img src="{book or kv}" alt="" style="max-width:100%;max-height:460px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.25))">'
                 if (book or kv) else f'<div class="ed-bigno" aria-hidden="true">{_ed_esc(str(get_season().get("year", "")) or "NEW")}</div>')
        return (f'<section class="ed-hero" style="background:var(--alt);min-height:min(82vh,760px);display:flex;align-items:center">'
                f'<div class="ed-in ed-split" style="width:100%;grid-template-columns:1.2fr 1fr"><div>'
                + (f'<p class="ed-serif" style="font-size:clamp(17px,1.7vw,22px);color:var(--muted);margin:0 0 10px">{_ed_esc(kicker)}</p>' if kicker else "")
                + (f'<div class="ed-script" style="font-size:clamp(40px,5vw,70px);color:var(--accent);line-height:1;margin-bottom:-.15em">{_ed_esc(script)}</div>' if script else "")
                + f'<h1 class="ed-wm" style="font-size:{wm_size};color:var(--accent2)">{_ed_esc(wm)}</h1>'
                + (f'<p class="ed-serif" style="font-size:clamp(18px,1.9vw,24px);color:var(--ink);margin:24px 0 0;line-height:1.5">{_ed_esc(sub)}</p>' if sub else "")
                + '<div style="width:64px;height:2px;background:var(--accent);margin-top:28px"></div>'
                + f'</div><div style="text-align:center">{right}</div></div></section>')

    if v == "bottom_wordmark":
        if photo:
            bg = f"background:linear-gradient(90deg,var(--dark) 18%,rgba(0,0,0,.25) 60%,rgba(0,0,0,.55)),url('{photo}') right center/auto 100% no-repeat,var(--dark);"
        elif hero_bg:
            bg = f"background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.55)),url('{hero_bg}') center/cover no-repeat,var(--dark);"
        else:
            bg = "background:radial-gradient(60% 70% at 70% 30%,rgba(255,255,255,.10),transparent 70%),var(--dark);"
        corners = (notes + ["", "", "", ""])[:4]
        return (f'<section class="ed-hero ed-dark" style="{bg}min-height:min(88vh,820px);padding:0">'
                f'<div class="ed-corner tl">{_ed_esc(corners[0])}</div><div class="ed-corner tr">{_ed_esc(corners[1])}</div>'
                f'<div class="ed-corner ml">{_ed_esc(corners[2])}</div><div class="ed-corner mr">{_ed_esc(corners[3])}</div>'
                f'<p class="ed-spaced" style="position:absolute;top:70px;left:0;right:0;text-align:center">{_ed_esc(kicker)}</p>'
                f'<div style="position:absolute;left:0;right:0;bottom:-0.12em;text-align:center">'
                + (f'<div class="ed-script" style="font-size:clamp(56px,8vw,110px);color:#fff;line-height:1;margin-bottom:-.25em">{_ed_esc(script)}</div>' if script else "")
                + f'<h1 class="ed-wm ed-wm-fade" style="font-size:clamp(80px,15vw,210px);line-height:.9">{_ed_esc(wm)}</h1></div></section>')

    if v == "split_motif":
        vis = book or kv
        left = (f'<img src="{vis}" alt="" style="max-width:100%;max-height:440px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))">' if vis
                else _ed_motif_svg("#ffffff", x.get("motif", "")))
        bg = f"background:{bg_layer}var(--dark);" if hero_bg else ""
        return (f'<section class="ed-hero ed-dark" style="{bg}min-height:min(80vh,720px)"><div class="ed-in ed-split">'
                f'<div style="text-align:center">{left}</div><div style="text-align:right">'
                + (f'<p class="ed-serif" style="font-size:clamp(18px,1.8vw,24px);color:var(--muted);margin:0 0 6px">{_ed_esc(kicker)}</p>' if kicker else "")
                + (f'<p class="ed-serif" style="font-size:clamp(26px,3vw,40px);color:var(--accent-light);margin:0 0 4px">{_ed_esc(sub)}</p>' if sub else "")
                + f'<h1 class="ed-wm ed-wm-white" style="font-size:{wm_size}">{_ed_esc(wm)}</h1></div></div></section>')

    if v == "framed_spaced":
        words = strip_hanja(wm).split()
        first = _ed_spaced(words[0]) if len(words) > 1 else ""
        rest = " ".join(words[1:]) if len(words) > 1 else wm
        fimg = photo or hero_bg or kv
        frame = (f'<div class="ed-frame" style="background:url(\'{fimg}\') center 30%/cover no-repeat">' if fimg
                 else '<div class="ed-frame" style="background:linear-gradient(135deg,#3a3f4f,#151824)">')
        body = "".join(f"<p>{_ed_esc(t)}</p>" for t in (b.get("body") or []))
        return (f'<section class="ed-hero ed-dark" style="text-align:center;padding-top:80px"><div class="ed-in" style="max-width:880px">'
                f'<p class="ed-spaced" style="margin:0 0 22px">{_ed_esc(kicker)}</p>{frame}'
                + (f'<div class="ed-band">{_ed_esc(_ed_spaced(b.get("band","")))}</div>' if b.get("band") else "")
                + f'</div><div style="margin-top:-60px;position:relative">'
                + (f'<div class="ed-wm ed-wm-white" style="font-size:clamp(40px,{8 if len(words[0]) <= 5 else 6}vw,{104 if len(words[0]) <= 5 else 84}px);letter-spacing:{".35em" if len(words[0]) <= 5 else ".16em"};margin-right:-.2em;white-space:nowrap">{_ed_esc(words[0])}</div>' if first else "")
                + f'<h1 class="ed-wm ed-wm-white" style="font-size:clamp(48px,8vw,104px);margin-top:4px">{_ed_esc(rest)}</h1></div>'
                + (f'<p class="ed-sub-l" style="margin-top:30px">{_ed_esc(sub)}</p>' if sub else "")
                + (f'<div class="ed-herobody">{body}</div>' if body else "")
                + '</div></section>')

    # ── [v17] 새 히어로 ─────────────────────────
    anchors = x.get("anchors") or {}
    def _btns(dark=True):
        bs = []
        if anchors.get("video"):
            bs.append((f"#{anchors['video']}", "OT 영상 보기", "ghost"))
        tgt = anchors.get("course_stages") or anchors.get("flow") or anchors.get("points") or anchors.get("prologue")
        if tgt:
            bs.append((f"#{tgt}", "커리큘럼 보기" if anchors.get("course_stages") else "강좌 자세히 보기", "fill"))
        if anchors.get("pass_box"):
            bs.append((f"#{anchors['pass_box']}", "수강 신청", "fill"))
        bs = bs[:2]
        if len(bs) == 2:
            bs = [(bs[0][0], bs[0][1], "ghost"), (bs[1][0], bs[1][1], "fill")]
        return ('<div class="ed-hbtns">' + "".join(f'<a class="ed-hbtn {k}" href="{h}">{_ed_esc(t)}</a>' for h, t, k in bs) + '</div>') if bs else ""
    slogan = [t.strip() for t in str(b.get("slogan") or "").split("/") if t.strip()]
    en_line = b.get("en_line") or ""
    if len(str(en_line).split()) > 6:
        en_line = ""
    inst = x.get("inst") or ""

    if v == "name_slogan":
        slog = "<br>".join(_ed_esc(t) for t in (slogan or [kicker or sub]))
        right = (f'<img src="{photo}" alt="{_ehtml.escape(inst)} 선생님" class="ed-ns-ph">' if photo
                 else f'<div class="ed-ns-ph ed-ns-motif">{_ed_motif_svg("var(--accent)", x.get("motif", ""), 420, "420px", .6)}</div>')
        bg = f"background:{bg_layer}var(--dark);" if hero_bg else ""
        return (f'<section class="ed-hero ed-dark ed-ns" style="{bg}"><div class="ed-in ed-ns-g"><div class="ed-ns-t">'
                + (f'<p class="ed-ns-en">{_ed_esc(en_line)}</p>' if en_line else "")
                + f'<h1 class="ed-ns-h">{slog}</h1>'
                + f'<p class="ed-ns-wm">{_ed_esc(wm)}</p>'
                + (f'<p class="ed-ns-sub">{_ed_esc(sub)}</p>' if sub else "")
                + _btns() + f'</div>{right}</div></section>')

    if v == "typo_stack":
        w = _ed_esc(wm)
        row = lambda cls, rev: (f'<div class="ed-ts-row {cls}{" rev" if rev else ""}"><div class="ed-ts-track">'
                                + "".join(f"<span>{w}</span>" for _ in range(6)) + '</div></div>')
        mid = (f'<img src="{photo}" alt="" class="ed-ts-ph">' if photo else
               (f'<img src="{book or kv}" alt="" class="ed-ts-ph" style="max-height:62%;bottom:12%">' if (book or kv) else ""))
        return (f'<section class="ed-hero ed-dark ed-ts">'
                + row("o", False) + row("f", True) + row("o", False) + mid
                + f'<div class="ed-ts-cap"><p class="ed-spaced">{_ed_esc(_ed_spaced(kicker))}</p>'
                + (f'<p class="ed-ts-sub">{_ed_esc(sub)}</p>' if sub else "") + _btns() + '</div></section>')

    if v == "diagonal":
        img = hero_bg or photo or kv
        panel = (f'<div class="ed-dg-p" style="background:url(\'{img}\') center/cover no-repeat"></div>' if img
                 else f'<div class="ed-dg-p" style="background:linear-gradient(135deg,var(--accent),var(--accent2))">{_ed_motif_svg("#fff", x.get("motif", ""), 520, "520px", .35)}</div>')
        return (f'<section class="ed-hero ed-dark ed-dg">{panel}<div class="ed-in ed-dg-t">'
                + (f'<p class="ed-ns-en">{_ed_esc(en_line or kicker)}</p>' if (en_line or kicker) else "")
                + f'<h1 class="ed-wm ed-wm-white" style="font-size:{wm_size}">{_ed_esc(wm)}</h1>'
                + (f'<p class="ed-dg-slog">{"<br>".join(_ed_esc(t) for t in slogan)}</p>' if slogan else "")
                + (f'<p class="ed-ns-sub">{_ed_esc(sub)}</p>' if sub else "") + _btns() + '</div></section>')

    if v == "poster_grid":
        labels = [x.get("subject") or "", x.get("target") or "", (inst + " 선생님") if inst else ""]
        img = photo or hero_bg or kv
        pic = f'<div class="ed-pg-pic" style="background:url(\'{img}\') center 25%/cover no-repeat"></div>' if img else ""
        return (f'<section class="ed-hero ed-pg"><div class="ed-pg-lines"></div><div class="ed-pg-top">'
                + "".join(f"<span>{_ed_esc(l)}</span>" for l in labels if l) + f'</div>{pic}'
                + f'<div class="ed-pg-txt">'
                + (f'<p class="ed-pg-k">{_ed_esc(kicker)}</p>' if kicker else "")
                + f'<h1 class="ed-wm" style="font-size:clamp(64px,12vw,176px);color:var(--accent2)">{_ed_esc(wm)}</h1>'
                + (f'<p class="ed-pg-s">{"  ·  ".join(_ed_esc(t) for t in slogan) or _ed_esc(sub)}</p>' if (slogan or sub) else "")
                + _btns(False) + '</div></section>')

    if v == "spotlight":
        return (f'<section class="ed-hero ed-dark ed-sp" data-spot><div class="ed-sp-light"></div><div class="ed-in" style="position:relative;text-align:center">'
                + (f'<p class="ed-ns-en" style="justify-content:center">{_ed_esc(en_line)}</p>' if en_line else "")
                + f'<h1 class="ed-wm ed-wm-silver ed-sp-wm" style="font-size:{wm_size}">{_ed_esc(wm)}</h1>'
                + f'<p class="ed-spaced" style="margin-top:18px">{_ed_esc(_ed_spaced(kicker))}</p>'
                + (f'<p class="ed-sp-slog">{" ".join(_ed_esc(t) for t in slogan)}</p>' if slogan else "")
                + (f'<img src="{photo}" alt="" class="ed-sp-ph">' if photo else "")
                + _btns() + '</div></section>')

    badge, question = b.get("badge") or "", b.get("question") or ""
    if v in ED_PHOTO_HEROES and not photo and v != "wordmark_photo":
        v = "poster_grid" if (hero_bg or kv or book) else "layered_type"      # 사진이 없으면 깨지지 않는 형태로
    if v == "split_name":
        words = strip_hanja(wm).split()
        big = words[0] if len(words) > 1 else wm[:2]
        rest = words[1:] if len(words) > 1 else [wm[2:]]
        ph = f'<img src="{photo}" alt="" class="ed-sn-ph">' if photo else ""
        return (f'<section class="ed-hero ed-dark ed-sn" style="background:{bg_layer}radial-gradient(70% 60% at 50% 30%,color-mix(in srgb,var(--accent) 35%,transparent),transparent 70%),var(--dark)">'
                f'<div class="ed-in ed-sn-in">'
                + (f'<p class="ed-sn-script">{_ed_esc(en_line)}</p>' if en_line else "")
                + (f'<p class="ed-sn-head">{_ed_esc(slogan[0] if slogan else kicker)}</p>' if (slogan or kicker) else "")
                + f'{ph}<h1 class="ed-sn-wm" style="--bs:{min(250, int(1000 / max(len(big), 2)))}px;--bv:{min(17.0, 70 / max(len(big), 2)):.1f}vw;--rs:{min(104, int(620 / max(max([len(w) for w in rest] or [1]), 3)))}px"><span class="ed-sn-big">{_ed_esc(big)}</span><span class="ed-sn-rest">'
                + "".join(f"<em>{_ed_esc(w)}</em>" for w in rest) + '</span></h1>'
                + '<div class="ed-sn-q">' + (f'<span>{_ed_esc(question or sub)}</span>' if (question or sub) else "") + _btns() + '</div>'
                + '</div></section>')

    if v == "tri_split":
        ghost = _ed_esc((inst and re.sub(r"\s", " ", inst)) or wm)
        play = (f'<a class="ed-ts3-play" href="#{anchors["video"]}" aria-label="OT 영상 보기">▶</a>' if anchors.get("video") else "")
        mid = f'<img src="{photo}" alt="" class="ed-ts3-ph">' if photo else (f'<img src="{book or kv}" alt="" class="ed-ts3-ph" style="max-height:70%">' if (book or kv) else "")
        big = slogan or [t for t in [kicker] if t]
        return (f'<section class="ed-hero ed-ts3"><div class="ed-ts3-ghost" aria-hidden="true">{(ghost + " ") * 3}</div>'
                f'<div class="ed-ts3-l"><p>{_ed_esc(sub or question)}</p>{play}</div>{mid}'
                f'<div class="ed-ts3-r"><p class="ed-ts3-wm">{_ed_esc(wm)}</p><h1>{"<br>".join(_ed_esc(t) for t in big)}</h1></div></section>')

    if v == "toggle_on":
        lead = (slogan[0] if slogan else (kicker or "오늘부터"))
        name = (slogan[1] if len(slogan) > 1 else (inst or wm))
        return (f'<section class="ed-hero ed-tg-h"><i class="ed-bub b1"></i><i class="ed-bub b2"></i><i class="ed-bub b3"></i>'
                f'<div class="ed-in ed-tg-in"><div>'
                + (f'<p class="ed-pillb">{_ed_esc(badge)}</p>' if badge else "")
                + f'<h1 class="ed-tg-t">{_ed_esc(lead)} <span class="ed-sw" aria-hidden="true"><b>ON</b><i></i></span><br><strong>{_ed_esc(name)}</strong></h1>'
                + (f'<p class="ed-tg-s">{_ed_esc(sub)}</p>' if sub else "") + _btns(False) + '</div>'
                + (f'<img src="{photo}" alt="" class="ed-tg-ph">' if photo else (f'<img src="{book or kv}" alt="" class="ed-tg-ph" style="max-height:420px">' if (book or kv) else ""))
                + '</div></section>')

    if v == "pill_bar":
        tgt = anchors.get("pass_box") or anchors.get("course_stages") or anchors.get("prologue")
        return (f'<section class="ed-hero ed-pb"><p class="ed-pb-en">{_ed_esc(_ed_spaced(en_line or wm))}</p>'
                + (f'<img src="{photo}" alt="" class="ed-pb-ph">' if photo else "")
                + f'<div class="ed-pb-t"><p class="ed-pb-k">{_ed_esc(kicker)}</p><h1 class="ed-pb-h">{_ed_esc(slogan[-1] if slogan else wm)}</h1>'
                + f'<div class="ed-pb-bar"><span><b>{_ed_esc(wm)}</b> {_ed_esc(sub)}</span>'
                + (f'<a href="#{tgt}">자세히 보기</a>' if tgt else "") + '</div></div></section>')

    if v == "logo_badge":
        return (f'<section class="ed-hero ed-lb"><div class="ed-in ed-lb-in"><div class="ed-lb-t">'
                + f'<p class="ed-lb-q">“</p><p class="ed-lb-k">{"<br>".join(_ed_esc(t) for t in (slogan or [kicker]))}</p>'
                + (f'<p class="ed-pillb dark">{_ed_esc(badge or sub)}</p>' if (badge or sub) else "")
                + f'<h1 class="ed-lb-wm">{_ed_esc(wm)}</h1>' + _btns(False) + '</div>'
                + f'<div class="ed-lb-v">' + (f'<img src="{photo or book or kv}" alt="">' if (photo or book or kv) else "")
                + f'<div class="ed-lb-stk"><svg viewBox="0 0 100 100"><defs><path id="edc" d="M50,50 m-36,0 a36,36 0 1,1 72,0 a36,36 0 1,1 -72,0"/></defs>'
                + f'<text><textPath href="#edc">{_ed_esc((en_line or wm).upper())} · {_ed_esc((en_line or wm).upper())} ·</textPath></text></svg><b>{_ed_esc(x.get("open_date") or "NEW")}</b></div>'
                + '</div></div></section>')

    if v == "layered_type" and len(str(en_line).split()) > 4:
        v = "spotlight"                              # 영문이 길면 겹친 타이포가 지저분해짐
    if v == "layered_type":
        ghost_ko = slogan[0] if slogan else kicker
        return (f'<section class="ed-hero ed-dark ed-lt" style="background:{bg_layer}var(--dark)"><div class="ed-in" style="text-align:center;position:relative">'
                + f'<p class="ed-spaced">{_ed_esc(_ed_spaced(badge or " · ".join(t for t in [x.get("subject", ""), x.get("target", "")] if t)))}</p>'
                + f'<div class="ed-lt-stack"><p class="ed-lt-ko">{_ed_esc(ghost_ko)}</p><h1 class="ed-lt-en">{_ed_esc(en_line or wm)}</h1>'
                + (f'<p class="ed-lt-wm">{_ed_esc(wm)}</p>' if en_line else "") + '</div>'
                + (f'<p class="ed-ns-sub" style="margin:26px auto 0">{_ed_esc(sub)}</p>' if sub else "") + _btns() + '</div></section>')

    if v == "teaser":
        od = x.get("open_date") or ""
        return (f'<section class="ed-hero ed-dark ed-tz" style="background:{bg_layer}var(--dark)"><div class="ed-in" style="text-align:center;position:relative">'
                + f'<p class="ed-tz-badge">{_ed_esc(od) if od else "NEW COURSE"}</p>'
                + (f'<p class="ed-tz-k">{_ed_esc(kicker)}</p>' if kicker else "")
                + f'<h1 class="ed-wm ed-wm-white ed-tz-wm" style="font-size:{wm_size}">{_ed_esc(wm)}</h1>'
                + f'<p class="ed-tz-cs">COMING SOON</p>'
                + (f'<p class="ed-ns-sub" style="margin:22px auto 0">{_ed_esc(sub)}</p>' if sub else "")
                + '</div></section>')

    # wordmark_photo (기본)
    if photo:
        ph = (f'<img src="{photo}" alt="" style="width:min(520px,80%);display:block;margin:-30px auto 0;filter:grayscale(1) contrast(1.05);'
              f'-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent);mask-image:linear-gradient(180deg,#000 70%,transparent)">')
    elif kv and not hero_bg:
        ph = f'<img src="{kv}" alt="" style="width:min(420px,70%);display:block;margin:10px auto 0">'
    else:
        ph = '<div style="height:240px"></div>'
    ln = "".join(f'<p class="ed-note" style="top:{38 + i * 22}%">{_ed_esc(t)}</p>' for i, t in enumerate(notes[0::2]))
    rn = "".join(f'<p class="ed-note r" style="top:{44 + i * 22}%">{_ed_esc(t)}</p>' for i, t in enumerate(notes[1::2]))
    bg = f"background:{bg_layer}var(--dark);" if hero_bg else ""
    return (f'<section class="ed-hero ed-dark" style="{bg}text-align:center;padding:90px 24px 0;overflow:hidden">'
            f'<div class="ed-in" style="position:relative">'
            f'<h1 class="ed-wm ed-wm-silver" style="font-size:{wm_size};position:relative;z-index:2">{_ed_esc(wm)}</h1>'
            f'<p class="ed-spaced" style="position:relative;z-index:2;margin-top:6px">{_ed_esc(_ed_spaced(kicker))}</p>'
            + (f'<p class="ed-sub-l" style="position:relative;z-index:2">{_ed_esc(sub)}</p>' if sub else "")
            + f'{ln}{rn}{ph}</div></section>')

def ed_r_anchor_bar(navs):
    if not navs:
        return ""
    links = "".join(f'<a href="#{i}">{_ed_esc(l)}</a>' for i, l in navs)
    return f'<nav class="ed-anchor">{links}</nav>'

def ed_r_prologue(b, x):
    body = "".join(f"<p>{_ed_esc(t)}</p>" for t in (b.get("body") or []))
    img = _ed_img(x, "key_visual") or _ed_img(x, "texture")
    lay = b.get("layout") or "a"
    if lay == "b" and not img:
        lay = "a"                                   # 이미지가 없으면 가운데 정렬 텍스트형으로
    if lay == "c" and not (_ed_img(x, "texture") or _ed_img(x, "hero_bg")):
        lay = "a"
    head = (f'<div class="ed-script" style="font-size:34px;color:var(--accent);margin-bottom:-6px">{_ed_esc(b.get("script") or "Prologue")}</div>'
            f'<h2 class="ed-h" style="font-size:clamp(34px,4.4vw,56px);color:{"#fff" if lay == "c" else "var(--accent2)"}">{_ed_esc(b.get("title",""))}</h2>'
            f'<p class="ed-hsub">{_ed_esc(b.get("sub",""))}</p>')
    closing = f'<p class="ed-closing">{_ed_esc(b.get("closing"))}</p>' if b.get("closing") else ""
    if lay == "b":
        vis = (f'<div class="ed-prolog-img" style="background:url(\'{img}\') center/cover no-repeat"></div>' if img
               else f'<div class="ed-prolog-img" style="background:var(--dark);display:flex;align-items:center;justify-content:center">{_ed_motif_svg("#ffffff", x.get("motif",""))}</div>')
        return (f'<section class="ed-sec ed-alt ed-ov">{_ed_deco_word(x, pos="br")}<div class="ed-in ed-split" style="grid-template-columns:1fr 1.15fr;align-items:center">'
                f'{vis}<div style="text-align:left">{head}<div class="ed-body" style="margin-top:34px;text-align:left">{body}</div>'
                f'<div style="text-align:left">{closing}</div></div></div></section>')
    if lay == "c":
        bgimg = _ed_img(x, "texture") or _ed_img(x, "hero_bg")
        bg = (f"background:linear-gradient(180deg,rgba(0,0,0,.78),rgba(0,0,0,.88)),url('{bgimg}') center/cover no-repeat,var(--dark)" if bgimg
              else "background:var(--dark)")
        return (f'<section class="ed-sec ed-dark ed-ov" style="{bg};text-align:center;padding:150px 24px">{_ed_deco_word(x, pos="tl", dark=True)}'
                f'{_ed_deco_motif(x, "br", "#ffffff", .25)}<div class="ed-in" style="max-width:760px">'
                f'{head}<div class="ed-body" style="margin-top:44px">{body}</div>{closing}</div></section>')
    return (f'<section class="ed-sec ed-alt ed-ov" style="text-align:center">{_ed_deco_word(x, pos="tr")}<div class="ed-in" style="max-width:760px">'
            f'{head}<div class="ed-body" style="margin-top:44px">{body}</div>{closing}</div></section>')

def ed_r_index_tiles(b, x):
    tiles = [t for t in (b.get("tiles") or []) if str(t).strip()]
    tex = _ed_img(x, "texture")
    cells = "".join(
        f'<div class="ed-tile"' + (f' style="background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.75)),url(\'{tex}\') {int(i * 100 / max(len(tiles) - 1, 1))}% center/auto 100% no-repeat"' if tex else "")
        + f'><span>{i + 1:02d}</span><b>{_ed_esc(t)}</b></div>' for i, t in enumerate(tiles))
    return (f'<section class="ed-sec ed-dark"><div class="ed-in" style="text-align:center">'
            f'<p class="ed-eyebrow">{_ed_esc(b.get("eyebrow",""))}</p>'
            f'<h2 class="ed-h" style="color:#fff">{_ed_esc(b.get("title",""))}</h2><p class="ed-hsub">{_ed_esc(b.get("sub",""))}</p>'
            f'<div class="ed-tiles" style="grid-template-columns:repeat({min(max(len(tiles),1),7)},1fr)">{cells}</div></div></section>')

def ed_r_course_stages(b, x):
    out = ""
    for st_ in b.get("stages") or []:
        items = ""
        for it in st_.get("items") or []:
            items += ('<div class="ed-course">'
                      f'<div class="ed-course-l">'
                      + (f'<span class="ed-script" style="font-size:20px;color:var(--accent)">{_ed_esc(it.get("badge"))}</span><br>' if it.get("badge") else "")
                      + f'<b class="ed-serif-en">{_ed_esc(it.get("name",""))}</b></div>'
                      f'<div class="ed-course-r"><h4>{_ed_esc(it.get("title",""))}</h4><p>{_ed_esc(it.get("desc",""))}</p></div></div>')
        out += (f'<div class="ed-stage"><div class="ed-stage-h"><span>{_ed_esc(st_.get("no",""))}</span> {_ed_esc(st_.get("label",""))}</div>{items}</div>')
    return f'<section class="ed-sec ed-dark" style="padding-top:40px"><div class="ed-in ed-boxline">{out}</div></section>'

def ed_r_points(b, x):
    pts = b.get("points") or []
    lay = b.get("layout") or "a"
    title = (f'<h2 class="ed-h" style="text-align:center;font-size:clamp(34px,4.6vw,58px)"><span class="ed-serif-en ed-acc2">'
             f'{_ed_esc(b.get("title_en",""))}</span> {_ed_esc(b.get("title_ko",""))}</h2>')
    if lay == "b":
        cards = "".join(
            f'<div class="ed-pcard"><span class="ed-serif-en ed-plabel">{_ed_esc(p.get("label",""))}</span>'
            f'<div class="ed-pkw">「{_ed_esc(p.get("keyword",""))}」</div>'
            f'<p class="ed-pline" style="font-size:17px">{_ed_esc(p.get("line",""))}</p>'
            f'<p class="ed-pdesc" style="margin-top:10px">{_ed_esc(p.get("desc",""))}</p></div>' for p in pts)
        return (f'<section class="ed-sec ed-alt ed-ov">{_ed_deco_motif(x, "tr", "var(--accent)", .35, 460)}<div class="ed-in">{title}'
                f'<div class="ed-pcards" style="grid-template-columns:repeat({max(min(len(pts),3),1)},1fr)">{cards}</div></div></section>')
    if lay == "c":
        rows = "".join(
            f'<div class="ed-tl-row"><div class="ed-tl-no">{i + 1:02d}</div><div class="ed-tl-body">'
            f'<span class="ed-serif-en ed-plabel">{_ed_esc(p.get("label",""))}</span>'
            f'<div class="ed-pkw" style="margin:6px 0 8px">「{_ed_esc(p.get("keyword",""))}」<small>{_ed_esc(p.get("line",""))}</small></div>'
            f'<p class="ed-pdesc">{_ed_esc(p.get("desc",""))}</p></div></div>' for i, p in enumerate(pts))
        return (f'<section class="ed-sec ed-ov">{_ed_deco_word(x, pos="tr")}<div class="ed-in" style="max-width:880px">{title}'
                f'<div class="ed-tl">{rows}</div></div></section>')
    rows = ""
    for i, p in enumerate(pts):
        side = "l" if i % 2 == 0 else "r"
        kw = p.get("keyword", "")
        rows += (f'<div class="ed-point {side}"><div class="ed-orb"></div><div class="ed-point-t">'
                 f'<span class="ed-serif-en ed-plabel">{_ed_esc(p.get("label",""))}</span>'
                 f'<p class="ed-pdesc">{_ed_esc(p.get("desc",""))}</p>'
                 f'<p class="ed-pline">{_ed_esc(p.get("line",""))}' + (f' <span class="ed-acc">「{_ed_esc(kw)}」</span>' if kw else "") + '</p>'
                 '</div></div>')
    return f'<section class="ed-sec ed-alt ed-diag ed-ov"><div class="ed-in">{title}<div class="ed-points">{rows}</div></div></section>'

def ed_r_quote(b, x):
    lead = strip_hanja(str(b.get("lead", "")))
    lay = b.get("layout") or "a"
    body_items = [t for t in (b.get("body") or []) if str(t).strip()]
    if lay == "c":
        lis = "".join(f'<li><span class="ed-ck"></span>{_ed_esc(t)}</li>' for t in body_items)
        return (f'<section class="ed-sec ed-ov">{_ed_deco_motif(x, "bl", "var(--accent)", .22, 380)}'
                f'<div class="ed-in ed-split" style="grid-template-columns:1fr 1.1fr;align-items:center">'
                f'<div><span class="ed-pill">{_ed_esc(b.get("chapter",""))}</span>'
                f'<h2 class="ed-h" style="font-weight:600">{_ed_esc(b.get("title",""))}</h2>'
                f'<p class="ed-serif ed-acc" style="font-size:clamp(20px,2.2vw,28px);margin:22px 0 0;line-height:1.5">{_ed_esc(lead)}</p></div>'
                f'<div><ul class="ed-cklist">{lis}</ul>'
                + (f'<p class="ed-closing" style="text-align:left;font-size:17px">{_ed_esc(b.get("closing"))}</p>' if b.get("closing") else "")
                + '</div></div></section>')
    lead_html = (f'<span style="font-size:1.6em;font-weight:700">{_ed_esc(lead[:1])}</span>{_ed_esc(lead[1:])}' if lead else "")
    body = "".join(f"<p>{_ed_esc(t)}</p>" for t in body_items)
    dark = lay == "b"
    tex = _ed_img(x, "texture") if dark else ""
    sec_style = (f"text-align:center;background:linear-gradient(180deg,rgba(0,0,0,.72),rgba(0,0,0,.86)),url('{tex}') center/cover no-repeat,var(--dark)" if tex
                 else "text-align:center")
    return (f'<section class="ed-sec{" ed-dark" if dark else ""} ed-ov" style="{sec_style}">'
            + (_ed_deco_motif(x, "br", "#ffffff", .18, 480) if dark else "")
            + '<div class="ed-in" style="max-width:820px">'
            + _ed_head(b.get("chapter", ""), b.get("title", ""))
            + f'<div class="ed-quote"><span class="q l">&ldquo;</span><span class="q r">&rdquo;</span>'
            f'<p class="ed-serif" style="font-size:20px;margin:0 0 16px">{lead_html}</p><div class="ed-body">{body}</div>'
            + (f'<p class="ed-closing" style="font-size:17px">{_ed_esc(b.get("closing"))}</p>' if b.get("closing") else "")
            + '</div></div></section>')

def ed_r_three_col(b, x):
    items_ = b.get("items") or []
    tex = _ed_img(x, "texture")
    lay = b.get("layout") or "a"
    if not tex:
        lay = "b"                                   # 텍스처 이미지가 없으면 카드형만
    head = ((f'<span class="ed-pill">{_ed_esc(b.get("chapter",""))}</span>' if b.get("chapter") else "")
            + (f'<p class="ed-eyebrow2">{_ed_esc(b.get("title_en",""))}</p>' if b.get("title_en") else "")
            + f'<h2 class="ed-h">{_ed_esc(b.get("title_ko") or b.get("title_en",""))}</h2><div class="ed-rule"></div>')
    if lay == "c":
        rows = ""
        for i, it in enumerate(items_):
            pos = int(i * 100 / max(len(items_) - 1, 1))
            vis = (f'<div class="ed-zz-img" style="background:url(\'{tex}\') {pos}% center/cover no-repeat"></div>' if tex else
                   f'<div class="ed-zz-img" style="background:var(--dark);display:flex;align-items:center;justify-content:center">'
                   f'{_ed_motif_svg("#ffffff", x.get("motif",""), "70%", 260, .8)}</div>')
            txt = (f'<div class="ed-zz-t"><span class="ed-bignum2">{_ed_esc(it.get("no") or f"{i+1:02d}")}</span>'
                   f'<small>{_ed_esc(it.get("small",""))}</small><h4>{_ed_esc(it.get("title",""))}</h4><p>{_ed_esc(it.get("desc",""))}</p></div>')
            rows += f'<div class="ed-zz{" rev" if i % 2 else ""}">{vis}{txt}</div>'
        return (f'<section class="ed-sec ed-ov" style="text-align:center">{_ed_deco_word(x, pos="tl")}<div class="ed-in">{head}'
                f'<div class="ed-zzs">{rows}</div></div></section>')
    cards = lay == "b"
    out = ""
    for i, it in enumerate(items_):
        pos = int(i * 100 / max(len(items_) - 1, 1))
        bar = (f'<div class="ed-colbar ed-colimg" style="background:url(\'{tex}\') {pos}% center/auto 100% no-repeat"></div>' if tex
               else '<div class="ed-colbar"></div>')
        num = _ed_esc(it.get("no") or f"{i+1:02d}")
        if cards:
            out += (f'<div class="ed-col ed-colcard"><span class="ed-bignum2">{num}</span>'
                    f'<small>{_ed_esc(it.get("small",""))}</small><h4>{_ed_esc(it.get("title",""))}</h4>'
                    f'<p>{_ed_esc(it.get("desc",""))}</p></div>')
        else:
            out += (f'<div class="ed-col"><span class="ed-num">{num}</span>'
                    f'<small>{_ed_esc(it.get("small",""))}</small><h4>{_ed_esc(it.get("title",""))}</h4>'
                    f'{bar}<p>{_ed_esc(it.get("desc",""))}</p></div>')
    return (f'<section class="ed-sec{" ed-alt" if cards else ""} ed-ov" style="text-align:center">'
            + (_ed_deco_motif(x, "br", "var(--accent)", .25, 420) if cards else "")
            + f'<div class="ed-in">{head}<div class="ed-cols">{out}</div></div></section>')

def ed_r_statement(b, x):
    if b.get("layout") == "c":
        pre = b.get("pre") or ""
        return (f'<section class="ed-brk"><div class="ed-in"><p>'
                + (f'<b class="ed-brk-pre">{_ed_esc(pre)}</b>' if pre else "")
                + f'<span class="ed-brk-l">[</span><span class="ed-brk-t">{_ed_esc(b.get("line", ""))}</span><span class="ed-brk-l">]</span><b class="ed-brk-pre">!</b></p>'
                + (f'<small>{_ed_esc(b.get("sub"))}</small>' if b.get("sub") else "") + '</div></section>')
    dark = (b.get("layout") or "a") == "b"
    return (f'<section class="ed-sec ed-ov{" ed-dark" if dark else ""}" style="text-align:center;padding:130px 24px">'
            f'{_ed_deco_motif(x, "bl", "#ffffff" if dark else "var(--accent)", .3 if dark else .4, 560)}'
            f'{_ed_deco_motif(x, "tr", "#ffffff" if dark else "var(--accent)", .15 if dark else .2, 360)}'
            f'<div class="ed-in" style="max-width:860px"><div class="ed-stline"></div>'
            f'<h2 class="ed-h" style="font-size:clamp(28px,3.8vw,48px);font-weight:600;line-height:1.45">{_ed_esc(b.get("line",""))}</h2>'
            + (f'<p class="ed-hsub" style="font-size:18px;margin-top:20px">{_ed_esc(b.get("sub"))}</p>' if b.get("sub") else "")
            + '</div></section>')

def ed_r_balance(b, x):
    L, R = b.get("left") or {}, b.get("right") or {}
    def _pct(v):
        m = re.search(r"\d{1,3}", str(v or ""))
        return int(m.group(0)) if m else None
    lp, rp = _pct(L.get("pct")), _pct(R.get("pct"))
    if lp is None and rp is None:
        lp, rp = 50, 50
    lp = lp if lp is not None else 100 - rp
    rp = rp if rp is not None else 100 - lp
    def tags(ts, cls):
        return "".join(f'<span class="ed-bubble {cls}">{_ed_esc(t)}</span>' for t in (ts or []))
    show_pct = _pct(L.get("pct")) is not None
    return (f'<section class="ed-sec ed-alt" style="text-align:center;padding-bottom:0"><div class="ed-in" style="max-width:820px">'
            f'<span class="ed-pillfill">{_ed_esc(b.get("pill",""))}</span>'
            f'<h2 class="ed-h" style="font-weight:700">{_ed_esc(b.get("title",""))}</h2><p class="ed-hsub">{_ed_esc(b.get("sub",""))}</p>'
            f'<div class="ed-barlabels"><div><b class="ed-serif-en">{_ed_esc(L.get("name",""))}</b><small>{_ed_esc(L.get("sub",""))}</small></div>'
            f'<div style="text-align:right"><b class="ed-serif-en">{_ed_esc(R.get("name",""))}</b><small>{_ed_esc(R.get("sub",""))}</small></div></div>'
            f'<div class="ed-bar"><div style="width:{lp}%;background:var(--accent2)">{f"{lp}%" if show_pct else ""}</div>'
            f'<div style="width:{rp}%;background:var(--dark)">{f"{rp}%" if show_pct else ""}</div></div></div>'
            f'<div class="ed-halves"><div><h4>{_ed_esc(b.get("left_title",""))}</h4>{tags(b.get("left_tags"), "on")}</div>'
            f'<div class="dim"><h4>{_ed_esc(b.get("right_title",""))}</h4>{tags(b.get("right_tags"), "")}</div></div>'
            + (f'<div class="ed-conclusion ed-dark"><div class="ed-in" style="max-width:760px"><p>{_ed_esc(b.get("conclusion"))}</p></div></div>' if b.get("conclusion") else "")
            + '</section>')

def ed_r_combo(b, x):
    L, R = b.get("left") or {}, b.get("right") or {}
    def box(d, res):
        lis = "".join(f"<li>{_ed_esc(t)}</li>" for t in (d.get("items") or []))
        return (f'<div class="ed-combo-c"><div class="ed-combo-box"><span class="ed-tagfill">{_ed_esc(d.get("tag",""))}</span><ul>{lis}</ul></div>'
                f'<div class="ed-arrow"></div><p class="ed-combo-res">{_ed_esc(res)}</p></div>')
    return (f'<section class="ed-sec" style="text-align:center;padding-top:80px"><div class="ed-in" style="max-width:860px">'
            f'<div class="ed-bignum">{_ed_esc(b.get("no",""))}</div><h3 class="ed-h3">{_ed_esc(b.get("title",""))}</h3>'
            f'<div class="ed-combo">{box(L, b.get("left_result",""))}<div class="ed-plus">+</div>{box(R, b.get("right_result",""))}</div>'
            '</div></section>')

def ed_r_feature_stat(b, x):
    tags = "".join(f'<span class="ed-tagline">{_ed_esc(t)}</span>' for t in (b.get("tags") or []))
    feats = "".join(f'<div class="ed-feat"><div class="ed-feat-n">{k + 1:02d}</div><p><span>{_ed_esc(f.get("title",""))}</span><b>{_ed_esc(f.get("desc",""))}</b></p></div>'
                    for k, f in enumerate(b.get("features") or []))
    return (f'<section class="ed-sec" style="text-align:center;padding-top:80px"><div class="ed-in" style="max-width:860px">'
            f'<div class="ed-bignum">{_ed_esc(b.get("no",""))}</div><h3 class="ed-h3">{_ed_esc(b.get("title",""))}</h3>'
            f'<div class="ed-statbox">' + (f'<p class="ed-stat ed-serif-en">{_ed_esc(b.get("stat"))}</p>' if b.get("stat") else "")
            + f'<div>{tags}</div><p class="ed-hsub">{_ed_esc(b.get("caption",""))}</p></div>'
            + (f'<div class="ed-arrow" style="margin:0 auto"></div><p class="ed-bridge">{_ed_esc(b.get("bridge"))}</p>' if b.get("bridge") else "")
            + f'<div class="ed-feats">{feats}</div></div></section>')

def ed_r_manifesto(b, x):
    photo = x.get("photo")
    body = "".join(f"<p>{_ed_esc(t)}</p>" for t in (b.get("body") or []))
    ph = (f'<div class="ed-mani-ph" style="background:url(\'{photo}\') center top/contain no-repeat"></div>' if photo else "")
    return (f'<section class="ed-sec ed-alt" style="overflow:hidden"><div class="ed-in" style="position:relative">{ph}'
            f'<div style="max-width:{560 if photo else 820}px;position:relative;z-index:2">'
            f'<p class="ed-serif" style="color:var(--muted);font-size:20px;margin:0">{_ed_esc(b.get("kicker",""))}</p>'
            f'<h2 class="ed-h" style="margin-top:4px;font-weight:700">{_ed_esc(b.get("title",""))}</h2>'
            + (f'<div class="ed-darkbox">{_ed_esc(b.get("box"))}</div>' if b.get("box") else "")
            + f'<div class="ed-body" style="text-align:left">{body}</div>'
            + (f'<p class="ed-closing" style="text-align:left">{_ed_esc(b.get("closing"))}</p>' if b.get("closing") else "")
            + '</div></div></section>')

def _ed_safe_url(u: str) -> str:
    """https:// 로 시작하는 주소만 허용 (그 외는 빈 값)"""
    u = str(u or "").strip()
    return u if re.match(r"^https://[^\s\"'<>]+$", u) else ""

def ed_r_video(b, x):
    """[v16] 유튜브 링크가 있으면 실제 영상(지연 로딩), 없으면 SB 모드에서만 '영상 영역' 와이어 표시 — 가짜 재생 버튼 없음"""
    m = re.search(r"(?:youtu\.be/|v=|embed/|shorts/)([A-Za-z0-9_-]{11})", x.get("video") or "")
    if m:
        inner = (f'<iframe src="https://www.youtube.com/embed/{m.group(1)}" title="{_ehtml.escape(x.get("label", ""))} OT 영상" loading="lazy" '
                 'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen '
                 'style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe>')
    elif x.get("sb"):
        inner = ('<div class="ed-wire"><b>OT 영상 영역 · 16:9</b><span>사이드바 › 🎬 OT 영상에 유튜브 링크를 넣으면 실제 영상이 들어갑니다</span></div>')
    else:
        return ""
    return (f'<section class="ed-sec" style="text-align:center"><div class="ed-in" style="max-width:860px">'
            + _ed_head(b.get("chapter", ""), b.get("title", ""))
            + f'<div class="ed-video" style="position:relative;aspect-ratio:16/9;height:auto">{inner}</div></div></section>')

def ed_r_marquee(b, x):
    """[v16] 가로로 흐르는 키워드 띠"""
    words = [str(w).strip() for w in (b.get("words") or []) if str(w).strip()]
    if not words:
        kit_words = [x.get("concept_en", ""), x.get("label", "")]
        words = [w for w in kit_words if w]
    if not words:
        return ""
    unit = "".join(f'<span>{_ed_esc(w)}</span><i>✦</i>' for w in words)
    return (f'<div class="ed-mq" aria-hidden="true"><div class="ed-mq-t">{unit * 4}</div></div>')

def ed_r_lineup(b, x):
    imgs = x.get("books") or ([_ed_img(x, "key_visual")] if _ed_img(x, "key_visual") else [])
    books = b.get("books") or []
    img_html = ("".join(f'<img src="{s}" alt="">' for s in imgs[:3]) if imgs else "")
    labels = "".join(f'<div class="ed-bk"><span class="ed-tagfill">{_ed_esc(bk.get("name",""))}</span>'
                     + "".join(f"<p>{_ed_esc(t)}</p>" for t in (bk.get("items") or [])) + "</div>" for bk in books)
    struct = "".join(f'<div class="ed-struct"><span class="ed-serif-en ed-acc-l">{_ed_esc(s.get("no",""))}</span>'
                     f'<div><b class="ed-serif-en">{_ed_esc(s.get("name",""))}</b><p>{_ed_esc(s.get("desc",""))}</p></div></div>'
                     for s in (b.get("structure") or []))
    return (f'<section class="ed-sec ed-dark"><div class="ed-in" style="text-align:center;max-width:860px">'
            + (f'<span class="ed-pill">{_ed_esc(b.get("chapter",""))}</span>' if b.get("chapter") else "")
            + (f'<p class="ed-eyebrow2">{_ed_esc(b.get("title_en",""))}</p>' if b.get("title_en") else "")
            + f'<h2 class="ed-h">{_ed_esc(b.get("title_ko") or b.get("title_en",""))}</h2><div class="ed-rule"></div>'
            f'<div class="ed-lineup"><h4 class="ed-lh">교재 라인업</h4>'
            + (f'<div class="ed-bookimgs">{img_html}</div>' if img_html else "")
            + f'<div class="ed-bks" style="grid-template-columns:repeat({max(min(len(books),3),1)},1fr)">{labels}</div>'
            + (f'<h4 class="ed-lh" style="margin-top:56px">교재 구성</h4><div class="ed-structs">{struct}</div>' if struct else "")
            + '</div></div></section>')

def _ed_won(v) -> str:
    """48000 → 48,000원 (이미 쉼표·원이 있으면 그대로)"""
    t = str(v or "").strip()
    return f"{int(t):,}원" if re.fullmatch(r"\d{4,}", t) else t

def ed_r_target(b, x):
    """[v15] 수강 대상 — 이런 학생에게 (체크 카드)"""
    items = [it for it in (b.get("checks") or []) if it]
    cards = ""
    for it in items:
        t, d = (it.get("title", ""), it.get("desc", "")) if isinstance(it, dict) else (str(it), "")
        cards += (f'<div class="ed-tg-c"><div class="ed-tg-ck">✓</div><div><b>{_ed_esc(t)}</b>'
                  + (f'<span>{_ed_esc(d)}</span>' if d else "") + '</div></div>')
    return (f'<section class="ed-sec ed-alt ed-ov">{_ed_deco_motif(x, "bl", "var(--accent)", .35, 460)}<div class="ed-in">'
            + _ed_head(b.get("chapter", ""), b.get("title") or "이런 학생에게 추천합니다", b.get("sub", ""))
            + f'<div class="ed-tg">{cards}</div>'
            + (f'<p class="ed-closing" style="text-align:center">{_ed_esc(b.get("closing"))}</p>' if b.get("closing") else "")
            + '</div></section>')

def ed_r_quick_nav(b, x):
    """[v17] 히어로 아래 바로가기 카드 — 켜진 섹션 중 앞쪽 4개"""
    if b.get("layout") == "b":                       # 오른쪽 떠 있는 메뉴
        navs = list(x.get("navs") or [])[:6]
        if len(navs) < 2:
            return ""
        return ('<nav class="ed-fm" aria-label="빠른 이동">' + "".join(f'<a href="#{i}">{_ed_esc(l)}</a>' for i, l in navs)
                + '<a href="#" class="ed-fm-top" aria-label="맨 위로">TOP ↑</a></nav>')
    navs = [(i, l) for i, l in (x.get("navs") or [])][:4]
    if len(navs) < 2:
        return ""
    cards = "".join(f'<a class="ed-qn-c" href="#{i}"><em>{k + 1:02d}</em><b>{_ed_esc(l)}</b><i>→</i></a>' for k, (i, l) in enumerate(navs))
    return f'<div class="ed-qn"><div class="ed-in ed-qn-g">{cards}</div></div>'

def _ed_lines(key: str) -> list:
    return [t.strip() for t in str(st.session_state.get(key) or "").splitlines() if t.strip()]

def ed_r_credentials(b, x):
    items = x.get("career") or []
    if not items:
        return ""
    if b.get("layout") == "b":                       # 연도 타임라인 — '2020 서울대 …' 처럼 연도로 시작하는 줄
        rows = ""
        for t in items:
            m_ = re.match(r"^\s*(\d{4}(?:\.\d{1,2})?)\s*[.:·-]?\s*(.+)$", t)
            yr, tx = (m_.group(1), m_.group(2)) if m_ else ("", t)
            rows += f'<li><em>{_ed_esc(yr) or "—"}</em><span>{_ed_esc(tx)}</span></li>'
        ph = x.get("photo")
        return (f'<section class="ed-sec ed-dark ed-cr"><div class="ed-in ed-cr-g"><div>'
                + _ed_head("", b.get("title") or (x.get("inst", "") + " 선생님"), b.get("sub", ""))
                + f'<ul class="ed-yr">{rows}</ul></div>' + (f'<img src="{ph}" alt="" class="ed-cr-ph" style="filter:grayscale(1)">' if ph else "")
                + '</div></section>')
    rot = "".join(f'<li style="--d:{k * 3}s;--n:{len(items) * 3}s">{_ed_esc(t)}</li>' for k, t in enumerate(items))
    lst = "".join(f'<li><em>{k + 1:02d}</em>{_ed_esc(t)}</li>' for k, t in enumerate(items))
    ph = x.get("photo")
    return (f'<section class="ed-sec ed-dark ed-cr"><div class="ed-in ed-cr-g"><div>'
            + _ed_head("", b.get("title") or (x.get("inst", "") + " 선생님"), b.get("sub", ""))
            + f'<ul class="ed-cr-rot" aria-hidden="true">{rot}</ul><ul class="ed-cr-list">{lst}</ul></div>'
            + (f'<img src="{ph}" alt="" class="ed-cr-ph">' if ph else "") + '</div></section>')

def ed_r_stats(b, x):
    rows = x.get("stats") or []
    if not rows:
        return ""
    if b.get("layout") == "b":                       # 흐르는 띠 + 가운데 강조
        unit = "".join(f'<div class="ed-sb-i{" hi" if k == len(rows) // 2 else ""}"><p><b>{_ed_esc(r[0])}</b><small>{_ed_esc(r[1])}</small></p><span>{_ed_esc(r[2])}</span></div>'
                       for k, r in enumerate(rows[:10]))
        return (f'<section class="ed-sec" style="padding-left:0;padding-right:0"><div class="ed-in">' + _ed_head("", b.get("title", ""), b.get("sub", ""))
                + f'</div><div class="ed-sb"><div class="ed-sb-t">{unit * 3}</div></div></section>')
    cards = ""
    for r in rows[:8]:
        num = re.sub(r"[^\d.]", "", r[0]) or r[0]
        cards += (f'<div class="ed-st-c"><p class="ed-st-n"><span data-count="{_ehtml.escape(num)}">{_ed_esc(r[0])}</span><small>{_ed_esc(r[1])}</small></p>'
                  f'<p class="ed-st-d">{_ed_esc(r[2])}</p></div>')
    return (f'<section class="ed-sec ed-alt"><div class="ed-in">' + _ed_head("", b.get("title", ""), b.get("sub", ""))
            + f'<div class="ed-st-g">{cards}</div></div></section>')

def ed_r_flow(b, x):
    steps = [s_ for s_ in (b.get("steps") or []) if isinstance(s_, dict)][:4]
    if not steps:
        return ""
    st_html = ""
    for k, s_ in enumerate(steps):
        st_html += (f'<div class="ed-fl-s"><span class="ed-fl-no">STEP {k + 1:02d}</span><b>{_ed_esc(s_.get("label", ""))}</b>'
                    f'<p>{_ed_esc(s_.get("desc", ""))}</p></div>')
        if k < len(steps) - 1:
            st_html += '<div class="ed-fl-ar" aria-hidden="true"><i></i></div>'
    return (f'<section class="ed-sec ed-ov">{_ed_deco_motif(x, "tr", "var(--accent)", .3, 420)}<div class="ed-in">'
            + _ed_head(b.get("chapter", ""), b.get("title", ""), b.get("sub", ""))
            + f'<div class="ed-fl">{st_html}</div>'
            + (f'<p class="ed-fl-r">{_ed_esc(b.get("result"))}</p>' if b.get("result") else "") + '</div></section>')

def ed_r_reviews(b, x):
    revs = x.get("reviews") or []
    if not revs:
        return ""
    lay = b.get("layout") or "a"
    if lay == "b":                                    # 말풍선 벽 (떠다니는 짧은 반응)
        bubs = ""
        for k, (course, name, txt) in enumerate(revs[:16]):
            short = re.split(r"(?<=[.!?])\s", txt, 1)[0][:40]
            bubs += f'<span class="ed-bw-b{" hl" if k % 3 == 1 else ""}" style="--dl:{(k % 5) * .6}s">{_ed_esc(short)}</span>'
        return (f'<section class="ed-sec ed-dark ed-bw" style="background:linear-gradient(180deg,var(--accent2),var(--accent))"><div class="ed-in">'
                + _ed_head(b.get("chapter", ""), b.get("title", ""), b.get("sub", "")) + f'<div class="ed-bw-wall">{bubs}</div></div></section>')
    if lay == "c":                                    # 별점 카드 띠
        unit = "".join(f'<div class="ed-sr-c"><p class="ed-sr-s">★★★★★</p><p>{_ed_esc(txt[:70])}</p><small>{_ed_esc(name)}</small></div>'
                       for course, name, txt in revs[:12])
        return (f'<section class="ed-sec ed-alt" style="padding-left:0;padding-right:0"><div class="ed-in">'
                + _ed_head(b.get("chapter", ""), b.get("title", ""), b.get("sub", "")) + f'</div><div class="ed-sb"><div class="ed-sb-t" style="animation-duration:60s">{unit * 2}</div></div></section>')
    cards = ""
    for course, name, txt in revs[:12]:
        head = re.split(r"(?<=[.!?。])\s|\n", txt, 1)[0][:34]
        cards += (f'<article class="ed-rv-c"><p class="ed-rv-h">“{_ed_esc(head)}”</p><p class="ed-rv-b">{_ed_esc(txt)}</p>'
                  f'<p class="ed-rv-m"><span>{_ed_esc(course)}</span>{_ed_esc(name)}</p></article>')
    return (f'<section class="ed-sec ed-dark"><div class="ed-in">' + _ed_head(b.get("chapter", ""), b.get("title", ""), b.get("sub", ""))
            + f'<div class="ed-rv-wrap"><button class="ed-rv-btn prev" type="button" aria-label="이전 후기">‹</button>'
            + f'<div class="ed-rv-track" tabindex="0">{cards}</div>'
            + '<button class="ed-rv-btn next" type="button" aria-label="다음 후기">›</button></div></div></section>')

def ed_r_cascade(b, x):
    pairs = [p_ for p_ in (b.get("pairs") or []) if isinstance(p_, dict)][:3]
    if not pairs:
        return ""
    cols = ""
    for k, p_ in enumerate(pairs):
        cols += (f'<div class="ed-cs-col" style="--k:{k}"><div class="ed-cs-w"><em>{k + 1:02d}</em><p>{_ed_esc(p_.get("worry", ""))}</p></div>'
                 f'<div class="ed-cs-ar" aria-hidden="true"></div><div class="ed-cs-f"><span>{_ed_esc(p_.get("tag", ""))}</span>'
                 f'<p>{_ed_esc(p_.get("fix", ""))}</p></div></div>')
    return (f'<section class="ed-sec ed-dark"><div class="ed-in">'
            + (f'<p class="ed-cs-pre">{_ed_esc(b.get("pre"))}</p>' if b.get("pre") else "")
            + _ed_head(b.get("chapter", ""), b.get("title", "")) + f'<div class="ed-cs">{cols}</div></div></section>')

def ed_r_orbit(b, x):
    bs = [q for q in (b.get("badges") or []) if isinstance(q, dict)][:3]
    if not bs:
        return ""
    pos = ["tl", "tr", "bl"]
    badges = "".join(f'<div class="ed-ob-b {pos[k]}"><small>{_ed_esc(q.get("small", ""))}</small><b>{_ed_esc(q.get("big", ""))}</b></div>' for k, q in enumerate(bs))
    ph = x.get("photo") or (x.get("books") or [None])[0] or _ed_img(x, "key_visual")
    if not ph and not x.get("sb"):
        return ""
    return (f'<section class="ed-sec"><div class="ed-in"><div class="ed-ob"><svg class="ed-ob-ring" viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="170"/></svg>'
            + (f'<img src="{ph}" alt="">' if ph else '<div class="ed-ob-empty"></div>') + badges + '</div>'
            + f'<p class="ed-ob-t">{_ed_esc(b.get("title", ""))}</p></div></section>')

def ed_r_letter(b, x):
    body = [t for t in (b.get("body") or []) if str(t).strip()]
    if not body:
        return ""
    paras = "".join(f"<p>{_ed_esc(t)}</p>" for t in body)
    return (f'<section class="ed-sec ed-dark ed-lt2" style="background:radial-gradient(80% 60% at 50% 0%,color-mix(in srgb,var(--accent) 40%,transparent),transparent 70%),var(--dark)">'
            f'<div class="ed-in" style="max-width:720px;text-align:center">' + _ed_head("", b.get("title", ""))
            + f'<div class="ed-lt2-b">{paras}</div>' + (f'<p class="ed-lt2-last">{_ed_esc(b.get("last"))}</p>' if b.get("last") else "")
            + (f'<p class="ed-lt2-sign">{_ed_esc(x.get("inst") or "")}</p>' if x.get("inst") else "") + '</div></section>')

def ed_r_closing(b, x):
    anchors = x.get("anchors") or {}
    bs = []
    if anchors.get("video"):
        bs.append((f"#{anchors['video']}", "OT 다시 보기"))
    if anchors.get("pass_box"):
        bs.append((f"#{anchors['pass_box']}", "수강 신청하기"))
    hero_bg = _ed_img(x, "hero_bg")
    bg = f"background:linear-gradient(180deg,rgba(0,0,0,.72),rgba(0,0,0,.86)),url('{hero_bg}') center/cover fixed,var(--dark);" if hero_bg else ""
    return (f'<section class="ed-sec ed-dark ed-cl" style="{bg}"><div class="ed-in" style="text-align:center">'
            + (f'<p class="ed-cl-en">{_ed_esc(b.get("en"))}</p>' if b.get("en") else "")
            + f'<h2 class="ed-cl-h">{_ed_esc(b.get("title", ""))}</h2>'
            + (f'<p class="ed-ns-sub" style="margin:18px auto 0">{_ed_esc(b.get("sub"))}</p>' if b.get("sub") else "")
            + ('<div class="ed-hbtns" style="justify-content:center">' + "".join(f'<a class="ed-hbtn {"fill" if k else "ghost"}" href="{h}">{_ed_esc(t)}</a>' for k, (h, t) in enumerate(bs)) + '</div>' if bs else "")
            + '</div></section>')

def ed_r_pass_box(b, x):
    p = x.get("pass") or {}
    if not (p.get("name") or p.get("price")) and not x.get("sb"):
        return ""                                 # 구매 정보가 없으면 실제 시안에서는 숨김
    name = p.get("name") or "[상품명 입력]"
    inc = [t for t in (p.get("includes") or "").splitlines() if t.strip()]
    orig, price, disc = _ed_won(p.get("orig", "")), _ed_won(p.get("price", "")), str(p.get("disc", "") or "").strip()
    if re.fullmatch(r"\d+(\.\d+)?", disc):
        disc += "%"
    img = (x.get("books") or [None])[0]
    lis = "".join(f"<li>{_ed_esc(t)}</li>" for t in inc) or "<li>[구성 입력]</li>"
    return (f'<section class="ed-sec" style="text-align:center"><div class="ed-in" style="max-width:860px">'
            f'<h2 class="ed-h ed-en" style="font-size:clamp(30px,3.6vw,44px)">{_ed_esc(b.get("title") or name)}</h2><div class="ed-rule"></div>'
            f'<div class="ed-pass"><div class="ed-pass-top"><div style="text-align:left"><h4>{_ed_esc(name)}</h4><ul>{lis}</ul></div>'
            + (f'<img src="{img}" alt="" style="max-height:170px">' if img else "")
            + '</div><div class="ed-pass-bot"><div class="ed-price">'
            + (f'<span class="ed-disc">{_ed_esc(disc)}</span>' if disc else "")
            + (f'<s>{_ed_esc(orig)}</s>' if orig else "")
            + f'<b>{_ed_esc(price or "[판매가 입력]")}</b></div>'
            + (f'<a class="ed-buy" href="{_ehtml.escape(_ed_safe_url(p.get("link")))}" data-cta="purchase">구매하기</a>' if _ed_safe_url(p.get("link"))
               else '<span class="ed-buy ed-buy-off" title="구매 링크 미입력">구매 링크 입력 필요</span>')
            + '</div></div>'
            + (f'<p class="ed-hsub" style="font-size:13px">{_ed_esc(p.get("note"))}</p>' if p.get("note") else "")
            + '</div></section>')

def ed_r_benefit(b, x):
    rows = [r for r in (b.get("rows") or []) if isinstance(r, (list, tuple)) and len(r) >= 2]
    lis = "".join(f'<li><b>{_ed_esc(k)}</b> : {_ed_esc(v)}</li>' for k, v in rows)
    img = (x.get("books") or [None, None])[-1] if x.get("books") else None
    return (f'<section class="ed-sec" style="background:var(--accent2);color:#fff;--ink:#fff;--muted:rgba(255,255,255,.75)">'
            f'<div class="ed-in" style="text-align:center;max-width:820px"><p class="ed-eyebrow" style="color:#fff">BENEFIT</p>'
            f'<h2 class="ed-h" style="color:#fff">{_ed_esc(b.get("title",""))}</h2>'
            f'<div class="ed-benefit">' + (f'<img src="{img}" alt="">' if img else "") + f'<ul>{lis}</ul></div></div></section>')

def ed_r_faq(b, x):
    items = x.get("faq") or []
    if not items:
        return ""
    qa = "".join(f'<details style="border-bottom:1px solid var(--line);padding:16px 0"><summary style="cursor:pointer;font-weight:700">Q. {_ed_esc(q)}</summary>'
                 f'<p style="color:var(--muted);margin:12px 0 0;line-height:1.7">{_ed_esc(a)}</p></details>' for q, a in items[:12])
    return (f'<section class="ed-sec"><div class="ed-in" style="max-width:820px">{_ed_head("FAQ", b.get("title") or "자주 묻는 질문", b.get("sub", ""))}'
            f'<div style="text-align:left">{qa}</div></div></section>')

def ed_r_notice(x):
    items = [t.strip(" -•") for t in (x.get("notice") or "").splitlines() if t.strip()]
    if not items:
        return ""
    return ('<section class="ed-notice"><div class="ed-in"><h4>ⓘ 유의사항</h4><ul>'
            + "".join(f"<li>{_ehtml.escape(t)}</li>" for t in items) + "</ul></div></section>")

ED_RENDERERS = {
    "faq": ed_r_faq, "notice": lambda b, x: ed_r_notice(x),
    "quick_nav": ed_r_quick_nav, "credentials": ed_r_credentials, "stats": ed_r_stats, "flow": ed_r_flow,
    "reviews": ed_r_reviews, "closing": ed_r_closing,
    "cascade": ed_r_cascade, "orbit": ed_r_orbit, "letter": ed_r_letter,
    "target": ed_r_target,
    "marquee": ed_r_marquee,
    "hero": ed_r_hero, "prologue": ed_r_prologue, "index_tiles": ed_r_index_tiles, "course_stages": ed_r_course_stages,
    "points": ed_r_points, "statement": ed_r_statement, "quote": ed_r_quote, "three_col": ed_r_three_col, "balance": ed_r_balance, "combo": ed_r_combo,
    "feature_stat": ed_r_feature_stat, "manifesto": ed_r_manifesto, "video": ed_r_video, "lineup": ed_r_lineup,
    "pass_box": ed_r_pass_box, "benefit": ed_r_benefit,
}

def ed_css(pk: dict) -> str:
    def _mix(h, r, base="#FFFFFF"):
        return _feat_mix(h, r, base)
    return f"""
:root{{--dark:{pk['dark']};--alt:{pk['alt']};--accent:{pk['accent']};--accent2:{pk['accent2']};--accent-light:{_mix(pk['accent'],.55)};
--ink:#1E2228;--muted:#6B7280;--line:#D9DCE1;--line-strong:#B8BDC6;
--sans:'Pretendard Variable',Pretendard,-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;--ko:var(--sans);--en:{pk['en']},var(--sans);--head:{"'Noto Serif KR',serif" if pk.get('head') == 'serif' else 'var(--sans)'};--hw:{600 if pk.get('head') == 'serif' else 800};--pop:{pk.get('pop') or pk['accent']};--hls:{'-.02em' if pk.get('head') == 'serif' else '-.03em'}}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;font-family:var(--sans);color:var(--ink);background:#fff;-webkit-font-smoothing:antialiased;word-break:keep-all}}
.ed-in{{max-width:1000px;margin:0 auto;position:relative}}
.ed-sec{{padding:120px 24px;position:relative;background:#fff;color:var(--ink)}}
.ed-alt{{background:var(--alt)}}
.ed-dark{{background:var(--dark);color:#fff;--ink:#F4F5F7;--muted:rgba(255,255,255,.6);--line:rgba(255,255,255,.18);--line-strong:rgba(255,255,255,.35)}}
.ed-head{{text-align:center;margin-bottom:48px}}
.ed-pill{{display:inline-block;border:1px solid var(--line-strong);padding:5px 14px;font-family:var(--ko);font-size:12.5px;color:var(--muted);margin-bottom:6px}}
.ed-pillfill{{display:inline-block;background:var(--accent2);color:#fff;font-size:11px;letter-spacing:.12em;font-weight:700;padding:7px 18px;border-radius:99px}}
.ed-h{{font-family:var(--ko);font-weight:500;font-size:clamp(28px,3.6vw,44px);line-height:1.35;letter-spacing:-.02em;margin:14px 0 0;color:var(--ink)}}
.ed-en{{font-family:var(--en);letter-spacing:0}}
.ed-h3{{font-family:var(--ko);font-weight:500;font-size:clamp(22px,2.6vw,30px);color:var(--accent2);margin:4px 0 30px}}
.ed-hsub{{color:var(--muted);font-size:15.5px;margin:10px 0 0;line-height:1.7}}
.ed-rule{{height:1px;background:var(--line);max-width:620px;margin:26px auto 0}}
.ed-serif{{font-family:var(--ko)}}.ed-serif-en{{font-family:var(--en)}}
.ed-script{{font-family:var(--en);font-weight:600;letter-spacing:.02em}}
.ed-acc{{color:var(--accent)}}.ed-acc2{{color:var(--accent)}}.ed-acc-l{{color:var(--accent-light)}}
.ed-eyebrow{{font-family:var(--en);font-size:15px;letter-spacing:.04em;color:var(--muted);margin:0}}
.ed-body p{{font-family:var(--sans);font-weight:400;font-size:16px;line-height:1.75;color:var(--muted);margin:0 0 18px}}
.ed-closing{{font-family:var(--ko);font-weight:700;font-size:19px;color:var(--ink);margin-top:28px}}
/* hero */
.ed-hero{{position:relative;padding:100px 24px}}
.ed-wm{{font-family:var(--en);font-weight:600;line-height:.95;margin:0;letter-spacing:-.01em}}
.ed-wm-silver{{background:linear-gradient(180deg,#FFFFFF 0%,#D9DBE0 45%,#8C9099 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.ed-wm-white{{color:#fff}}
.ed-wm-fade{{background:linear-gradient(180deg,#FFFFFF 10%,rgba(255,255,255,.55) 70%,rgba(255,255,255,.15));-webkit-background-clip:text;background-clip:text;color:transparent}}
.ed-spaced{{font-family:var(--ko);font-size:clamp(14px,1.5vw,19px);letter-spacing:.42em;color:rgba(255,255,255,.82);margin:0}}
.ed-sub-l{{font-family:var(--ko);color:rgba(255,255,255,.7);font-size:16px;margin:16px 0 0}}
.ed-note{{position:absolute;left:0;max-width:220px;text-align:left;font-family:var(--ko);font-size:13.5px;color:rgba(255,255,255,.72);z-index:2;line-height:1.6}}
.ed-note.r{{left:auto;right:0;text-align:right}}
.ed-corner{{position:absolute;font-family:var(--en);font-size:13px;letter-spacing:.08em;color:rgba(255,255,255,.65);text-transform:uppercase}}
.ed-corner.tl{{top:28px;left:40px}}.ed-corner.tr{{top:28px;right:40px}}.ed-corner.ml{{top:46%;left:40px}}.ed-corner.mr{{top:46%;right:40px}}
.ed-split{{display:grid;grid-template-columns:1fr 1.2fr;gap:40px;align-items:center}}
.ed-frame{{height:clamp(220px,32vw,330px);border-radius:14px;position:relative;overflow:hidden;filter:grayscale(.15)}}
.ed-band{{position:absolute;left:0;right:0;bottom:22%;background:color-mix(in srgb,var(--accent) 72%,transparent);color:#fff;font-family:var(--ko);font-size:clamp(16px,2vw,24px);padding:10px;letter-spacing:.3em}}
.ed-herobody p{{font-family:var(--ko);color:rgba(255,255,255,.75);font-size:15.5px;margin:6px 0}}
.ed-anchor{{display:flex;position:sticky;top:0;z-index:100;background:color-mix(in srgb,var(--accent2) 88%,transparent);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);overflow-x:auto;scrollbar-width:none}}.ed-anchor::-webkit-scrollbar{{display:none}}
.ed-anchor a{{flex:1 0 auto;min-width:96px;white-space:nowrap;text-align:center;color:#fff;text-decoration:none;font-family:var(--sans);font-weight:600;font-size:15px;padding:18px 14px;border-right:1px solid rgba(255,255,255,.18)}}
.ed-anchor a:last-child{{border-right:0}}.ed-anchor a:hover{{background:rgba(255,255,255,.08)}}
/* tiles & courses */
.ed-tiles{{display:grid;gap:4px;margin-top:44px}}
.ed-tile{{background:linear-gradient(180deg,#2a2d33,#16181c);border-top:2px solid var(--accent);padding:14px 10px 40px;text-align:left}}
.ed-tile span{{font-family:var(--en);font-size:13px;color:var(--muted)}}.ed-tile b{{display:block;font-family:var(--en);font-weight:500;font-size:13.5px;margin-top:8px;color:#fff}}
.ed-boxline{{border:1px solid var(--line);padding:40px 48px}}
.ed-stage{{margin-bottom:48px}}.ed-stage:last-child{{margin-bottom:0}}
.ed-stage-h{{text-align:center;font-family:var(--ko);font-size:24px;color:#fff;padding-bottom:16px;border-bottom:1px solid var(--line);margin-bottom:28px}}
.ed-stage-h span{{font-family:var(--en)}}
.ed-course{{display:grid;grid-template-columns:1fr 1.4fr;gap:28px;align-items:center;padding:16px 0}}
.ed-course-l{{text-align:center}}.ed-course-l b{{font-size:clamp(22px,2.6vw,32px);font-weight:600;color:#fff}}
.ed-course-r h4{{font-family:var(--ko);font-size:18px;margin:0 0 6px;color:#fff}}.ed-course-r p{{margin:0;color:var(--muted);font-size:14.5px;line-height:1.7}}
/* points */
.ed-diag{{background:linear-gradient(160deg,transparent 49.8%,var(--line-strong) 50%,transparent 50.2%),var(--alt)}}
.ed-points{{margin-top:60px}}
.ed-point{{display:flex;align-items:center;gap:22px;margin:0 0 56px;width:78%}}
.ed-point.r{{margin-left:auto;flex-direction:row-reverse;text-align:right}}
.ed-orb{{flex:0 0 58px;height:58px;border-radius:50%;background:radial-gradient(circle at 30% 30%,#fff,var(--accent-light) 60%,var(--accent));box-shadow:0 8px 18px rgba(0,0,0,.08)}}
.ed-plabel{{color:var(--accent);font-size:19px}}
.ed-pdesc{{margin:6px 0 4px;color:var(--muted);font-size:14.5px;line-height:1.6}}
.ed-pline{{margin:0;font-family:var(--ko);font-size:clamp(17px,1.8vw,21px);color:var(--accent2);font-weight:600}}
/* quote, cols */
.ed-quote{{position:relative;padding:10px 60px}}
.ed-quote .q{{position:absolute;top:-30px;font-family:Georgia,serif;font-size:110px;color:var(--line-strong);line-height:1}}
.ed-quote .q.l{{left:0}}.ed-quote .q.r{{right:0}}
.ed-cols{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:56px;text-align:left}}
.ed-num{{font-family:var(--en);font-size:22px;color:var(--ink)}}
.ed-col small{{display:block;color:var(--muted);font-size:12px;margin:6px 0 2px}}
.ed-col h4{{font-family:var(--ko);font-size:22px;font-weight:500;margin:0 0 14px}}
.ed-colbar{{height:2px;background:linear-gradient(90deg,var(--accent),transparent);margin-bottom:14px}}
.ed-col p{{color:var(--muted);font-size:14px;line-height:1.7;margin:0}}
.ed-colimg{{height:110px!important;opacity:1}}
.ed-colcard{{background:#fff;border:1px solid var(--line);border-top:3px solid var(--accent);padding:30px 26px}}
.ed-bignum2{{display:block;font-family:var(--en);font-size:46px;color:var(--accent);line-height:1;margin-bottom:10px}}
.ed-hero-notes{{display:flex;justify-content:center;gap:34px;flex-wrap:wrap;margin-top:56px}}
.ed-hero-notes span{{font-family:var(--ko);font-size:14px;color:rgba(255,255,255,.7);padding-top:12px;border-top:1px solid rgba(255,255,255,.3);max-width:220px}}
.ed-prolog-img{{min-height:440px;border-radius:4px;overflow:hidden}}
.ed-pcards{{display:grid;gap:18px;margin-top:56px}}
.ed-pcard{{background:#fff;padding:34px 28px;border-bottom:3px solid var(--accent);text-align:left}}
.ed-pkw{{font-family:var(--ko);font-size:clamp(28px,3vw,38px);font-weight:600;color:var(--accent2);margin:10px 0 14px}}
.ed-ov{{overflow:hidden}}
.ed-deco{{position:absolute;z-index:0;pointer-events:none;line-height:0}}
.ed-deco-word{{position:absolute;z-index:0;pointer-events:none;font-family:var(--en);font-weight:600;font-size:clamp(110px,17vw,230px);line-height:1;
  color:transparent;-webkit-text-stroke:1px var(--line-strong);opacity:.55;letter-spacing:-.02em;white-space:nowrap}}
.ed-deco-word.on-dark{{-webkit-text-stroke:1px rgba(255,255,255,.16);opacity:1}}
.ed-sec>.ed-in,.ed-hero>.ed-in{{z-index:1}}
.ed-pkw small{{display:block;font-size:16px;font-weight:500;color:var(--ink);margin-top:6px}}
.ed-tl{{margin-top:56px;border-left:2px solid var(--accent);padding-left:0}}
.ed-tl-row{{display:grid;grid-template-columns:120px 1fr;gap:10px;padding:26px 0 26px 0;border-bottom:1px solid var(--line);text-align:left}}
.ed-tl-no{{font-family:var(--en);font-size:56px;line-height:1;color:transparent;-webkit-text-stroke:1.2px var(--accent);padding-left:28px}}
.ed-cklist{{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}}
.ed-cklist li{{display:flex;gap:14px;align-items:flex-start;padding:20px 4px;border-bottom:1px solid var(--line);font-family:var(--ko);font-size:18px;color:var(--ink);line-height:1.55}}
.ed-ck{{flex:0 0 22px;height:22px;border-radius:50%;border:1.5px solid var(--accent);position:relative;margin-top:3px}}
.ed-ck:after{{content:'';position:absolute;left:6px;top:3px;width:6px;height:10px;border:solid var(--accent);border-width:0 2px 2px 0;transform:rotate(45deg)}}
.ed-zzs{{margin-top:56px;display:grid;gap:28px}}
.ed-zz{{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center;text-align:left}}
.ed-zz.rev .ed-zz-img{{order:2}}
.ed-zz-img{{height:260px;border-radius:4px;overflow:hidden}}
.ed-zz-t small{{display:block;color:var(--muted);font-size:13px;margin-bottom:4px}}
.ed-zz-t h4{{font-family:var(--ko);font-size:26px;font-weight:600;margin:0 0 12px;color:var(--ink)}}
.ed-zz-t p{{color:var(--muted);font-size:15.5px;line-height:1.8;margin:0}}
.ed-stline{{width:1px;height:70px;background:var(--accent);margin:0 auto 34px}}
/* balance */
.ed-barlabels{{display:flex;justify-content:space-between;margin:44px 0 10px;text-align:left}}
.ed-barlabels b{{display:block;font-size:17px}}.ed-barlabels small{{color:var(--muted);font-size:12px}}
.ed-bar{{display:flex;height:56px;border-radius:99px;overflow:hidden;color:#fff;font-family:var(--en);font-size:22px}}
.ed-bar div{{display:flex;align-items:center;justify-content:center}}
.ed-halves{{display:grid;grid-template-columns:1fr 1fr;margin:70px -24px 0}}
.ed-halves>div{{padding:56px 30px;text-align:center;background:rgba(0,0,0,.03)}}
.ed-halves>div.dim{{background:rgba(0,0,0,.06);opacity:.7}}
.ed-halves h4{{font-family:var(--ko);font-weight:500;font-size:22px;color:var(--ink);margin:0 0 26px}}
.ed-bubble{{display:inline-flex;align-items:center;justify-content:center;width:96px;height:96px;border-radius:50%;margin:5px;font-size:13px;
  background:#C9CED6;color:#fff}}.ed-bubble.on{{background:var(--accent2)}}
.ed-conclusion{{padding:64px 24px;text-align:center;margin:0 -24px}}.ed-conclusion p{{font-family:var(--ko);font-size:clamp(18px,2vw,24px);line-height:1.7;margin:0}}
/* combo, stat */
.ed-bignum{{font-family:var(--en);font-size:44px;color:var(--line-strong);line-height:1;border-bottom:1px solid var(--line);padding-bottom:6px}}
.ed-combo{{display:flex;align-items:flex-start;justify-content:center;gap:24px}}
.ed-combo-c{{flex:0 1 300px}}
.ed-combo-box{{background:#fff;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.06);padding:26px 30px;min-height:220px}}
.ed-combo-box ul{{list-style:none;padding:0;margin:18px auto 0;text-align:left;display:table}}
.ed-combo-box .ed-tagfill{{display:table;margin:0 auto}}
.ed-combo-box li{{font-size:14.5px;color:var(--muted);margin:5px 0}}.ed-combo-box li:before{{content:'· '}}
.ed-tagfill{{display:inline-block;background:var(--accent);color:#fff;padding:7px 22px;border-radius:6px;font-weight:700;font-size:14px}}
.ed-plus{{font-size:40px;color:var(--muted);margin-top:90px;font-weight:200}}
.ed-arrow{{width:0;height:0;border-left:26px solid transparent;border-right:26px solid transparent;border-top:22px solid var(--line);margin:0 auto 12px}}
.ed-combo-res{{font-family:var(--ko);color:var(--accent2);font-size:16px;line-height:1.6}}
.ed-statbox{{background:#fff;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.06);padding:30px;max-width:620px;margin:0 auto 18px}}
.ed-stat{{font-size:30px;color:var(--accent);margin:0 0 14px}}
.ed-tagline{{display:inline-block;border:1px solid var(--accent-light);color:var(--accent);padding:5px 16px;margin:3px;font-size:13.5px}}
.ed-bridge{{font-family:var(--ko);font-size:18px;color:var(--ink);font-weight:600}}
.ed-feats{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:30px}}
.ed-feat-o{{width:120px;height:120px;border-radius:50%;margin:0 auto 14px;background:radial-gradient(circle at 35% 35%,#fff,var(--accent-light) 70%)}}
.ed-feat p{{font-size:14px;color:var(--muted);line-height:1.6}}.ed-feat b{{color:var(--ink)}}
/* manifesto, video, lineup, pass */
.ed-mani-ph{{position:absolute;right:-40px;top:-60px;bottom:-120px;width:46%}}
.ed-darkbox{{display:inline-block;background:var(--dark);color:#fff;font-family:var(--ko);font-size:clamp(17px,1.8vw,22px);padding:8px 16px;margin:22px 0 10px}}
.ed-video{{aspect-ratio:16/9;background:#222;display:flex;align-items:center;justify-content:center;color:#fff}}
.ed-play{{width:0;height:0;margin:0 auto;border-top:26px solid transparent;border-bottom:26px solid transparent;border-left:44px solid rgba(255,255,255,.75)}}
.ed-lineup{{text-align:left;margin-top:56px}}
.ed-lh{{font-family:var(--ko);font-weight:500;font-size:22px;color:#fff;border-bottom:1px solid var(--line);padding-bottom:12px;margin:0 0 26px}}
.ed-bookimgs{{text-align:center;margin-bottom:20px}}.ed-bookimgs img{{height:230px;margin:0 6px;filter:drop-shadow(0 18px 24px rgba(0,0,0,.4))}}
.ed-bks{{display:grid;gap:14px}}.ed-bk{{text-align:center}}.ed-bk p{{color:var(--muted);font-size:13.5px;margin:6px 0}}
.ed-structs{{padding-left:30%}}.ed-struct{{display:flex;gap:12px;margin-bottom:22px}}
.ed-struct span{{font-size:30px;line-height:1}}.ed-struct b{{font-size:22px;color:#fff;font-weight:500}}.ed-struct p{{color:var(--muted);font-size:13.5px;margin:6px 0 0}}
.ed-pass{{border:1px solid var(--line-strong);border-radius:10px;overflow:hidden;margin:40px auto 14px;text-align:left}}
.ed-pass-top{{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:28px 34px}}
.ed-pass-top h4{{font-family:var(--ko);font-size:20px;margin:0 0 10px;color:var(--accent2)}}
.ed-pass-top ul{{margin:0;padding-left:18px;color:var(--muted);font-size:13.5px;line-height:1.8}}
.ed-pass-bot{{display:flex;align-items:stretch}}
.ed-price{{flex:1;display:flex;align-items:center;gap:14px;padding:18px 34px;background:var(--alt)}}
.ed-price s{{color:var(--muted);font-size:18px}}.ed-price b{{font-size:28px;color:var(--accent2)}}
.ed-disc{{background:var(--accent2);color:#fff;font-weight:800;font-size:14px;padding:8px 12px;clip-path:polygon(0 0,100% 0,85% 100%,0 100%);padding-right:22px}}
.ed-buy{{flex:0 0 38%;display:flex;align-items:center;justify-content:center;background:var(--dark);color:#fff;text-decoration:none;font-weight:800;font-size:20px;clip-path:polygon(8% 0,100% 0,100% 100%,0 100%)}}
.ed-benefit{{display:flex;gap:40px;align-items:center;justify-content:center;margin-top:40px;text-align:left}}
.ed-benefit img{{width:200px;box-shadow:0 18px 30px rgba(0,0,0,.35)}}.ed-benefit ul{{list-style:none;padding:0;margin:0}}
.ed-benefit li{{font-size:15px;line-height:1.7;margin:6px 0;color:rgba(255,255,255,.9)}}.ed-benefit li:before{{content:'· '}}
.ed-notice{{background:#0F0F10;color:rgba(255,255,255,.6);padding:50px 24px}}
.ed-notice h4{{color:#fff;margin:0 0 14px;font-size:15px}}.ed-notice ul{{margin:0;padding-left:18px}}.ed-notice li{{font-size:13px;line-height:1.9}}
.ed-side{{position:fixed;right:0;top:40%;z-index:50;opacity:0;pointer-events:none;transition:opacity .3s;background:rgba(20,22,26,.92);padding:10px 0;border-radius:8px 0 0 8px}}
.ed-side.on{{opacity:1;pointer-events:auto}}
.ed-side a{{display:block;color:rgba(255,255,255,.75);text-decoration:none;font-size:12px;padding:7px 16px;font-family:var(--ko)}}.ed-side a:hover{{color:#fff}}
@media(max-width:860px){{
 .ed-sec{{padding:80px 20px}}.ed-split,.ed-course,.ed-halves,.ed-cols,.ed-feats{{grid-template-columns:1fr!important}}
 .ed-split div{{text-align:center!important}}.ed-point{{width:100%}}.ed-tiles{{grid-template-columns:repeat(2,1fr)!important}}
 .ed-split img{{max-height:260px!important}}
 .ed-pcards{{grid-template-columns:1fr!important}}.ed-zz{{grid-template-columns:1fr!important}}.ed-zz.rev .ed-zz-img{{order:0}}
 .ed-tl-row{{grid-template-columns:70px 1fr}}.ed-tl-no{{font-size:38px;padding-left:14px}}.ed-deco-word{{font-size:90px}}.ed-prolog-img{{min-height:260px}}
 .ed-note,.ed-corner.ml,.ed-corner.mr,.ed-side,.ed-mani-ph{{display:none}}.ed-boxline{{padding:28px 20px}}
 .ed-combo{{flex-direction:column;align-items:center}}.ed-plus{{margin:0}}.ed-structs{{padding-left:0}}
 .ed-pass-top,.ed-pass-bot,.ed-benefit{{flex-direction:column}}.ed-buy{{padding:18px;clip-path:none}}.ed-anchor a{{font-size:13.5px;padding:15px 12px;min-width:auto}}
}}
/* [v15] 한글 제목 서체 · 굵기 */
.ed-h,.ed-h3,.ed-pkw,.ed-zz-t h4,.ed-col h4,.ed-halves h4,.ed-lh,.ed-stage-h,.ed-conclusion p,.ed-pline{{font-family:var(--head);font-weight:var(--hw);letter-spacing:var(--hls)}}
.ed-h{{line-height:1.3}}
/* [v15] 수강 대상 */
.ed-tg{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;max-width:880px;margin:0 auto}}
.ed-tg-c{{display:flex;gap:16px;align-items:flex-start;background:#fff;border:1px solid var(--line);padding:24px 24px;text-align:left}}
.ed-dark .ed-tg-c,.ed-alt .ed-tg-c{{background:transparent}}
.ed-tg-ck{{flex:0 0 30px;height:30px;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:15px}}
.ed-tg-c b{{display:block;font-size:17px;font-weight:700;color:var(--ink);line-height:1.5}}.ed-tg-c span{{display:block;font-size:14.5px;color:var(--muted);line-height:1.7;margin-top:4px}}
@media(max-width:720px){{.ed-tg{{grid-template-columns:1fr}}}}

/* [v16] 흐르는 띠 */
.ed-mq{{background:var(--accent2);color:#fff;overflow:hidden;white-space:nowrap;padding:18px 0;position:relative}}
.ed-mq-t{{display:inline-block;animation:edmq 38s linear infinite}}
.ed-mq span{{font-family:var(--en);font-size:clamp(22px,3vw,36px);font-weight:700;letter-spacing:.04em;margin:0 26px;text-transform:uppercase}}
.ed-mq i{{font-style:normal;opacity:.55;font-size:18px;vertical-align:middle}}
@keyframes edmq{{from{{transform:translateX(0)}}to{{transform:translateX(-50%)}}}}
/* [v16] 스크롤 효과 (JS가 켜졌을 때만 숨김 → 스크립트가 막혀도 내용은 보임) */
.fx-on .ed-rv{{opacity:0;transform:translateY(28px);transition:opacity .8s ease,transform .8s cubic-bezier(.2,.7,.2,1)}}
.fx-on .ed-rv.on{{opacity:1;transform:none}}
.fx-on .ed-hero .ed-wm{{animation:edrise 1.1s cubic-bezier(.2,.7,.2,1) both}}
@keyframes edrise{{from{{opacity:0;transform:translateY(30px) scale(.98);letter-spacing:.06em}}to{{opacity:1;transform:none}}}}
.ed-tg-c,.ed-pcard,.ed-col,.ed-tile{{transition:transform .25s ease,box-shadow .25s ease}}
.ed-tg-c:hover,.ed-pcard:hover,.ed-col:hover{{transform:translateY(-4px);box-shadow:0 14px 30px rgba(10,20,40,.12)}}
.ed-prog{{position:sticky;top:0;height:3px;z-index:101;background:transparent}}.ed-prog i{{display:block;height:100%;width:0;background:var(--accent)}}
.ed-buy-off{{opacity:.55;cursor:not-allowed;border:1px dashed currentColor}}
.ed-wire{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;border:2px dashed rgba(255,255,255,.35);color:rgba(255,255,255,.8);background:repeating-linear-gradient(45deg,transparent 0 14px,rgba(255,255,255,.04) 14px 28px)}}
.ed-wire b{{font-size:20px}}.ed-wire span{{font-size:13px;opacity:.75}}
/* [v16] 모바일 하단 고정 구매 버튼 (구매 박스로 이동) */
.ed-mcta{{display:none}}
@media(max-width:720px){{.ed-mcta{{display:flex;position:sticky;bottom:0;z-index:99;justify-content:center;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:color-mix(in srgb,var(--dark) 92%,transparent);backdrop-filter:blur(10px)}}
.ed-mcta a{{flex:1;max-width:420px;text-align:center;background:var(--accent);color:#fff;text-decoration:none;font-weight:800;font-size:16px;padding:15px;border-radius:10px}}}}
@media(max-width:720px){{.ed-spaced{{letter-spacing:.16em}}}}
/* [v16] SB 모드 — 섹션 번호표 */
.ed-sbw{{position:relative}}
.ed-sbtag{{position:absolute;left:10px;top:10px;z-index:60;background:#FF2D6F;color:#fff;font:700 12px/1.3 ui-monospace,Menlo,Consolas,monospace;padding:6px 10px;border-radius:4px;pointer-events:none;box-shadow:0 2px 8px rgba(0,0,0,.25)}}
.ed-sbtag em{{font-style:normal;opacity:.8;font-weight:500}}
.ed-sbw + .ed-sbw{{border-top:2px dashed #FF2D6F}}
a:focus-visible,button:focus-visible{{outline:3px solid var(--accent);outline-offset:3px}}
@media (prefers-reduced-motion: reduce){{.ed-mq-t{{animation:none}}.fx-on .ed-rv{{opacity:1;transform:none;transition:none}}.fx-on .ed-hero .ed-wm{{animation:none}}}}

/* [v17] 히어로 공통 버튼 */
.ed-hbtns{{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}}
.ed-hbtn{{display:inline-flex;align-items:center;justify-content:center;min-width:168px;padding:16px 26px;font-weight:700;font-size:15.5px;text-decoration:none;border-radius:999px;transition:transform .2s,background .2s,color .2s}}
.ed-hbtn.fill{{background:var(--accent);color:#fff}}.ed-hbtn.fill:hover{{transform:translateY(-2px);background:var(--accent2)}}
.ed-hbtn.ghost{{border:1.5px solid currentColor;color:inherit}}.ed-hbtn.ghost:hover{{background:#fff;color:var(--dark)}}
.ed-ns-en{{display:flex;align-items:center;gap:12px;font-family:var(--en);font-size:clamp(14px,1.3vw,17px);letter-spacing:.14em;text-transform:uppercase;color:var(--accent-light,#9fb6ff);margin:0 0 22px}}
.ed-ns-en:before{{content:"";width:34px;height:1.5px;background:currentColor}}
.ed-ns-sub{{font-size:clamp(15px,1.4vw,18px);color:rgba(255,255,255,.72);line-height:1.7;max-width:520px;margin:18px 0 0}}
/* name_slogan */
.ed-ns{{min-height:min(90vh,860px);display:flex;align-items:center;padding:90px 24px 0;overflow:hidden}}
.ed-ns-g{{display:grid;grid-template-columns:1.1fr .9fr;align-items:end;gap:30px;width:100%}}
.ed-ns-t{{padding-bottom:110px}}
.ed-ns-h{{font-family:var(--head);font-weight:800;font-size:clamp(36px,4.6vw,64px);line-height:1.22;letter-spacing:-.035em;color:#fff;margin:0}}
.ed-ns-wm{{font-family:var(--en);font-size:clamp(20px,2.2vw,30px);letter-spacing:.06em;color:var(--accent-light,#9fb6ff);margin:22px 0 0;font-weight:700}}
.ed-ns-ph{{width:100%;max-height:720px;object-fit:contain;object-position:bottom;display:block;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent);mask-image:linear-gradient(180deg,#000 75%,transparent)}}
.ed-ns-motif{{display:flex;align-items:center;justify-content:center;min-height:420px}}
/* typo_stack */
.ed-ts{{min-height:min(92vh,880px);padding:0;overflow:hidden;display:flex;flex-direction:column;justify-content:center}}
.ed-ts-row{{white-space:nowrap;overflow:hidden;line-height:.92}}
.ed-ts-track{{display:inline-block;animation:edts 48s linear infinite}}.ed-ts-row.rev .ed-ts-track{{animation-direction:reverse}}
.ed-ts-row span{{font-family:var(--en);font-weight:800;font-size:clamp(72px,13vw,190px);letter-spacing:-.02em;margin-right:.35em;text-transform:uppercase}}
.ed-ts-row.o span{{color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.28)}}.ed-ts-row.f span{{color:#fff}}
@keyframes edts{{from{{transform:translateX(0)}}to{{transform:translateX(-50%)}}}}
.ed-ts-ph{{position:absolute;left:50%;bottom:0;transform:translateX(-50%);max-height:88%;max-width:60%;z-index:2;filter:drop-shadow(0 20px 40px rgba(0,0,0,.5))}}
.ed-ts-cap{{position:absolute;left:0;right:0;bottom:44px;text-align:center;z-index:3;padding:0 20px}}
.ed-ts-cap .ed-hbtns{{justify-content:center;margin-top:18px}}.ed-ts-sub{{color:#fff;font-size:clamp(15px,1.5vw,19px);margin:10px 0 0;text-shadow:0 2px 12px rgba(0,0,0,.6)}}
/* diagonal */
.ed-dg{{min-height:min(86vh,800px);display:flex;align-items:center;overflow:hidden;padding:80px 24px}}
.ed-dg-p{{position:absolute;top:0;right:0;bottom:0;width:58%;clip-path:polygon(28% 0,100% 0,100% 100%,0 100%);display:flex;align-items:center;justify-content:center}}
.ed-dg-t{{position:relative;z-index:2;width:100%}}.ed-dg-t > *{{max-width:560px}}
.ed-dg-slog{{font-family:var(--head);font-weight:800;font-size:clamp(24px,2.8vw,38px);line-height:1.35;letter-spacing:-.03em;color:#fff;margin:26px 0 0}}
/* poster_grid */
.ed-pg{{background:var(--alt);min-height:min(92vh,880px);padding:0;overflow:hidden}}
.ed-pg-lines{{position:absolute;inset:0;background-image:linear-gradient(90deg,rgba(0,0,0,.07) 1px,transparent 1px),linear-gradient(0deg,rgba(0,0,0,.07) 1px,transparent 1px);background-size:calc(100%/6) calc(100%/4)}}
.ed-pg-top{{position:absolute;top:28px;left:32px;right:32px;display:flex;gap:28px;font-family:var(--en);font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);z-index:2}}
.ed-pg-pic{{position:absolute;top:0;right:0;width:42%;height:72%;z-index:1}}.ed-pg-empty{{background:linear-gradient(160deg,var(--accent),var(--accent2))}}
.ed-pg-txt{{position:absolute;left:32px;right:32px;bottom:40px;z-index:2}}
.ed-pg-k{{font-family:var(--head);font-weight:800;font-size:clamp(20px,2.2vw,30px);letter-spacing:-.03em;color:var(--ink);margin:0 0 10px}}
.ed-pg-s{{font-size:clamp(15px,1.4vw,18px);color:var(--muted);margin:14px 0 0}}
.ed-pg .ed-hbtn.ghost{{color:var(--ink)}}
/* spotlight */
.ed-sp{{min-height:min(90vh,860px);display:flex;align-items:center;overflow:hidden;background:#050608;--mx:50%;--my:40%}}
.ed-sp-light{{position:absolute;inset:0;background:radial-gradient(520px circle at var(--mx) var(--my),color-mix(in srgb,var(--accent) 45%,transparent),transparent 65%);transition:background .08s}}
.ed-sp-slog{{font-family:var(--head);font-weight:700;font-size:clamp(18px,2vw,26px);color:#fff;margin:26px 0 0;letter-spacing:-.02em}}
.ed-sp-ph{{display:block;margin:28px auto 0;max-height:360px;max-width:70%;filter:grayscale(.2) drop-shadow(0 20px 40px rgba(0,0,0,.6))}}
.ed-sp .ed-hbtns{{justify-content:center}}
/* teaser */
.ed-tz{{min-height:min(90vh,860px);display:flex;align-items:center}}
.ed-tz-badge{{display:inline-block;font-family:var(--en);font-weight:700;letter-spacing:.2em;font-size:14px;padding:10px 20px;border:1.5px solid var(--accent-light,#9fb6ff);color:var(--accent-light,#9fb6ff);border-radius:999px;margin:0 0 30px}}
.ed-tz-k{{font-family:var(--head);font-weight:800;font-size:clamp(22px,2.6vw,34px);color:#fff;letter-spacing:-.03em;margin:0 0 14px}}
.ed-tz-cs{{font-family:var(--en);font-weight:800;letter-spacing:.5em;font-size:clamp(14px,1.6vw,20px);color:rgba(255,255,255,.55);margin:18px 0 0;margin-right:-.5em}}
.fx-on .ed-tz-cs{{animation:edblink 2.4s ease-in-out infinite}}@keyframes edblink{{50%{{opacity:.25}}}}
/* quick_nav */
.ed-qn{{background:var(--dark);padding:0 24px 0}}.ed-qn-g{{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:rgba(255,255,255,.12);transform:translateY(-1px)}}
.ed-qn-c{{display:flex;align-items:center;gap:14px;background:var(--dark);color:#fff;text-decoration:none;padding:26px 22px;transition:background .25s}}
.ed-qn-c em{{font-family:var(--en);font-style:normal;font-size:13px;color:var(--accent-light,#9fb6ff)}}.ed-qn-c b{{flex:1;font-size:16px}}.ed-qn-c i{{font-style:normal;transition:transform .25s}}
.ed-qn-c:hover{{background:var(--accent2)}}.ed-qn-c:hover i{{transform:translateX(6px)}}
/* credentials */
.ed-cr-g{{display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:end}}
.ed-cr .ed-head{{text-align:left}}
.ed-cr-rot{{list-style:none;padding:0;margin:10px 0 30px;height:1.5em;position:relative;font-family:var(--head);font-weight:800;font-size:clamp(22px,2.6vw,34px);color:#fff;letter-spacing:-.03em}}
.ed-cr-rot li{{position:absolute;inset:0;opacity:0;animation:edrot var(--n) infinite;animation-delay:var(--d)}}
@keyframes edrot{{0%{{opacity:0;transform:translateY(14px)}}4%,26%{{opacity:1;transform:none}}30%,100%{{opacity:0;transform:translateY(-14px)}}}}
.ed-cr-list{{list-style:none;padding:0;margin:0;border-top:1px solid rgba(255,255,255,.15)}}
.ed-cr-list li{{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.12);color:rgba(255,255,255,.82);font-size:15.5px}}
.ed-cr-list em{{font-style:normal;font-family:var(--en);color:var(--accent-light,#9fb6ff)}}
.ed-cr-ph{{width:100%;max-height:520px;object-fit:contain;object-position:bottom}}
/* stats */
.ed-st-g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;max-width:1000px;margin:0 auto}}
.ed-st-c{{background:#fff;border:1px solid var(--line);padding:30px 20px;text-align:center}}
.ed-st-n{{margin:0;font-family:var(--en);font-weight:800;font-size:clamp(40px,4.4vw,60px);color:var(--accent2);line-height:1}}
.ed-st-n small{{font-family:var(--sans);font-size:.4em;margin-left:4px;color:var(--ink)}}.ed-st-d{{margin:12px 0 0;font-size:14.5px;color:var(--muted);line-height:1.6}}
/* flow */
.ed-fl{{display:flex;align-items:stretch;gap:0;max-width:1000px;margin:0 auto}}
.ed-fl-s{{flex:1;border:1px solid var(--line);background:#fff;padding:30px 24px;text-align:left}}
.ed-fl-no{{font-family:var(--en);font-size:12.5px;letter-spacing:.14em;color:var(--accent)}}
.ed-fl-s b{{display:block;font-family:var(--head);font-weight:800;font-size:clamp(22px,2.2vw,28px);letter-spacing:-.03em;margin:10px 0 10px;color:var(--ink)}}
.ed-fl-s p{{margin:0;font-size:15px;line-height:1.7;color:var(--muted)}}
.ed-fl-ar{{flex:0 0 56px;display:flex;align-items:center;justify-content:center}}
.ed-fl-ar i{{position:relative;display:block;width:34px;height:2px;background:var(--accent);transform-origin:left}}
.ed-fl-ar i:after{{content:"";position:absolute;right:-1px;top:-5px;border:6px solid transparent;border-left:9px solid var(--accent);border-right:0}}
.fx-on .ed-fl-ar i{{animation:edgrow 1.6s ease-in-out infinite}}@keyframes edgrow{{0%{{transform:scaleX(.2);opacity:.4}}60%,100%{{transform:none;opacity:1}}}}
.ed-fl-r{{text-align:center;margin:36px 0 0;font-family:var(--head);font-weight:800;font-size:clamp(20px,2.2vw,28px);letter-spacing:-.03em;color:var(--accent2)}}
/* reviews */
.ed-rv-wrap{{position:relative}}
.ed-rv-track{{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 18px;scrollbar-width:thin}}
.ed-rv-c{{flex:0 0 min(360px,82%);scroll-snap-align:start;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);padding:28px 26px;text-align:left}}
.ed-rv-h{{font-weight:800;font-style:italic;font-size:19px;line-height:1.45;color:#fff;margin:0 0 14px}}
.ed-rv-b{{font-size:14.5px;line-height:1.75;color:rgba(255,255,255,.72);margin:0 0 18px;display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden}}
.ed-rv-m{{margin:0;font-size:13.5px;color:rgba(255,255,255,.6)}}.ed-rv-m span{{display:inline-block;background:var(--accent);color:#fff;padding:3px 9px;margin-right:8px;font-size:12px}}
.ed-rv-btn{{position:absolute;top:40%;z-index:2;width:44px;height:44px;border-radius:50%;border:0;background:#fff;color:var(--dark);font-size:26px;line-height:1;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.3)}}
.ed-rv-btn.prev{{left:-14px}}.ed-rv-btn.next{{right:-14px}}
/* closing */
.ed-cl{{padding:150px 24px}}
.ed-cl-en{{font-family:var(--en);font-weight:800;font-size:clamp(46px,7vw,104px);line-height:1;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.5);margin:0 0 20px;letter-spacing:-.01em}}
.ed-cl-h{{font-family:var(--head);font-weight:800;font-size:clamp(28px,3.6vw,48px);letter-spacing:-.035em;color:#fff;margin:0;line-height:1.3}}
@media(max-width:860px){{
 .ed-ns-g,.ed-cr-g{{grid-template-columns:1fr}}.ed-ns-t{{padding-bottom:20px}}.ed-ns-ph{{max-height:460px}}
 .ed-dg-p{{position:relative;width:100%;height:300px;clip-path:polygon(0 12%,100% 0,100% 100%,0 100%);margin-bottom:-40px}}.ed-dg{{flex-direction:column;padding:0 0 60px}}.ed-dg-t{{padding:0 22px}}
 .ed-pg-pic{{width:100%;height:46%}}.ed-pg-top{{gap:14px;flex-wrap:wrap;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.6)}}
 .ed-qn-g{{grid-template-columns:repeat(2,1fr)}}.ed-qn-c{{padding:18px 16px}}.ed-qn-c b{{font-size:14.5px}}
 .ed-fl{{flex-direction:column}}.ed-fl-ar{{flex:0 0 40px}}.ed-fl-ar i{{transform:rotate(90deg);transform-origin:center}}.fx-on .ed-fl-ar i{{animation:none}}
 .ed-rv-btn{{display:none}}.ed-hbtn{{min-width:0;flex:1}}.ed-cl{{padding:100px 22px}}
}}
@media (prefers-reduced-motion: reduce){{.ed-ts-track,.ed-cr-rot li,.ed-tz-cs,.ed-fl-ar i{{animation:none!important}}.ed-cr-rot li:first-child{{opacity:1}}}}

/* [v18] split_name */
.ed-sn{{min-height:min(94vh,900px);overflow:hidden;padding:70px 24px 60px}}
.ed-sn-in{{position:relative;text-align:center}}
.ed-sn-script{{font-family:var(--en);font-style:italic;font-size:clamp(16px,1.6vw,22px);color:var(--accent-light,#9fb6ff);margin:0}}
.ed-sn-head{{font-family:var(--head);font-weight:800;font-size:clamp(30px,3.6vw,50px);letter-spacing:-.04em;color:#fff;margin:6px 0 0;position:relative;z-index:3}}
.ed-sn-ph{{display:block;margin:-10px auto 0;max-height:520px;max-width:56%;position:relative;z-index:1;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent);mask-image:linear-gradient(180deg,#000 70%,transparent)}}
.ed-sn-wm{{display:flex;justify-content:center;align-items:center;gap:.08em;margin:-150px 0 0;position:relative;z-index:2;font-family:var(--en);font-weight:800;line-height:.86;text-transform:uppercase}}
.ed-sn-big{{font-size:clamp(56px,var(--bv),var(--bs));background:linear-gradient(180deg,#fff 10%,color-mix(in srgb,var(--accent) 60%,#fff) 55%,#8fa3c7);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 10px 30px rgba(0,0,0,.45))}}
.ed-sn-rest{{display:flex;flex-direction:column;text-align:left}}.ed-sn-rest em{{font-style:normal;font-size:clamp(28px,calc(var(--bv) * .5),var(--rs));color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.5)}}
.ed-sn-q{{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin-top:26px}}.ed-sn-q span{{color:rgba(255,255,255,.82);font-size:16px}}.ed-sn-q .ed-hbtns{{margin:0}}
/* tri_split */
.ed-ts3{{display:grid;grid-template-columns:1fr 1.05fr 1fr;min-height:min(80vh,720px);padding:0;overflow:hidden;background:linear-gradient(90deg,#d9dadd 0 33%,#141518 33%)}}
.ed-ts3-ghost{{position:absolute;inset:0;display:flex;align-items:center;font-family:'Playfair Display',var(--en);font-size:clamp(90px,12vw,170px);line-height:.9;color:transparent;-webkit-text-stroke:1px rgba(255,255,255,.12);white-space:nowrap;overflow:hidden;text-transform:uppercase;pointer-events:none}}
.ed-ts3-l{{display:flex;flex-direction:column;justify-content:center;align-items:flex-end;padding:0 30px;text-align:right;position:relative;z-index:2}}
.ed-ts3-l p{{font-size:clamp(17px,1.7vw,23px);line-height:1.6;color:#2b2d33;margin:0 0 20px}}
.ed-ts3-play{{width:56px;height:56px;border-radius:50%;background:var(--accent2);color:#fff;display:flex;align-items:center;justify-content:center;text-decoration:none;font-size:18px;box-shadow:0 8px 20px rgba(0,0,0,.25)}}
.ed-ts3-ph{{align-self:end;justify-self:center;max-height:96%;max-width:100%;position:relative;z-index:2}}
.ed-ts3-r{{display:flex;flex-direction:column;justify-content:center;padding:0 30px;position:relative;z-index:2}}
.ed-ts3-wm{{font-family:var(--en);letter-spacing:.14em;font-size:13px;color:rgba(255,255,255,.6);margin:0 0 14px;text-transform:uppercase}}
.ed-ts3-r h1{{font-family:var(--head);font-weight:800;font-size:clamp(34px,4vw,60px);line-height:1.2;letter-spacing:-.04em;color:#fff;margin:0}}
.ed-ts3-r h1 br + *{{}}
/* toggle_on */
.ed-tg-h{{min-height:min(84vh,780px);display:flex;align-items:center;overflow:hidden;background:linear-gradient(120deg,color-mix(in srgb,var(--accent) 70%,#7b5cff),color-mix(in srgb,var(--accent2) 60%,#ff8ad8));color:#fff}}
.ed-tg-in{{display:grid;grid-template-columns:1.15fr .85fr;align-items:end;gap:20px;width:100%}}
.ed-pillb{{display:inline-block;padding:9px 18px;border:2px solid #fff;border-radius:999px;font-weight:800;font-size:15px;margin:0 0 22px;background:rgba(255,255,255,.12)}}.ed-pillb.dark{{border-color:var(--ink);color:var(--ink);background:transparent}}
.ed-tg-t{{font-family:var(--head);font-weight:800;font-size:clamp(44px,6vw,88px);line-height:1.12;letter-spacing:-.045em;margin:0}}.ed-tg-t strong{{font-weight:900}}
.ed-sw{{display:inline-flex;align-items:center;gap:8px;vertical-align:middle;background:#2a1f66;border-radius:999px;padding:8px 10px 8px 18px;height:.82em;box-sizing:content-box}}
.ed-sw b{{font-family:var(--en);font-size:.36em;letter-spacing:.06em}}.ed-sw i{{width:.62em;height:.62em;border-radius:50%;background:#fff;box-shadow:0 0 18px rgba(255,255,255,.8)}}
.fx-on .ed-sw i{{animation:edsw 2.6s ease-in-out infinite}}@keyframes edsw{{0%,15%{{transform:translateX(-1.1em);opacity:.6}}35%,100%{{transform:none;opacity:1}}}}
.ed-tg-s{{font-size:clamp(15px,1.5vw,19px);opacity:.9;margin:22px 0 0}}.ed-tg-h .ed-hbtn.ghost{{color:#fff}}
.ed-tg-ph{{max-height:640px;max-width:100%;justify-self:center;align-self:end;margin-bottom:-100px}}
.ed-bub{{position:absolute;border-radius:50%;background:radial-gradient(circle at 30% 30%,rgba(255,255,255,.9),rgba(255,255,255,.15) 60%,transparent 70%);opacity:.7}}
.ed-bub.b1{{width:90px;height:90px;top:12%;left:46%}}.ed-bub.b2{{width:46px;height:46px;top:62%;left:8%}}.ed-bub.b3{{width:64px;height:64px;top:30%;right:6%}}
.fx-on .ed-bub{{animation:edfloat 6s ease-in-out infinite}}.fx-on .ed-bub.b2{{animation-delay:-2s}}.fx-on .ed-bub.b3{{animation-delay:-4s}}@keyframes edfloat{{50%{{transform:translateY(-18px)}}}}
/* pill_bar */
.ed-pb{{min-height:min(84vh,780px);padding:0;overflow:hidden;background:radial-gradient(60% 60% at 50% 30%,#fff,var(--alt) 70%);text-align:center}}
.ed-pb-en{{font-family:var(--en);font-size:12.5px;letter-spacing:.5em;color:var(--muted);margin:0;padding-top:26px}}
.ed-pb-ph{{display:block;margin:10px auto 0;max-height:560px;max-width:60%}}
.ed-pb-t{{position:absolute;left:0;right:0;bottom:36px;padding:0 20px}}
.ed-pb-k{{display:inline-block;font-family:var(--head);font-weight:800;font-size:clamp(17px,1.8vw,24px);color:var(--ink);margin:0 0 6px;background:rgba(255,255,255,.85);padding:4px 14px;border-radius:6px}}
.ed-pb-h{{font-family:var(--head);font-weight:900;font-size:clamp(52px,7vw,104px);letter-spacing:-.05em;margin:0;line-height:1.05;background:linear-gradient(90deg,var(--accent2),var(--ink));-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 14px rgba(255,255,255,.9))}}
.ed-pb-bar{{display:inline-flex;align-items:center;gap:22px;margin-top:20px;background:#fff;border-radius:999px;padding:8px 8px 8px 26px;box-shadow:0 10px 30px rgba(10,20,60,.15);font-size:15px;color:var(--ink)}}
.ed-pb-bar b{{color:var(--accent2)}}.ed-pb-bar a{{background:var(--accent2);color:#fff;text-decoration:none;border-radius:999px;padding:11px 20px;font-weight:700;font-size:14px}}
/* logo_badge */
.ed-lb{{background:#fff;min-height:min(80vh,740px);display:flex;align-items:center}}
.ed-lb-in{{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;width:100%}}
.ed-lb-q{{font-family:'Playfair Display',serif;font-size:90px;line-height:.4;color:var(--line);margin:0}}
.ed-lb-k{{font-family:var(--head);font-weight:800;font-size:clamp(24px,2.8vw,38px);letter-spacing:-.04em;color:var(--ink);margin:0 0 20px;line-height:1.3}}
.ed-lb-wm{{font-family:var(--en);font-weight:900;font-style:italic;font-size:clamp(70px,10vw,150px);line-height:.9;color:var(--accent);margin:18px 0 0;transform:skewX(-6deg);letter-spacing:-.03em}}
.ed-lb .ed-hbtn.ghost{{color:var(--ink)}}
.ed-lb-v{{position:relative;text-align:center}}.ed-lb-v img{{max-height:560px;max-width:100%}}
.ed-lb-stk{{position:absolute;right:4%;bottom:10%;width:130px;height:130px;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center}}
.ed-lb-stk svg{{position:absolute;inset:0;width:100%;height:100%;fill:#fff;font-size:9px;letter-spacing:2px;font-family:var(--en)}}
.fx-on .ed-lb-stk svg{{animation:edspin 14s linear infinite}}@keyframes edspin{{to{{transform:rotate(360deg)}}}}
.ed-lb-stk b{{font-size:14px;font-weight:800;text-align:center;max-width:70px;line-height:1.2}}
/* layered_type */
.ed-lt{{min-height:min(86vh,800px);display:flex;align-items:center}}
.ed-lt-stack{{position:relative;margin:30px 0 0}}
.ed-lt-ko{{font-family:var(--head);font-weight:700;font-size:clamp(18px,2vw,26px);letter-spacing:-.02em;color:rgba(255,255,255,.8);margin:0 0 18px;line-height:1.4}}.ed-lt-wm{{font-family:var(--head);font-weight:800;font-size:clamp(22px,2.6vw,34px);color:#fff;margin:18px 0 0;letter-spacing:-.03em}}
.ed-lt-en{{font-family:'Playfair Display',serif;font-weight:600;font-size:clamp(52px,8vw,120px);line-height:.95;margin:0;background:linear-gradient(180deg,#cfe0ff,var(--accent) 80%);-webkit-background-clip:text;background-clip:text;color:transparent;text-transform:uppercase;letter-spacing:.01em}}
.ed-lt .ed-hbtns{{justify-content:center}}
/* statement c — 괄호 띠 */
.ed-brk{{background:#2a2b2f;padding:34px 24px;text-align:center;color:#fff}}
.ed-brk p{{margin:0;display:flex;align-items:center;justify-content:center;gap:18px;flex-wrap:wrap}}
.ed-brk-pre{{font-family:var(--head);font-weight:900;font-size:clamp(26px,3vw,40px);color:var(--accent-light,#6f8cff)}}
.ed-brk-l{{font-family:var(--en);font-weight:300;font-size:clamp(40px,5vw,64px);color:var(--accent-light,#6f8cff);line-height:1}}
.ed-brk-t{{font-family:var(--head);font-weight:700;font-size:clamp(18px,2vw,26px);letter-spacing:-.02em;padding:0 clamp(10px,4vw,60px)}}
.ed-brk small{{display:block;margin-top:10px;color:rgba(255,255,255,.6);font-size:14px}}
/* 떠 있는 메뉴 */
.ed-fm{{position:fixed;right:18px;top:50%;transform:translateY(-50%);width:140px;z-index:90;display:flex;flex-direction:column;gap:6px}}
.ed-fm a{{display:block;background:#101115;color:#fff;text-decoration:none;font-size:13px;font-weight:700;text-align:center;padding:12px 8px;border-radius:8px;border:1px solid rgba(255,255,255,.12);box-shadow:0 6px 16px rgba(0,0,0,.2)}}
.ed-fm a:hover{{background:var(--accent)}}.ed-fm-top{{background:#fff!important;color:#101115!important}}
@media(max-width:1100px){{.ed-fm{{display:none}}}}
/* 연도 타임라인 */
.ed-yr{{list-style:none;padding:0;margin:20px 0 0}}.ed-yr li{{display:flex;align-items:baseline;gap:22px;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.1)}}
.ed-yr em{{font-style:normal;font-family:'Playfair Display',serif;font-size:clamp(28px,3vw,40px);color:#fff;min-width:110px;text-decoration:underline;text-underline-offset:8px;text-decoration-thickness:1px}}
.ed-yr span{{color:rgba(255,255,255,.85);font-size:16px}}
/* 실적 띠 · 별점 띠 */
.ed-sb{{overflow:hidden;padding:20px 0}}.ed-sb-t{{display:flex;width:max-content;animation:edmq 44s linear infinite}}
.ed-sb-i{{flex:0 0 auto;width:200px;text-align:center;padding:26px 10px;border-radius:50%;margin:0 6px}}
.ed-sb-i p{{margin:0;font-family:var(--en)}}.ed-sb-i b{{font-size:44px;color:#b9bec8;font-weight:800}}.ed-sb-i small{{font-size:16px;color:#b9bec8}}
.ed-sb-i span{{display:block;font-size:13px;color:var(--muted);margin-top:6px}}
.ed-sb-i.hi{{background:radial-gradient(circle,#fff 40%,color-mix(in srgb,var(--accent) 25%,transparent) 70%,transparent 72%)}}.ed-sb-i.hi b,.ed-sb-i.hi small{{color:var(--ink)}}
.ed-sr-c{{flex:0 0 260px;margin:0 8px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:20px;text-align:center}}
.ed-sr-s{{color:#f5b301;letter-spacing:2px;margin:0 0 8px}}.ed-sr-c p{{font-size:14px;line-height:1.6;color:var(--ink);margin:0 0 8px}}.ed-sr-c small{{color:var(--muted)}}
/* 말풍선 벽 */
.ed-bw-wall{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 14px;max-width:900px;margin:0 auto}}
.ed-bw-b{{background:rgba(10,14,40,.75);color:#fff;font-size:14px;padding:11px 18px;border-radius:6px;box-shadow:0 6px 16px rgba(0,0,0,.25)}}
.ed-bw-b.hl{{background:#0b0e22;color:#fff3a0;font-weight:700}}
.fx-on .ed-bw-b{{animation:edfloat 5s ease-in-out infinite;animation-delay:var(--dl)}}
/* 고민 → 해결 */
.ed-cs-pre{{text-align:center;color:rgba(255,255,255,.6);margin:0 0 4px}}
.ed-cs{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:960px;margin:0 auto;align-items:start}}
.ed-cs-col{{display:flex;flex-direction:column;align-items:stretch;padding-top:calc(var(--k) * 34px)}}
.ed-cs-w{{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);padding:18px;text-align:left}}
.ed-cs-w em{{font-style:normal;font-family:var(--en);color:rgba(255,255,255,.5);font-size:13px}}.ed-cs-w p{{margin:6px 0 0;color:#fff;font-size:15px;line-height:1.55}}
.ed-cs-ar{{width:3px;height:44px;margin:0 auto;background:linear-gradient(var(--accent-light,#9fb6ff),transparent);position:relative}}
.ed-cs-ar:after{{content:"";position:absolute;left:-7px;bottom:-4px;border:8px solid transparent;border-top:10px solid var(--accent-light,#9fb6ff)}}
.ed-cs-f{{background:linear-gradient(160deg,var(--accent2),#0a0f2c);border:1px solid color-mix(in srgb,var(--accent) 60%,transparent);padding:22px 20px;text-align:left;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.ed-cs-f span{{display:inline-block;background:var(--accent);color:#fff;font-size:12px;font-weight:800;padding:4px 10px;border-radius:999px}}.ed-cs-f p{{color:#fff;font-size:15.5px;line-height:1.65;margin:12px 0 0}}
/* 강점 배지 */
.ed-ob{{position:relative;width:min(560px,100%);aspect-ratio:1/1;margin:0 auto}}
.ed-ob-ring{{position:absolute;inset:0;width:100%;height:100%;fill:none;stroke:var(--line);stroke-width:1.2;stroke-dasharray:4 6}}
.fx-on .ed-ob-ring{{animation:edspin 60s linear infinite}}
.ed-ob img{{position:absolute;left:50%;bottom:0;transform:translateX(-50%);max-height:92%;max-width:70%}}.ed-ob-empty{{position:absolute;inset:22%;border-radius:50%;background:var(--alt)}}
.ed-ob-b{{position:absolute;width:132px;height:150px;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:linear-gradient(160deg,#fff,var(--alt));display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 14px;filter:drop-shadow(0 8px 16px rgba(0,0,0,.12))}}
.ed-ob-b small{{font-size:11.5px;color:var(--accent);line-height:1.35}}.ed-ob-b b{{font-size:20px;color:var(--ink);margin-top:4px}}
.ed-ob-b.tl{{left:0;top:14%}}.ed-ob-b.tr{{right:0;top:22%}}.ed-ob-b.bl{{left:6%;bottom:12%}}
.fx-on .ed-ob-b{{animation:edfloat 6s ease-in-out infinite}}.fx-on .ed-ob-b.tr{{animation-delay:-2s}}.fx-on .ed-ob-b.bl{{animation-delay:-4s}}
.ed-ob-t{{text-align:center;font-family:var(--head);font-weight:800;font-size:clamp(20px,2.4vw,30px);letter-spacing:-.03em;margin:30px 0 0;color:var(--ink);border-left:3px solid var(--accent);display:table;margin-left:auto;margin-right:auto;padding-left:14px}}
/* 강사 편지 */
.ed-lt2-b p{{color:rgba(255,255,255,.78);font-size:16px;line-height:1.95;margin:0 0 22px}}
.ed-lt2-last{{font-family:var(--head);font-weight:800;font-size:clamp(20px,2.2vw,26px);color:#fff;margin:34px 0 0}}
.ed-lt2-sign{{font-family:var(--en);font-style:italic;font-size:30px;color:var(--accent-light,#9fb6ff);margin:22px 0 0;transform:rotate(-6deg)}}
@media(max-width:860px){{
 .ed-sn-wm{{margin-top:-90px}}.ed-sn-ph{{max-width:86%}}
 .ed-ts3{{grid-template-columns:1fr;background:#141518}}.ed-ts3-l{{background:#d9dadd;align-items:center;text-align:center;padding:36px 20px}}.ed-ts3-ph{{max-height:420px}}.ed-ts3-r{{padding:30px 22px 50px;text-align:center}}
 .ed-tg-in,.ed-lb-in{{grid-template-columns:1fr}}.ed-tg-ph{{margin-bottom:-40px;max-height:420px}}
 .ed-pb-ph{{max-width:90%}}.ed-pb-bar{{flex-direction:column;gap:10px;border-radius:18px;padding:14px}}
 .ed-cs{{grid-template-columns:1fr}}.ed-cs-col{{padding-top:0}}
 .ed-ob-b{{width:104px;height:118px}}.ed-ob-b b{{font-size:16px}}
}}
@media (prefers-reduced-motion: reduce){{.ed-sb-t,.ed-sw i,.ed-bub,.ed-lb-stk svg,.ed-bw-b,.ed-ob-ring,.ed-ob-b{{animation:none!important}}}}

/* [v19] 포인트 색 */
.ed-brk-pre,.ed-brk-l{{color:var(--pop)}}.ed-tg-ck{{background:var(--pop)}}.ed-fl-r{{color:var(--accent2)}}.ed-cs-f span{{background:var(--pop);color:#0B1230}}

/* [v20] 자리 채움 없는 정돈된 요소 */
.ed-feat{{text-align:left;border-top:2px solid var(--accent);padding-top:18px}}
.ed-feat-n{{font-family:var(--en);font-weight:800;font-size:30px;color:var(--accent);line-height:1;margin-bottom:12px}}
.ed-feat p span{{display:block;font-size:13px;letter-spacing:.04em;color:var(--muted);margin-bottom:6px}}.ed-feat p b{{font-size:16px;line-height:1.6;color:var(--ink)}}
.ed-bigno{{font-family:var(--en);font-weight:800;font-size:clamp(120px,16vw,220px);line-height:1;color:transparent;-webkit-text-stroke:1.5px var(--accent);opacity:.5}}
"""


# ══════════════════════════════════════════════════════════════
# [v22] NX 디자인 시스템 — Supahero·Dribbble·NOOK·Mobbin 류 상위 웹사이트 패턴
#   스위스 타이포 / 호라이즌 글로우 / 페이퍼 매거진 / 벤토 컬러
#   같은 블록 데이터를 쓰되, 렌더러·CSS를 통째로 새 디자인으로 그린다.
# ══════════════════════════════════════════════════════════════
NX_THEMES = {
    "nx_swiss":   {"name": "스위스 타이포 (대형 활자·그리드)", "heroes": ["stack", "index"],
                   "tk": {"bg": "#F3F2EE", "bg2": "#E9E7E1", "ink": "#0E0E0E", "sub": "#5C5C5C", "line": "#0E0E0E",
                          "acc": "#FF3B1F", "acc2": "#0E0E0E", "card": "#FFFFFF", "dark": "#0E0E0E", "on": "#F3F2EE",
                          "en": "'Space Grotesk'", "disp": "var(--sans)", "dw": "800"}},
    "nx_horizon": {"name": "호라이즌 글로우 (다크·빛 번짐)", "heroes": ["glow", "orbit"],
                   "tk": {"bg": "#07080D", "bg2": "#0D0F18", "ink": "#F4F6FF", "sub": "rgba(232,236,255,.62)", "line": "rgba(255,255,255,.10)",
                          "acc": "#7C5CFF", "acc2": "#22D3EE", "card": "rgba(255,255,255,.04)", "dark": "#04050A", "on": "#F4F6FF",
                          "en": "'Space Grotesk'", "disp": "var(--sans)", "dw": "700"}},
    "nx_paper":   {"name": "페이퍼 매거진 (세리프·지면)", "heroes": ["magazine", "cover"],
                   "tk": {"bg": "#F1ECE3", "bg2": "#E8E1D4", "ink": "#1C1A16", "sub": "#6B655B", "line": "#1C1A16",
                          "acc": "#9A3B22", "acc2": "#1C1A16", "card": "#F8F4EC", "dark": "#1C1A16", "on": "#F1ECE3",
                          "en": "'Playfair Display'", "disp": "'Noto Serif KR',serif", "dw": "600"}},
    "nx_bento":   {"name": "벤토 컬러 (카드 그리드·포인트 컬러)", "heroes": ["bento"],
                   "tk": {"bg": "#F6F6F3", "bg2": "#ECECE7", "ink": "#111111", "sub": "#5F6066", "line": "rgba(0,0,0,.08)",
                          "acc": "#2F5BFF", "acc2": "#C8F560", "card": "#FFFFFF", "dark": "#111111", "on": "#FFFFFF",
                          "en": "'Space Grotesk'", "disp": "var(--sans)", "dw": "800", "peach": "#FFB38A", "lilac": "#D7C8FF"}},
}
NX_FONT_FAMS = "family=Space+Grotesk:wght@400;500;700&family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Noto+Serif+KR:wght@500;600;700"

def _nx_e(t) -> str:
    return _ed_esc(t)

def _nx_btns(x, light=False):
    a = x.get("anchors") or {}
    bs = []
    tgt = a.get("course_stages") or a.get("flow") or a.get("points") or a.get("prologue")
    if tgt:
        bs.append((f"#{tgt}", "강좌 살펴보기", "ghost"))
    if a.get("pass_box"):
        bs.append((f"#{a['pass_box']}", "수강 신청", "fill"))
    elif a.get("video"):
        bs.append((f"#{a['video']}", "OT 보기", "fill"))
    if not bs:
        return ""
    return '<div class="nx-btns">' + "".join(
        f'<a class="nx-btn {k}" href="{h}">{_nx_e(t)}<i>→</i></a>' for h, t, k in bs[:2]) + '</div>'

def _nx_hero(b, x):
    th = x.get("nx_theme")
    v = b.get("variant") if b.get("variant") in NX_THEMES[th]["heroes"] else NX_THEMES[th]["heroes"][0]
    wm = strip_hanja(str(b.get("wordmark") or x.get("label") or ""))
    kicker, sub = b.get("kicker", ""), b.get("sub", "")
    slogan = [t.strip() for t in str(b.get("slogan") or "").split("/") if t.strip()]
    en = b.get("en_line") or ""
    if len(en.split()) > 6:
        en = ""
    photo = x.get("photo")
    book = (x.get("books") or [None])[0]
    kv = _ed_img(x, "key_visual")
    hero_bg = _ed_img(x, "hero_bg")
    img = photo or book or kv
    subj, tgt, inst = x.get("subject", ""), x.get("target", ""), x.get("inst", "")
    year = str(get_season().get("year", ""))
    kws = [k for k in (x.get("kw") or []) if k][:6]

    if v == "stack":
        parts = [p for p in re.split(r"[,\s]+", wm) if p]
        lines = parts if 2 <= len(parts) <= 4 else [wm]
        big = "".join(f'<span>{_nx_e(p)}<b>.</b></span>' for p in lines)
        return (f'<section class="nx-hero nx-stack"><div class="nx-meta"><span>{_nx_e(year)} 수능 · {_nx_e(subj)}</span>'
                f'<span>{_nx_e(kicker)}</span><span>{_nx_e(inst)}</span></div>'
                f'<h1 class="nx-stack-h">{big}</h1>'
                + (f'<img class="nx-stack-ph" src="{img}" alt="">' if img else '<i class="nx-dot" aria-hidden="true"></i>')
                + f'<div class="nx-stack-foot"><p>{_nx_e(sub)}</p>{_nx_btns(x)}<span class="nx-scroll">SCROLL ↓</span></div></section>')

    if v == "index":
        fs = max(48, min(220, int(1500 / max(len(wm), 4))))
        cells = [("과목", subj), ("대상", tgt), ("강사", (inst + " 선생님") if inst else ""), ("한 줄", kicker)]
        grid = "".join(f'<div><small>{_nx_e(k)}</small><b>{_nx_e(v_)}</b></div>' for k, v_ in cells if v_)
        return (f'<section class="nx-hero nx-index">'
                + (f'<div class="nx-index-img" style="background-image:url(\'{hero_bg or img}\')"></div>' if (hero_bg or img) else "")
                + f'<p class="nx-eyebrow">{_nx_e(en or (year + " EDITION"))}</p>'
                f'<h1 class="nx-index-h" style="font-size:clamp(44px,{min(16.0, 120 / max(len(wm), 4)):.1f}vw,{fs}px)">{_nx_e(wm)}</h1>'
                f'<div class="nx-index-grid">{grid}</div>'
                f'<div class="nx-index-foot"><p>{_nx_e(sub)}</p>{_nx_btns(x)}</div></section>')

    if v == "glow":
        head = " ".join(slogan) if slogan else (kicker or wm)
        chips = "".join(f'<span><i>{k + 1:02d}</i>{_nx_e(t)}</span>' for k, t in enumerate(kws[:4]))
        return (f'<section class="nx-hero nx-glow"><div class="nx-glow-grid" aria-hidden="true"></div><div class="nx-glow-arc" aria-hidden="true"></div>'
                f'<div class="nx-glow-in"><p class="nx-pill">{_nx_e(wm)} <em>{_nx_e(year)}</em></p>'
                f'<h1 class="nx-glow-h">{_nx_e(head)}</h1><p class="nx-glow-s">{_nx_e(sub)}</p>{_nx_btns(x)}'
                + (f'<div class="nx-glass"><div class="nx-glass-bar"><i></i><i></i><i></i><b>{_nx_e(wm)}</b></div><div class="nx-glass-row">{chips}</div></div>' if chips else "")
                + (f'<img class="nx-glow-ph" src="{photo}" alt="">' if photo else "") + '</div></section>')

    if v == "orbit":
        ring = "".join(f'<span style="--a:{int(360 / max(len(kws), 1) * k)}deg"><b>{_nx_e(t)}</b></span>' for k, t in enumerate(kws))
        return (f'<section class="nx-hero nx-orbit"><div class="nx-glow-arc" aria-hidden="true"></div>'
                f'<div class="nx-ring" aria-hidden="true">{ring}</div>'
                f'<div class="nx-orbit-in"><p class="nx-eyebrow">{_nx_e(en or kicker)}</p><h1 class="nx-orbit-h">{_nx_e(wm)}</h1>'
                f'<p class="nx-glow-s">{_nx_e(sub or kicker)}</p>{_nx_btns(x)}</div></section>')

    if v == "magazine":
        head = "<br>".join(_nx_e(t) for t in (slogan or [kicker]))
        right = (f'<figure class="nx-mag-fig"><img src="{img}" alt=""></figure>' if img
                 else f'<div class="nx-mag-num" aria-hidden="true">{_nx_e(year[-2:] or "N")}</div>')
        return (f'<section class="nx-hero nx-mag"><div class="nx-mast"><span>VOL. {_nx_e(year)}</span><b>{_nx_e(wm)}</b><span>{_nx_e(subj)} · {_nx_e(inst)}</span></div>'
                f'<div class="nx-mag-g"><div><p class="nx-mag-en">{_nx_e(en or "The Essential Edition")}</p><h1 class="nx-mag-h">{head}</h1>'
                f'<p class="nx-mag-s">{_nx_e(sub)}</p>{_nx_btns(x)}</div>{right}</div>'
                f'<div class="nx-mast nx-mast-b"><span>{_nx_e(tgt)}</span><span>대성마이맥</span></div></section>')

    if v == "cover":
        return (f'<section class="nx-hero nx-cover"><div class="nx-cover-frame"><p class="nx-cover-top">{_nx_e(year)} · {_nx_e(subj)} · {_nx_e(inst)}</p>'
                f'<p class="nx-mag-en">{_nx_e(en or "A Book for the Exam")}</p><h1 class="nx-cover-h">{_nx_e(wm)}</h1>'
                f'<div class="nx-orn" aria-hidden="true"><i></i><b>✦</b><i></i></div><p class="nx-cover-k">{_nx_e(kicker)}</p>'
                + (f'<img class="nx-cover-img" src="{img}" alt="">' if img else "")
                + f'<p class="nx-mag-s" style="margin:18px auto 0">{_nx_e(sub)}</p>{_nx_btns(x)}</div></section>')

    # bento
    head = "<br>".join(_nx_e(t) for t in (slogan or [kicker or wm]))
    c_img = (f'<div class="nx-b nx-b-img" style="background-image:url(\'{img}\')"></div>' if img
             else f'<div class="nx-b nx-b-acc"><p class="nx-b-big">{_nx_e(en or wm)}</p></div>')
    return (f'<section class="nx-hero nx-bento"><div class="nx-bg">'
            f'<div class="nx-b nx-b-main"><p class="nx-pill dark">{_nx_e(year)} · {_nx_e(subj)}</p><h1>{head}</h1><p>{_nx_e(sub)}</p>{_nx_btns(x, True)}</div>'
            f'{c_img}'
            f'<div class="nx-b nx-b-lime"><small>COURSE</small><b>{_nx_e(wm)}</b></div>'
            f'<div class="nx-b nx-b-peach"><small>FOR</small><b>{_nx_e(tgt or kicker)}</b></div>'
            f'<div class="nx-b nx-b-strip"><small>WITH {_nx_e(inst)}</small><div class="nx-b-mq">' + ("".join(f"<span>{_nx_e(k)}</span><i>✦</i>" for k in (kws or [wm])) * 4) + '</div></div></div></section>')

def _nx_head(eyebrow, title, sub="", align="left"):
    return (f'<div class="nx-head {align}">' + (f'<p class="nx-eyebrow">{_nx_e(eyebrow)}</p>' if eyebrow else "")
            + f'<h2 class="nx-h">{_nx_e(title)}</h2>' + (f'<p class="nx-hsub">{_nx_e(sub)}</p>' if sub else "") + '</div>')

def nx_prologue(b, x):
    body = [t for t in (b.get("body") or []) if t]
    first, rest = (body[0], body[1:]) if body else ("", [])
    return (f'<section class="ed-sec nx-sec nx-pro"><div class="ed-in nx-split">'
            f'<div class="nx-sticky">{_nx_head(b.get("script") or "Prologue", b.get("title", ""), b.get("sub", ""))}</div>'
            f'<div><p class="nx-lead">{_nx_e(first)}</p>' + "".join(f'<p class="nx-p">{_nx_e(t)}</p>' for t in rest)
            + (f'<p class="nx-close">{_nx_e(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></div></section>')

def nx_statement(b, x):
    line = str(b.get("line", ""))
    parts = re.split(r"([,，])", line, maxsplit=1)
    html_line = (f'{_nx_e(parts[0])}{_nx_e(parts[1])} <em>{_nx_e(parts[2].strip())}</em>' if len(parts) == 3 else _nx_e(line))
    return (f'<section class="ed-sec nx-sec nx-stmt"><div class="ed-in"><p class="nx-stmt-l">{html_line}</p>'
            + (f'<p class="nx-hsub">{_nx_e(b.get("sub"))}</p>' if b.get("sub") else "") + '</div></section>')

def nx_points(b, x):
    pts = [p for p in (b.get("points") or []) if isinstance(p, dict)]
    rows = "".join(
        f'<div class="nx-row"><span class="nx-row-n">{k + 1:02d}</span><b class="nx-row-k">{_nx_e(str(p.get("keyword", "")).strip("「」"))}</b>'
        f'<div class="nx-row-t"><h4>{_nx_e(p.get("line", ""))}</h4><p>{_nx_e(p.get("desc", ""))}</p></div><i class="nx-row-a">→</i></div>'
        for k, p in enumerate(pts))
    return (f'<section class="ed-sec nx-sec"><div class="ed-in">{_nx_head("Why", b.get("title_ko") or "기획 의도", b.get("title_en") if b.get("title_en") != x.get("label") else "")}'
            f'<div class="nx-rows">{rows}</div></div></section>')

def nx_flow(b, x):
    steps = [s_ for s_ in (b.get("steps") or []) if isinstance(s_, dict)]
    cards = "".join(f'<div class="nx-step"><span>STEP {k + 1:02d}</span><h4>{_nx_e(s_.get("label", ""))}</h4><p>{_nx_e(s_.get("desc", ""))}</p></div>'
                    for k, s_ in enumerate(steps))
    return (f'<section class="ed-sec nx-sec nx-alt"><div class="ed-in nx-split">'
            f'<div class="nx-sticky">{_nx_head("Process", b.get("title", ""))}'
            + (f'<p class="nx-result">{_nx_e(b.get("result"))}</p>' if b.get("result") else "")
            + f'</div><div class="nx-steps">{cards}</div></div></section>')

def nx_cascade(b, x):
    pairs = [p for p in (b.get("pairs") or []) if isinstance(p, dict)]
    rows = "".join(f'<div class="nx-qa"><p class="nx-q">“{_nx_e(p.get("worry", ""))}”</p><div class="nx-a"><span>{_nx_e(p.get("tag", ""))}</span><p>{_nx_e(p.get("fix", ""))}</p></div></div>'
                   for p in pairs)
    return (f'<section class="ed-sec nx-sec"><div class="ed-in">{_nx_head(b.get("pre") or "Q&A", b.get("title", ""))}<div class="nx-qas">{rows}</div></div></section>')

def nx_three_col(b, x):
    items = [it for it in (b.get("items") or []) if isinstance(it, dict)][:4]
    cells = ""
    for k, it in enumerate(items):
        cls = "nx-bc big" if k == 0 else ("nx-bc dark" if k == 1 else "nx-bc acc" if k == 2 else "nx-bc")
        cells += (f'<div class="{cls}"><span class="nx-bc-n">{_nx_e(it.get("no") or f"{k + 1:02d}")}</span>'
                  f'<small>{_nx_e(it.get("small", ""))}</small><h4>{_nx_e(it.get("title", ""))}</h4><p>{_nx_e(it.get("desc", ""))}</p></div>')
    return (f'<section class="ed-sec nx-sec nx-alt"><div class="ed-in">{_nx_head(b.get("title_en") or "Features", b.get("title_ko", ""))}'
            f'<div class="nx-bento-g">{cells}</div></div></section>')

def nx_quote(b, x):
    body = "".join(f'<p class="nx-p">{_nx_e(t)}</p>' for t in (b.get("body") or []))
    return (f'<section class="ed-sec nx-sec nx-dark"><div class="ed-in" style="max-width:900px">'
            f'<p class="nx-eyebrow">{_nx_e(b.get("chapter") or "Method")}</p><blockquote class="nx-bq">{_nx_e(b.get("title", ""))}</blockquote>'
            + (f'<p class="nx-lead">{_nx_e(b.get("lead"))}</p>' if b.get("lead") else "") + body
            + (f'<p class="nx-close">{_nx_e(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></section>')

def nx_target(b, x):
    rows = ""
    for it in (b.get("checks") or []):
        t, d = (it.get("title", ""), it.get("desc", "")) if isinstance(it, dict) else (str(it), "")
        rows += f'<li><i>✓</i><div><b>{_nx_e(t)}</b>' + (f'<span>{_nx_e(d)}</span>' if d else "") + '</div></li>'
    return (f'<section class="ed-sec nx-sec"><div class="ed-in nx-split"><div class="nx-sticky">{_nx_head("For you", b.get("title") or "이런 학생에게", b.get("sub", ""))}</div>'
            f'<ul class="nx-list">{rows}</ul></div></section>')

def nx_video(b, x):
    m = re.search(r"(?:youtu\.be/|v=|embed/|shorts/)([A-Za-z0-9_-]{11})", x.get("video") or "")
    if m:
        inner = (f'<iframe src="https://www.youtube.com/embed/{m.group(1)}" title="OT" loading="lazy" allowfullscreen '
                 'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"></iframe>')
    elif x.get("sb"):
        inner = '<div class="ed-wire"><b>OT 영상 영역 · 16:9</b><span>유튜브 링크를 넣으면 실제 영상이 들어갑니다</span></div>'
    else:
        return ""
    return (f'<section class="ed-sec nx-sec nx-dark"><div class="ed-in">{_nx_head(b.get("label") or "Orientation", b.get("title", ""), align="center")}'
            f'<div class="nx-video">{inner}</div></div></section>')

def nx_pass(b, x):
    p = x.get("pass") or {}
    if not (p.get("name") or p.get("price")) and not x.get("sb"):
        return ""
    inc = [t for t in str(p.get("includes") or "").splitlines() if t.strip()]
    orig, price = _ed_won(p.get("orig", "")), _ed_won(p.get("price", ""))
    disc = str(p.get("disc", "") or "").strip()
    if re.fullmatch(r"\d+(\.\d+)?", disc):
        disc += "%"
    link = _ed_safe_url(p.get("link"))
    btn = (f'<a class="nx-btn fill wide" href="{_ehtml.escape(link)}" data-cta="purchase">구매하기<i>→</i></a>' if link
           else '<span class="nx-btn fill wide off">구매 링크 입력 필요</span>')
    img = (x.get("books") or [None])[0]
    return (f'<section class="ed-sec nx-sec nx-alt"><div class="ed-in">{_nx_head("Enroll", b.get("title") or "수강 신청", align="center")}'
            f'<div class="nx-price">' + (f'<img src="{img}" alt="">' if img else "")
            + f'<div class="nx-price-l"><small>PACKAGE</small><h4>{_nx_e(p.get("name") or "[상품명 입력]")}</h4>'
            + ("<ul>" + "".join(f"<li>{_nx_e(t)}</li>" for t in inc) + "</ul>" if inc else "") + '</div>'
            f'<div class="nx-price-r">' + (f'<span class="nx-disc">{_nx_e(disc)}</span>' if disc else "")
            + (f'<s>{_nx_e(orig)}</s>' if orig else "") + f'<b>{_nx_e(price or "[가격 입력]")}</b>{btn}</div></div></div></section>')

def nx_closing(b, x):
    en = b.get("en") or x.get("label", "")
    unit = f'<span>{_nx_e(en)}</span><i>✦</i>'
    return (f'<section class="ed-sec nx-sec nx-dark nx-closing"><div class="nx-close-mq" aria-hidden="true"><div>{unit * 6}</div></div>'
            f'<div class="ed-in" style="text-align:center"><h2 class="nx-close-h">{_nx_e(b.get("title", ""))}</h2>'
            + (f'<p class="nx-hsub">{_nx_e(b.get("sub"))}</p>' if b.get("sub") else "")
            + f'<div style="display:flex;justify-content:center">{_nx_btns(x)}</div></div></section>')

def nx_stats(b, x):
    rows = x.get("stats") or []
    if not rows:
        return ""
    cells = "".join(f'<div><p><b data-count="{_ehtml.escape(re.sub(r"[^0-9.]", "", r[0]) or r[0])}">{_nx_e(r[0])}</b><small>{_nx_e(r[1])}</small></p><span>{_nx_e(r[2])}</span></div>'
                    for r in rows[:6])
    return f'<section class="ed-sec nx-sec"><div class="ed-in">{_nx_head("Numbers", b.get("title", ""), b.get("sub", ""))}<div class="nx-kpi">{cells}</div></div></section>'

def nx_reviews(b, x):
    revs = x.get("reviews") or []
    if not revs:
        return ""
    cards = "".join(f'<figure class="nx-rv"><blockquote>“{_nx_e(t)}”</blockquote><figcaption><b>{_nx_e(n)}</b><span>{_nx_e(c)}</span></figcaption></figure>'
                    for c, n, t in revs[:9])
    return f'<section class="ed-sec nx-sec nx-alt"><div class="ed-in">{_nx_head("Reviews", b.get("title", ""), b.get("sub", ""))}<div class="nx-rvs">{cards}</div></div></section>'

def nx_credentials(b, x):
    items = x.get("career") or []
    if not items:
        return ""
    rows = "".join(f'<li><span>{k + 1:02d}</span>{_nx_e(t)}</li>' for k, t in enumerate(items))
    ph = x.get("photo")
    return (f'<section class="ed-sec nx-sec"><div class="ed-in nx-split">'
            + (f'<div class="nx-cr-ph"><img src="{ph}" alt=""></div>' if ph else f'<div class="nx-sticky">{_nx_head("Instructor", b.get("title") or x.get("inst", ""))}</div>')
            + f'<div>' + (_nx_head("Instructor", b.get("title") or x.get("inst", ""), b.get("sub", "")) if ph else "")
            + f'<ul class="nx-cr">{rows}</ul></div></div></section>')

def nx_marquee(b, x):
    words = [str(w) for w in (b.get("words") or []) if str(w).strip()] or [x.get("label", "")]
    unit = "".join(f"<span>{_nx_e(w)}</span><i>✦</i>" for w in words)
    return f'<div class="nx-mq" aria-hidden="true"><div>{unit * 4}</div></div>'

def nx_nav(navs, x):
    if not navs:
        return ""
    links = "".join(f'<a href="#{i}">{_nx_e(l)}</a>' for i, l in navs[:7])
    cta = (f'<a class="nx-nav-cta" href="#{x["anchors"]["pass_box"]}">수강 신청</a>' if (x.get("anchors") or {}).get("pass_box") else "")
    return f'<nav class="nx-nav"><b>{_nx_e(x.get("label", ""))}</b><div>{links}</div>{cta}</nav>'

NX_RENDERERS = {"hero": _nx_hero, "prologue": nx_prologue, "statement": nx_statement, "points": nx_points, "flow": nx_flow,
                "cascade": nx_cascade, "three_col": nx_three_col, "quote": nx_quote, "target": nx_target, "video": nx_video,
                "pass_box": nx_pass, "closing": nx_closing, "stats": nx_stats, "reviews": nx_reviews,
                "credentials": nx_credentials, "marquee": nx_marquee, "quick_nav": lambda b, x: ""}

def nx_css(theme: str) -> str:
    tk = NX_THEMES[theme]["tk"]
    root = ("#dm-promo-wrap{" + ";".join(f"--{k}:{v}" for k, v in tk.items() if k not in ("en", "disp", "dw"))
            + f";--nxen:{tk['en']},var(--sans);--disp:{tk['disp']};--dw:{tk['dw']};background:var(--bg);color:var(--ink)}}")
    return root + NX_CSS_BASE + NX_CSS_THEME.get(theme, "")

NX_CSS_BASE = r"""
.nx-sec{background:var(--bg);color:var(--ink);padding:140px 32px}
.nx-sec .ed-in{max-width:1160px}
.nx-alt{background:var(--bg2)}
.nx-dark{background:var(--dark);color:var(--on);--ink:var(--on);--sub:rgba(255,255,255,.62);--line:rgba(255,255,255,.14)}
.nx-eyebrow{font-family:var(--nxen);font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--acc);margin:0 0 18px;display:flex;align-items:center;gap:10px}
.nx-eyebrow:before{content:"";width:22px;height:1px;background:currentColor}
.nx-head.center{text-align:center}.nx-head.center .nx-eyebrow{justify-content:center}
.nx-h{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(34px,4.2vw,60px);line-height:1.12;letter-spacing:-.04em;margin:0;color:var(--ink)}
.nx-hsub{font-size:17px;line-height:1.7;color:var(--sub);margin:18px 0 0;max-width:560px}
.nx-head.center .nx-hsub{margin-left:auto;margin-right:auto}
.nx-split{display:grid;grid-template-columns:.9fr 1.1fr;gap:80px;align-items:start}
.nx-sticky{position:sticky;top:110px}.nx-split .nx-h{font-size:clamp(30px,3.4vw,50px)}
.nx-lead{font-family:var(--disp);font-size:clamp(22px,2.2vw,30px);line-height:1.55;letter-spacing:-.025em;font-weight:600;margin:0 0 28px;color:var(--ink)}
.nx-p{font-size:17px;line-height:1.85;color:var(--sub);margin:0 0 18px}
.nx-close{font-weight:700;font-size:18px;margin:34px 0 0;padding-top:22px;border-top:1px solid var(--line);color:var(--ink)}
.nx-btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:34px}
.nx-btn{display:inline-flex;align-items:center;gap:14px;padding:16px 22px 16px 26px;border-radius:999px;font-weight:700;font-size:15px;text-decoration:none;transition:transform .25s,background .25s,color .25s}
.nx-btn i{font-style:normal;transition:transform .25s}.nx-btn:hover i{transform:translateX(4px)}
.nx-btn.fill{background:var(--ink);color:var(--bg)}.nx-btn.ghost{border:1px solid var(--line);color:var(--ink)}
.nx-btn.wide{width:100%;justify-content:center;margin-top:18px}.nx-btn.off{opacity:.45;cursor:not-allowed}
.nx-hero{position:relative;overflow:hidden;background:var(--bg);color:var(--ink)}
.nx-pill{display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border:1px solid var(--line);border-radius:999px;font-size:13px;font-weight:600;margin:0}
.nx-pill em{font-style:normal;color:var(--acc)}
/* 내비 */
.nx-nav{position:sticky;top:14px;z-index:100;display:flex;align-items:center;gap:20px;max-width:1160px;margin:14px auto -64px;padding:10px 10px 10px 22px;border-radius:999px;background:color-mix(in srgb,var(--bg) 72%,transparent);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid var(--line);box-shadow:0 8px 30px rgba(0,0,0,.08)}
.nx-nav b{font-size:14px;white-space:nowrap}.nx-nav div{display:flex;gap:4px;flex:1;overflow-x:auto;scrollbar-width:none}
.nx-nav div a{color:var(--sub);text-decoration:none;font-size:13.5px;padding:8px 12px;border-radius:999px;white-space:nowrap}.nx-nav div a:hover{background:var(--line);color:var(--ink)}
.nx-nav-cta{background:var(--acc);color:#fff!important;text-decoration:none;font-weight:700;font-size:13.5px;padding:10px 18px;border-radius:999px;white-space:nowrap}
/* stack */
.nx-stack{min-height:min(100vh,940px);padding:120px 40px 40px;display:flex;flex-direction:column}
.nx-meta{display:flex;justify-content:space-between;gap:20px;font-family:var(--nxen);font-size:13px;letter-spacing:.06em;border-top:1px solid var(--line);padding-top:14px}
.nx-stack-h{margin:auto 0 0;font-family:var(--disp);font-weight:900;font-size:clamp(64px,11.5vw,184px);line-height:.92;letter-spacing:-.065em;display:flex;flex-direction:column;position:relative;z-index:2}
.nx-stack-h b{color:var(--acc)}
.nx-stack-ph{position:absolute;right:4%;bottom:0;max-height:78%;max-width:42%;filter:grayscale(1) contrast(1.05);z-index:1}
.nx-dot{position:absolute;right:9%;top:24%;width:clamp(120px,16vw,240px);aspect-ratio:1;border-radius:50%;background:var(--acc)}
.nx-stack-foot{display:grid;grid-template-columns:1.2fr 1fr auto;align-items:end;gap:30px;margin-top:40px;border-top:1px solid var(--line);padding-top:22px;position:relative;z-index:2}
.nx-stack-foot p{margin:0;font-size:17px;line-height:1.6;max-width:440px}.nx-stack-foot .nx-btns{margin:0}
.nx-scroll{font-family:var(--nxen);font-size:12px;letter-spacing:.2em}
/* index */
.nx-index{min-height:min(100vh,900px);padding:150px 40px 40px;display:flex;flex-direction:column}
.nx-index-img{position:absolute;right:0;top:0;width:44%;height:62%;background:center/cover no-repeat;filter:grayscale(1)}
.nx-index-h{margin:auto 0 0;font-family:var(--disp);font-weight:900;line-height:.95;letter-spacing:-.06em;position:relative}
.nx-index-grid{display:grid;grid-template-columns:repeat(4,1fr);border-top:2px solid var(--ink);margin-top:30px}
.nx-index-grid div{padding:16px 16px 0 0;border-right:1px solid var(--line)}.nx-index-grid div:last-child{border:0}
.nx-index-grid small{display:block;font-family:var(--nxen);font-size:11.5px;letter-spacing:.14em;color:var(--sub);text-transform:uppercase}
.nx-index-grid b{display:block;margin-top:8px;font-size:16px;line-height:1.45}
.nx-index-foot{display:flex;justify-content:space-between;align-items:end;gap:30px;margin-top:34px}.nx-index-foot p{margin:0;max-width:460px;font-size:17px;line-height:1.6;color:var(--sub)}.nx-index-foot .nx-btns{margin:0}
/* glow */
.nx-glow,.nx-orbit{min-height:min(100vh,960px);display:flex;align-items:center;justify-content:center;text-align:center;padding:150px 24px 90px}
.nx-glow-grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:64px 64px;-webkit-mask-image:radial-gradient(70% 60% at 50% 40%,#000,transparent);mask-image:radial-gradient(70% 60% at 50% 40%,#000,transparent)}
.nx-glow-arc{position:absolute;left:50%;bottom:-62%;width:160%;aspect-ratio:2/1;transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,color-mix(in srgb,var(--acc) 70%,transparent),color-mix(in srgb,var(--acc2) 30%,transparent) 55%,transparent 72%);filter:blur(10px);opacity:.9}
.nx-glow-arc:before{content:"";position:absolute;inset:8% 10%;border-radius:50%;border-top:1.5px solid rgba(255,255,255,.55);filter:blur(1px)}
.nx-glow-in,.nx-orbit-in{position:relative;z-index:2;max-width:980px}
.nx-glow-h,.nx-orbit-h{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(46px,6.6vw,96px);line-height:1.04;letter-spacing:-.05em;margin:26px 0 0;background:linear-gradient(180deg,#fff 30%,rgba(255,255,255,.55));-webkit-background-clip:text;background-clip:text;color:transparent}
.nx-glow-s{font-size:18px;line-height:1.7;color:var(--sub);margin:22px auto 0;max-width:600px}
.nx-glow .nx-btns,.nx-orbit .nx-btns{justify-content:center}
.nx-glass{margin:56px auto 0;max-width:820px;border:1px solid rgba(255,255,255,.14);border-radius:18px;background:rgba(255,255,255,.04);backdrop-filter:blur(14px);box-shadow:0 30px 80px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.08);text-align:left}
.nx-glass-bar{display:flex;align-items:center;gap:7px;padding:12px 16px;border-bottom:1px solid rgba(255,255,255,.08)}.nx-glass-bar i{width:10px;height:10px;border-radius:50%;background:rgba(255,255,255,.18)}
.nx-glass-bar b{margin-left:10px;font-size:12.5px;color:var(--sub);font-weight:500}
.nx-glass-row{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:16px}
.nx-glass-row span{border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:16px;font-weight:700;font-size:16px;background:linear-gradient(180deg,rgba(255,255,255,.05),transparent)}
.nx-glass-row i{display:block;font-style:normal;font-family:var(--nxen);font-size:11.5px;color:var(--acc2);margin-bottom:10px;letter-spacing:.1em}
.nx-glow-ph{display:block;margin:-30px auto 0;max-height:420px;position:relative;z-index:-1;opacity:.9;-webkit-mask-image:linear-gradient(#000 60%,transparent);mask-image:linear-gradient(#000 60%,transparent)}
.nx-ring{position:absolute;left:50%;top:50%;width:min(860px,96vw);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;border:1px dashed rgba(255,255,255,.14);animation:nxspin 60s linear infinite}
.nx-ring span{position:absolute;left:50%;top:50%;transform:rotate(var(--a)) translate(calc(min(860px,96vw)/2)) rotate(calc(-1 * var(--a)))}
.nx-ring b{display:inline-block;transform:translate(-50%,-50%);padding:10px 18px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:rgba(10,12,22,.8);font-size:14px;white-space:nowrap;animation:nxspin 60s linear infinite reverse}
@keyframes nxspin{to{transform:translate(-50%,-50%) rotate(360deg)}}
.nx-ring{transform-origin:center}
/* magazine */
.nx-mag{padding:110px 40px 30px;min-height:min(100vh,940px);display:flex;flex-direction:column}
.nx-mast{display:flex;justify-content:space-between;align-items:center;border-top:2px solid var(--ink);border-bottom:1px solid var(--ink);padding:10px 0;font-family:var(--nxen);font-size:12.5px;letter-spacing:.14em;text-transform:uppercase}
.nx-mast b{font-family:var(--disp);font-size:15px;letter-spacing:0;text-transform:none}
.nx-mast-b{border-top:1px solid var(--ink);border-bottom:0;margin-top:auto}
.nx-mag-g{display:grid;grid-template-columns:1.2fr .8fr;gap:60px;align-items:center;padding:60px 0}
.nx-mag-en{font-family:var(--nxen);font-style:italic;font-size:clamp(18px,1.8vw,24px);color:var(--acc);margin:0 0 16px}
.nx-mag-h{font-family:var(--disp);font-weight:600;font-size:clamp(46px,6vw,92px);line-height:1.12;letter-spacing:-.04em;margin:0}
.nx-mag-s{font-size:17px;line-height:1.75;color:var(--sub);margin:24px 0 0;max-width:480px}
.nx-mag-fig{margin:0;border-radius:999px 999px 0 0;overflow:hidden;aspect-ratio:3/4;background:var(--bg2)}.nx-mag-fig img{width:100%;height:100%;object-fit:cover}
.nx-mag-num{font-family:var(--nxen);font-size:clamp(200px,26vw,380px);line-height:.8;color:transparent;-webkit-text-stroke:1.5px var(--ink);text-align:center}
.nx-cover{padding:120px 24px 80px;display:flex;justify-content:center}
.nx-cover-frame{max-width:760px;width:100%;text-align:center;border:1px solid var(--ink);outline:1px solid var(--ink);outline-offset:8px;padding:70px 50px}
.nx-cover-top{font-family:var(--nxen);font-size:12.5px;letter-spacing:.24em;text-transform:uppercase;margin:0 0 40px}
.nx-cover-h{font-family:var(--disp);font-weight:700;font-size:clamp(46px,7vw,100px);line-height:1.08;letter-spacing:-.04em;margin:0}
.nx-orn{display:flex;align-items:center;gap:16px;justify-content:center;margin:26px 0;color:var(--acc)}.nx-orn i{width:80px;height:1px;background:currentColor}
.nx-cover-k{font-family:var(--disp);font-size:20px;margin:0}.nx-cover-img{display:block;max-height:340px;margin:34px auto 0}
.nx-cover .nx-btns{justify-content:center}
/* bento hero */
.nx-bento{padding:110px 24px 40px}
.nx-bg{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:220px 220px 96px;gap:12px;max-width:1240px;margin:0 auto}
.nx-b.nx-b-strip{grid-column:1/-1;background:var(--lilac,#D7C8FF);display:flex;align-items:center;gap:24px;padding:0 28px;white-space:nowrap}
.nx-b-strip small{flex:0 0 auto;position:relative;z-index:2;background:var(--lilac,#D7C8FF);padding-right:14px}.nx-b-mq{display:inline-block;animation:edmq 30s linear infinite}.nx-b-mq span{font-weight:800;font-size:28px;letter-spacing:-.03em;margin:0 18px}.nx-b-mq i{font-style:normal;opacity:.5}
.nx-b{border-radius:28px;padding:28px;position:relative;overflow:hidden;background:var(--card)}
.nx-b small{font-family:var(--nxen);font-size:12px;letter-spacing:.16em;opacity:.7}.nx-b b{display:block;font-size:24px;line-height:1.25;margin-top:10px;letter-spacing:-.03em}
.nx-b-main{grid-column:span 2;grid-row:span 2;background:var(--ink);color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:40px}
.nx-b-main h1{font-family:var(--disp);font-weight:900;font-size:clamp(40px,4.6vw,68px);line-height:1.05;letter-spacing:-.055em;margin:auto 0 0}
.nx-b-main p{color:rgba(255,255,255,.7);font-size:16px;line-height:1.6;margin:18px 0 0}
.nx-b-main .nx-btn.fill{background:#fff;color:var(--ink)}.nx-b-main .nx-btn.ghost{color:#fff;border-color:rgba(255,255,255,.3)}
.nx-pill.dark{border-color:rgba(255,255,255,.25);color:#fff;align-self:flex-start}
.nx-b-img{grid-column:span 2;grid-row:span 1;background:center/cover no-repeat}
.nx-b-acc{grid-column:span 2;background:var(--acc);color:#fff;display:flex;align-items:flex-end}
.nx-b-big{font-family:var(--nxen);font-weight:700;font-size:clamp(28px,3vw,44px);line-height:1;margin:0;letter-spacing:-.03em}
.nx-b-lime{background:var(--acc2)}.nx-b-peach{background:var(--peach,#FFB38A)}.nx-b-ink{background:var(--lilac,#D7C8FF)}
.nx-b-ink i{position:absolute;right:24px;bottom:18px;font-style:normal;font-size:34px}
/* 문단 섹션 */
.nx-stmt{padding:150px 32px}.nx-stmt-l{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(34px,5vw,72px);line-height:1.18;letter-spacing:-.045em;margin:0;max-width:1100px}
.nx-stmt-l em{font-style:normal;color:var(--acc)}
.nx-rows{border-top:1px solid var(--line);margin-top:56px}
.nx-row{display:grid;grid-template-columns:70px 220px 1fr 40px;gap:24px;align-items:center;padding:34px 0;border-bottom:1px solid var(--line);transition:padding .3s,background .3s}
.nx-row:hover{padding-left:14px;background:color-mix(in srgb,var(--acc) 6%,transparent)}
.nx-row-n{font-family:var(--nxen);font-size:14px;color:var(--sub)}.nx-row-k{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(28px,3vw,42px);letter-spacing:-.04em}
.nx-row-t h4{margin:0 0 6px;font-size:18px}.nx-row-t p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.7}
.nx-row-a{font-style:normal;font-size:24px;color:var(--acc);transition:transform .3s}.nx-row:hover .nx-row-a{transform:translateX(6px)}
.nx-result{font-family:var(--disp);font-weight:var(--dw);font-size:22px;letter-spacing:-.03em;color:var(--acc);margin:30px 0 0}
.nx-steps{display:flex;flex-direction:column;gap:14px}
.nx-step{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:34px 34px 30px}
.nx-step span{font-family:var(--nxen);font-size:12.5px;letter-spacing:.16em;color:var(--acc)}.nx-step h4{font-family:var(--disp);font-size:30px;letter-spacing:-.04em;margin:12px 0 10px}.nx-step p{margin:0;color:var(--sub);line-height:1.75}
.nx-qas{margin-top:50px;display:grid;gap:14px}.nx-qa{display:grid;grid-template-columns:1fr 1.2fr;gap:24px;align-items:center;padding:26px 0;border-top:1px solid var(--line)}
.nx-q{font-family:var(--disp);font-size:clamp(20px,2vw,26px);letter-spacing:-.03em;margin:0;color:var(--sub)}.nx-a span{display:inline-block;background:var(--acc);color:#fff;font-size:12px;font-weight:700;padding:5px 12px;border-radius:999px}.nx-a p{margin:10px 0 0;font-size:16.5px;line-height:1.7}
.nx-bento-g{display:grid;grid-template-columns:1.3fr 1fr;grid-template-rows:auto auto;gap:14px;margin-top:56px}
.nx-bc{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:34px;position:relative;min-height:220px;display:flex;flex-direction:column;justify-content:flex-end}
.nx-bc.big{grid-row:span 2;min-height:460px;background:var(--ink);color:var(--bg);border:0}.nx-bc.big p{color:color-mix(in srgb,var(--bg) 70%,transparent)}
.nx-bc.dark{background:var(--bg)}.nx-bc.acc{background:var(--acc);color:#fff;border:0}.nx-bc.acc p{color:rgba(255,255,255,.82)}
.nx-bc-n{position:absolute;top:26px;left:34px;font-family:var(--nxen);font-size:56px;font-weight:700;line-height:1;opacity:.18}
.nx-bc small{font-family:var(--nxen);font-size:12px;letter-spacing:.14em;opacity:.7}.nx-bc h4{font-family:var(--disp);font-size:clamp(22px,2.2vw,30px);letter-spacing:-.035em;margin:8px 0 10px}.nx-bc p{margin:0;color:var(--sub);line-height:1.7}
.nx-bq{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(30px,3.8vw,52px);line-height:1.3;letter-spacing:-.04em;margin:0 0 36px;padding-left:28px;border-left:3px solid var(--acc)}
.nx-list{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.nx-list li{display:flex;gap:20px;padding:26px 0;border-bottom:1px solid var(--line)}.nx-list i{flex:0 0 34px;height:34px;border-radius:50%;background:var(--acc);color:#fff;font-style:normal;display:flex;align-items:center;justify-content:center;font-weight:800}
.nx-list b{display:block;font-size:19px;letter-spacing:-.02em}.nx-list span{display:block;color:var(--sub);margin-top:6px;line-height:1.65}
.nx-video{position:relative;aspect-ratio:16/9;border-radius:22px;overflow:hidden;margin-top:44px;border:1px solid var(--line)}.nx-video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.nx-price{display:grid;grid-template-columns:auto 1fr 360px;gap:36px;align-items:center;max-width:1000px;margin:50px auto 0;background:var(--card);border:1px solid var(--line);border-radius:28px;padding:36px}
.nx-price img{max-height:200px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.2))}
.nx-price-l small{font-family:var(--nxen);font-size:12px;letter-spacing:.16em;color:var(--acc)}.nx-price-l h4{font-size:22px;margin:8px 0 14px;letter-spacing:-.03em}.nx-price-l ul{margin:0;padding-left:18px;color:var(--sub);line-height:1.9}
.nx-price-r{border-left:1px solid var(--line);padding-left:36px}.nx-price-r s{display:block;color:var(--sub);font-size:16px}.nx-price-r b{display:block;font-family:var(--nxen);font-size:44px;letter-spacing:-.03em;line-height:1.1}
.nx-disc{display:inline-block;background:var(--acc);color:#fff;font-weight:800;font-size:13px;padding:5px 10px;border-radius:8px;margin-bottom:8px}
.nx-closing{padding:120px 24px 150px;overflow:hidden}
.nx-close-mq{white-space:nowrap;overflow:hidden;margin-bottom:60px}.nx-close-mq div{display:inline-block;animation:edmq 40s linear infinite}
.nx-close-mq span{font-family:var(--nxen);font-weight:700;font-size:clamp(60px,9vw,140px);letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1px rgba(255,255,255,.4);margin:0 30px}.nx-close-mq i{font-style:normal;color:var(--acc);font-size:40px;vertical-align:middle}
.nx-close-h{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(34px,4.6vw,66px);letter-spacing:-.045em;line-height:1.15;margin:0;color:var(--on)}
.nx-closing .nx-btn.fill{background:var(--on);color:var(--dark)}.nx-closing .nx-btn.ghost{color:var(--on)}
.nx-kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));border-top:1px solid var(--line);margin-top:50px}
.nx-kpi div{padding:30px 24px 10px 0;border-right:1px solid var(--line)}.nx-kpi div:last-child{border:0}
.nx-kpi p{margin:0;font-family:var(--nxen)}.nx-kpi b{font-size:clamp(46px,5vw,76px);letter-spacing:-.04em;font-weight:700}.nx-kpi small{font-size:20px;margin-left:4px}.nx-kpi span{display:block;color:var(--sub);margin-top:8px;font-size:14.5px}
.nx-rvs{columns:3 300px;column-gap:14px;margin-top:50px}
.nx-rv{break-inside:avoid;margin:0 0 14px;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:28px}
.nx-rv blockquote{margin:0;font-size:16.5px;line-height:1.75;letter-spacing:-.01em}.nx-rv figcaption{margin-top:18px;display:flex;justify-content:space-between;color:var(--sub);font-size:13.5px}
.nx-cr{list-style:none;margin:30px 0 0;padding:0;border-top:1px solid var(--line)}.nx-cr li{display:flex;gap:18px;padding:18px 0;border-bottom:1px solid var(--line);font-size:17px}.nx-cr span{font-family:var(--nxen);color:var(--acc)}
.nx-cr-ph img{width:100%;max-height:600px;object-fit:contain;object-position:bottom}
.nx-mq{background:var(--acc);color:#fff;overflow:hidden;white-space:nowrap;padding:22px 0}.nx-mq div{display:inline-block;animation:edmq 34s linear infinite}
.nx-mq span{font-family:var(--disp);font-weight:var(--dw);font-size:clamp(26px,3vw,40px);letter-spacing:-.03em;margin:0 28px}.nx-mq i{font-style:normal;opacity:.6}
@media(max-width:900px){
 .nx-sec{padding:90px 20px}.nx-split{grid-template-columns:1fr;gap:34px}.nx-sticky{position:static}
 .nx-nav{margin:10px 10px -60px;padding-left:16px}.nx-nav b{display:none}
 .nx-stack,.nx-index,.nx-mag{padding:100px 20px 28px}.nx-stack-foot,.nx-index-foot{grid-template-columns:1fr;display:grid}.nx-stack-ph{max-width:60%;opacity:.35}
 .nx-index-grid{grid-template-columns:1fr 1fr}.nx-index-img{width:100%;opacity:.25}
 .nx-mag-g{grid-template-columns:1fr}.nx-glass-row{grid-template-columns:1fr 1fr}
 .nx-bg{grid-template-columns:1fr 1fr;grid-template-rows:none;grid-auto-rows:minmax(140px,auto)}.nx-b-main{min-height:440px}.nx-b.nx-b-strip{min-height:80px}.nx-b-main{grid-column:span 2;grid-row:span 2}.nx-b-img,.nx-b-acc{grid-column:span 2}
 .nx-row{grid-template-columns:44px 1fr;gap:10px 16px}.nx-row-t{grid-column:2}.nx-row-a{display:none}
 .nx-qa{grid-template-columns:1fr}.nx-bento-g{grid-template-columns:1fr}.nx-bc.big{min-height:300px}
 .nx-price{grid-template-columns:1fr;text-align:center}.nx-price-r{border:0;padding:0}.nx-price img{margin:0 auto}
 .nx-cover-frame{padding:50px 22px}
}
@media (prefers-reduced-motion: reduce){.nx-ring,.nx-ring b,.nx-close-mq div,.nx-mq div{animation:none}}
"""

NX_CSS_THEME = {
 "nx_swiss": r"""
.nx-h,.nx-stmt-l{font-weight:900;letter-spacing:-.055em}
.nx-btn{border-radius:0}.nx-btn.fill{background:var(--acc);color:#fff}.nx-nav{border-radius:0;box-shadow:none;border:1px solid var(--ink)}
.nx-step,.nx-bc,.nx-price,.nx-rv,.nx-video{border-radius:0}.nx-bc.acc{background:var(--acc)}
.nx-list i{border-radius:0}
""",
 "nx_horizon": r"""
.nx-sec{background:var(--bg)}.nx-alt{background:var(--bg2)}
.nx-h,.nx-stmt-l,.nx-close-h{background:linear-gradient(180deg,#fff 40%,rgba(255,255,255,.6));-webkit-background-clip:text;background-clip:text;color:transparent}
.nx-stmt-l em{background:linear-gradient(90deg,var(--acc),var(--acc2));-webkit-background-clip:text;background-clip:text;color:transparent}
.nx-btn.fill{background:#fff;color:#07080D;box-shadow:0 0 30px rgba(124,92,255,.35)}.nx-btn.ghost{border-color:rgba(255,255,255,.2)}
.nx-bc.big{background:linear-gradient(160deg,#1a1440,#0b0d18);color:#fff;border:1px solid rgba(124,92,255,.35)}.nx-bc.big p{color:rgba(255,255,255,.7)}.nx-bc.acc{background:linear-gradient(135deg,var(--acc),var(--acc2))}
.nx-step,.nx-bc,.nx-price,.nx-rv{backdrop-filter:blur(8px)}.nx-price{box-shadow:0 0 80px rgba(124,92,255,.15)}
.nx-eyebrow{color:var(--acc2)}.nx-list i,.nx-a span,.nx-disc{background:linear-gradient(135deg,var(--acc),var(--acc2))}
.nx-nav{background:rgba(7,8,13,.6)}.nx-mq{background:linear-gradient(90deg,var(--acc),var(--acc2))}
""",
 "nx_paper": r"""
.nx-sec{padding:130px 40px}.nx-h,.nx-stmt-l,.nx-close-h,.nx-row-k,.nx-step h4,.nx-bc h4,.nx-bq,.nx-lead{font-family:var(--disp)}
.nx-btn{border-radius:0;font-family:var(--disp)}.nx-btn.fill{background:var(--ink);color:var(--bg)}.nx-btn.ghost{border-color:var(--ink)}
.nx-nav{border-radius:0;box-shadow:none;border:0;border-top:1px solid var(--ink);border-bottom:1px solid var(--ink);background:color-mix(in srgb,var(--bg) 90%,transparent)}
.nx-step,.nx-bc,.nx-price,.nx-rv,.nx-video{border-radius:0}.nx-bc.big{background:var(--ink)}.nx-bc.acc{background:var(--acc)}
.nx-eyebrow{font-style:italic;font-family:'Playfair Display',serif;letter-spacing:.02em;text-transform:none;font-size:17px}
.nx-rows{border-top:2px solid var(--ink)}.nx-list i{background:transparent;color:var(--acc);border:1px solid var(--acc)}
""",
 "nx_bento": r"""
.nx-sec{padding:110px 24px}.nx-sec .ed-in{max-width:1240px}
.nx-step,.nx-bc,.nx-price,.nx-rv{border:0;box-shadow:0 1px 0 rgba(0,0,0,.04)}
.nx-bc.dark{background:var(--acc2)}.nx-bc.acc{background:var(--acc)}.nx-bc:nth-child(4){background:var(--peach,#FFB38A)}
.nx-steps .nx-step:nth-child(2){background:var(--lilac,#D7C8FF)}.nx-steps .nx-step:nth-child(3){background:var(--acc2)}
.nx-btn.fill{background:var(--acc);color:#fff}.nx-list i{background:var(--ink)}
""",
}

NX_HERO_LABELS = {"stack": "NX 스위스 — 쌓인 대형 활자", "index": "NX 스위스 — 강좌명 한 줄 + 정보 그리드",
                  "glow": "NX 호라이즌 — 빛 번짐 + 글래스 패널", "orbit": "NX 호라이즌 — 키워드 궤도",
                  "magazine": "NX 페이퍼 — 매거진 표지", "cover": "NX 페이퍼 — 책 표지 프레임", "bento": "NX 벤토 — 카드 그리드 히어로"}
ED_HERO_VARIANTS.update(NX_HERO_LABELS)
for _k, _t in NX_THEMES.items():
    _tk = _t["tk"]
    ED_PACKS[_k] = {"name": _t["name"], "dark": _tk["dark"], "alt": _tk["bg2"], "accent": _tk["acc"], "accent2": _tk["ink"] if _k != "nx_horizon" else _tk["acc"],
                    "en": _tk["en"], "wm": "white", "head": "serif" if _k == "nx_paper" else "sans", "pop": _tk["acc"]}
    ED_THEMES[_k] = {"name": "★ " + _t["name"], "pack": _k, "tone": "nx", "heroes": list(_t["heroes"])}


# ══════════════════════════════════════════════════════════════
# [v23] MM 디자인 시스템 — 실제 대성마이맥 강좌 PR 페이지 문법
#   참고: 김승리 All Of KICE · 션티 KISS 2028 · 2028 대성패스 · 공감영어 이벤트 페이지
#   · 풀블리드 키비주얼 히어로(밤하늘·노을·글로우) + 큰 로고타입 + 강사 누끼
#   · 가운데 정렬 제목(작은 라벨 → 큰 2줄 제목, 핵심어만 포인트 컬러)
#   · 어두운 컨셉 섹션 ↔ 흰 섹션 교차 / 표형 커리큘럼 / 형광펜 강조 / 가격 바 구매 박스
# ══════════════════════════════════════════════════════════════
MM_THEMES = {
    "mm_midnight": {"name": "미드나잇 퍼플 (All Of KICE 계열)", "heroes": ["kv_split", "kv_photo", "kv_type"],
                    "tk": {"k1": "#07061A", "k2": "#1A1046", "k3": "#4A2470", "glow": "#9B6BFF", "dk": "#100D2C", "dk2": "#1B1745",
                           "tint": "#F4F0FE", "ink": "#16132B", "sub": "#5E5A73", "acc": "#A684FF", "acc2": "#6D3CFF",
                           "hl": "#FFD166", "hon": "#FFFFFF", "en": "'Montserrat'"}},
    "mm_ember": {"name": "차콜 레드 (KISS 계열)", "heroes": ["kv_photo", "kv_split", "kv_type"],
                 "tk": {"k1": "#0B0909", "k2": "#1E1514", "k3": "#3B1A16", "glow": "#FF3B2F", "dk": "#231D1C", "dk2": "#352D2B",
                        "tint": "#FFF2EF", "ink": "#1D1716", "sub": "#6A5F5C", "acc": "#FF5A4E", "acc2": "#E8352A",
                        "hl": "#FFE14A", "hon": "#FFFFFF", "en": "'Montserrat'"}},
    "mm_dusk": {"name": "선셋 네이비 (공감영어 계열)", "heroes": ["kv_type", "kv_photo", "kv_split"],
                "tk": {"k1": "#0A1330", "k2": "#2B2F63", "k3": "#E07E6C", "glow": "#FF9F7A", "dk": "#121B3F", "dk2": "#1E2A5A",
                       "tint": "#FFF1EC", "ink": "#1A1F33", "sub": "#62677A", "acc": "#FF8E76", "acc2": "#E8604A",
                       "hl": "#FFD9A1", "hon": "#FFFFFF", "en": "'Playfair Display'"}},
    "mm_ocean": {"name": "딥 블루 (신뢰·클린)", "heroes": ["kv_split", "kv_type", "kv_photo"],
                 "tk": {"k1": "#030B1C", "k2": "#08214A", "k3": "#0D4C8F", "glow": "#3FB5FF", "dk": "#061632", "dk2": "#0D2550",
                        "tint": "#EEF5FF", "ink": "#0F1A2E", "sub": "#58657A", "acc": "#4AA8FF", "acc2": "#1F6BFF",
                        "hl": "#C9F45A", "hon": "#FFFFFF", "en": "'Montserrat'"}},
    "mm_forest": {"name": "포레스트 골드 (클래식·프리미엄)", "heroes": ["kv_type", "kv_split", "kv_photo"],
                  "tk": {"k1": "#050E0A", "k2": "#0F2A1F", "k3": "#22493A", "glow": "#E2B86A", "dk": "#0B1C15", "dk2": "#14301F",
                         "tint": "#F6F2E7", "ink": "#16201B", "sub": "#5F6A62", "acc": "#D9AE5F", "acc2": "#B8893A",
                         "hl": "#F4E2B0", "hon": "#FFFFFF", "en": "'Playfair Display'"}},
    "mm_bright": {"name": "화이트 브랜드 (밝은 톤)", "heroes": ["kv_split", "kv_type", "kv_photo"],
                  "tk": {"k1": "#F3F6FF", "k2": "#E6EDFF", "k3": "#D3DFFF", "glow": "#7FA2FF", "dk": "#0E1A44", "dk2": "#18275C",
                         "tint": "#F1F5FF", "ink": "#0F1530", "sub": "#5A6280", "acc": "#2E5BFF", "acc2": "#1D44E0",
                         "hl": "#FFE36B", "hon": "#0F1530", "en": "'Montserrat'"}},
}
MM_FONT_FAMS = "family=Montserrat:ital,wght@0,600;0,800;0,900;1,700&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Great+Vibes"
MM_HERO_LABELS = {"kv_photo": "MM 키비주얼 — 강사 누끼 + 좌우 로고타입", "kv_split": "MM 키비주얼 — 프레임 로고 + 강사/교재",
                  "kv_type": "MM 키비주얼 — 대형 타이포 (사진 없이)"}
MM_PASTEL = ["#9DB7E6", "#F2A3A3", "#EEB58C", "#A9D69A", "#C6A8E2", "#8FD3CF"]

_MM_CTX = {"label": ""}

def _mm_fit(text, width_px, max_px, min_px=40):
    """글자 폭 추정으로 한 줄에 들어가는 글자 크기 (한글 1em · 영문 0.64em)"""
    def _w(ch):
        if "\uac00" <= ch <= "\ud7a3":
            return 1.0
        if ch in " ,.·'":
            return 0.32
        if ch in "-–":
            return 0.42
        if ch.isupper():
            return 0.76
        if ch.isdigit():
            return 0.66
        return 0.58
    em = sum(_w(ch) for ch in str(text or "")) or 1
    return int(max(min_px, min(max_px, width_px / em)))

def _mm_e(t) -> str:
    return _ed_esc(t)

def _mm_rich(t) -> str:
    """[[핵심어]]·‘따옴표’·「키워드」 → 포인트 컬러"""
    s = _ed_esc(str(t or ""))
    s = re.sub(r"\[\[(.+?)\]\]", r"<em>\1</em>", s)
    s = re.sub(r"「(.+?)」", r"<em>\1</em>", s)
    s = re.sub(r"(&#x27;|‘|')([^'‘’<]{1,14})(&#x27;|’|')", r"<em>‘\2’</em>", s)
    return s

def _mm_title(t) -> str:
    """쉼표·마침표에서 두 줄로 (실제 페이지처럼 2줄 제목)"""
    raw = re.sub(r"\[\[|\]\]", "", str(t or ""))
    s = _mm_rich(t)
    lab = _MM_CTX.get("label") or ""
    if len(raw) >= 14:
        for m in re.finditer(r"([,.?!])\s+", s):
            pos = raw.find(m.group(0))
            if lab and lab in raw and raw.find(lab) <= pos < raw.find(lab) + len(lab):
                continue                       # 강좌명 안의 쉼표에서는 줄을 바꾸지 않음
            if m.start() >= 4:
                s = s[:m.start()] + m.group(1) + "<br>" + s[m.end():]
                break
    return s

def _mm_spaced(t) -> str:
    return " ".join(_ed_esc(ch) if ch != " " else "&nbsp;" for ch in str(t or ""))

def _mm_head(label="", title="", sub="", lead="", serif_label=False):
    out = '<div class="mm-head">'
    if label:
        out += f'<p class="{"mm-lab-s" if serif_label else "mm-lab"}">{_mm_e(label)}</p>'
    if lead:
        out += f'<p class="mm-lead">{_mm_rich(lead)}</p>'
    if title:
        out += f'<h2 class="mm-h">{_mm_title(title)}</h2>'
    if sub:
        out += f'<p class="mm-hs">{_mm_rich(sub)}</p>'
    return out + '</div>'

def _mm_btns(x, center=False):
    a = x.get("anchors") or {}
    bs = []
    tgt = a.get("course_stages") or a.get("flow") or a.get("points") or a.get("three_col") or a.get("prologue")
    if tgt:
        bs.append((f"#{tgt}", "강좌 자세히 보기", "line"))
    if a.get("pass_box"):
        bs.append((f"#{a['pass_box']}", "지금 구매하기", "fill"))
    elif a.get("video"):
        bs.append((f"#{a['video']}", "OT 영상 보기", "fill"))
    if not bs:
        return ""
    return (f'<div class="mm-btns{" c" if center else ""}">' + "".join(
        f'<a class="mm-btn {k}" href="{h}" data-cta="hero-{k}">{_mm_e(t)} <i>▶</i></a>' for h, t, k in bs[:2]) + '</div>')

def _mm_sky(x):
    bg = _ed_img(x, "hero_bg")
    return ('<div class="mm-sky" aria-hidden="true"><i class="mm-stars"></i><i class="mm-glow"></i><i class="mm-horizon"></i></div>'
            + (f'<div class="mm-kvimg" style="background-image:url(\'{bg}\')" aria-hidden="true"></div>' if bg else ""))

def _mm_hero(b, x):
    th = x.get("mm_theme")
    v = b.get("variant") if b.get("variant") in MM_THEMES[th]["heroes"] else MM_THEMES[th]["heroes"][0]
    wm = strip_hanja(str(b.get("wordmark") or x.get("label") or "")).strip()
    kicker, sub = str(b.get("kicker") or ""), str(b.get("sub") or "")
    slogan = [t.strip() for t in str(b.get("slogan") or "").split("/") if t.strip()]
    en = str(b.get("en_line") or "")
    if len(en.split()) > 7:
        en = ""
    photo = x.get("photo")
    book = (x.get("books") or [None])[0]
    subj, inst = x.get("subject", ""), x.get("inst", "")
    year = str(get_season().get("year", ""))
    if v == "kv_photo" and not photo:
        v = "kv_split" if book else "kv_type"
    top = kicker or " · ".join(t for t in (f"{year} 수능", subj, inst and inst + " 선생님") if t)

    if v == "kv_photo":
        parts = wm.split()
        left, right = (" ".join(parts[:-1]), parts[-1]) if len(parts) >= 2 and len(wm) > 9 else (wm, year)
        lfs = rfs = min(_mm_fit(left, 370, 150), _mm_fit(right, 370, 150))
        fz = f"font-size:clamp(40px,{lfs / 14.4:.1f}vw,{lfs}px)"
        return (f'<section class="mm-hero mm-kvp">{_mm_sky(x)}'
                f'<p class="mm-spaced">{_mm_spaced(top)}</p>'
                f'<div class="mm-kvp-g"><h1 class="mm-kvp-h"><span class="mm-logo a" style="{fz}">{_mm_e(left)}</span> '
                f'<span class="mm-logo b" style="{fz}">{_mm_e(right)}</span></h1>'
                f'<div class="mm-kvp-l">' + (f'<p class="mm-script">{_mm_e(en)}</p>' if en else "")
                + f'<p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x)}</div>'
                f'<div class="mm-kvp-r">' + "".join(f'<p class="mm-kvp-sl">{_mm_e(t)}</p>' for t in slogan[:2]) + '</div>'
                f'</div><img class="mm-ph" src="{photo}" alt="{_mm_e(inst)}"></section>')

    if v == "kv_split":
        parts = wm.split() if 2 <= len(wm.split()) <= 4 else [wm]
        fs = min(_mm_fit(p, 470, 112) for p in parts)
        head = "<br>".join(_mm_rich(t) for t in (slogan or [kicker]))
        fig = (f'<img class="mm-ph s" src="{photo}" alt="{_mm_e(inst)}">' if photo
               else f'<figure class="mm-book"><img src="{book}" alt=""></figure>' if book else "")
        return (f'<section class="mm-hero mm-kvs{"" if fig else " solo"}">{_mm_sky(x)}<div class="mm-kvs-in"><div class="mm-kvs-l">'
                f'<div class="mm-frame"><h1 class="mm-logo f" style="font-size:clamp(40px,7vw,{fs}px)">' + "<br>".join(_mm_e(p) for p in parts)
                + f'</h1><span class="mm-frame-y">{_mm_e(year)}</span></div>'
                + (f'<p class="mm-script">{_mm_e(en)}</p>' if en else "")
                + f'<p class="mm-kvs-h">{head}</p><p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x)}</div>'
                + (f'<div class="mm-kvs-r">{fig}</div>' if fig else "") + '</div></section>')

    # kv_type — 사진 없이 대형 타이포 (노을·밤하늘 키비주얼)
    lines = slogan or [wm]
    big = "<br>".join(_mm_rich(t) for t in lines[:2])
    fs = min(_mm_fit(re.sub(r"\[\[|\]\]", "", t), 1000, 128) for t in lines[:2])
    return (f'<section class="mm-hero mm-kvt">{_mm_sky(x)}<div class="mm-kvt-in">'
            f'<p class="mm-kvt-top">{_mm_rich(top)}</p>'
            + (f'<p class="mm-script big">{_mm_e(en)}</p>' if en else "")
            + f'<h1 class="mm-kvt-h" style="font-size:clamp(40px,8.6vw,{fs}px)">{big}</h1>'
            + (f'<p class="mm-kvt-wm">{_mm_e(wm)}</p>' if slogan else "")
            + f'<i class="mm-spark" aria-hidden="true">✦</i><p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x, True)}</div></section>')

def mm_tabs(navs, x):
    if not navs:
        return ""
    links = "".join(f'<a href="#{i}">{_mm_e(l)}</a>' for i, l in navs[:7])
    return f'<nav class="mm-tabs"><div>{links}</div></nav>'

def mm_float(x):
    """실제 페이지 오른쪽 플로팅 배너 — 입력된 할인·오픈일·구매 링크만"""
    p = x.get("pass") or {}
    a = (x.get("anchors") or {}).get("pass_box")
    if not a or x.get("sb"):
        return ""
    disc = str(p.get("disc") or "").strip()
    if re.fullmatch(r"\d+(\.\d+)?", disc):
        disc += "%"
    top = (f"{disc} 할인" if disc else "") or str(x.get("open_date") or "")
    return (f'<aside class="mm-float"><a href="#{a}" data-cta="float">' + (f'<small>{_mm_e(top)}</small>' if top else "")
            + f'<b>{_mm_e(p.get("name") or x.get("label", ""))}</b><span>구매하기 ▶</span></a></aside>')

def mm_prologue(b, x):
    body = [t for t in (b.get("body") or []) if t]
    return (f'<section class="ed-sec mm-sec mm-dk mm-pro"><div class="ed-in">'
            f'<p class="mm-serif">{_mm_e(b.get("script") or "Prologue")}</p>'
            f'<h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2>' + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "")
            + '<div class="mm-pro-b">' + "".join(f'<p>{_mm_rich(t)}</p>' for t in body) + '</div>'
            + (f'<p class="mm-pro-c">{_mm_rich(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></section>')

def mm_statement(b, x):
    line = str(b.get("line", ""))
    parts = re.split(r"([,，.])\s*", line, maxsplit=1)
    if len(parts) == 3 and parts[2].strip():
        html_line = f'{_mm_rich(parts[0])}{_mm_e(parts[1])}<br><mark>{_mm_rich(parts[2])}</mark>'
    else:
        html_line = f'<mark>{_mm_rich(line)}</mark>'
    return (f'<section class="ed-sec mm-sec mm-lt mm-stmt"><div class="ed-in">'
            + (f'<p class="mm-lab">{_mm_e(b.get("pre"))}</p>' if b.get("pre") else "")
            + f'<p class="mm-stmt-l">{html_line}</p>' + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "") + '</div></section>')

def mm_points(b, x):
    pts = [p for p in (b.get("points") or []) if isinstance(p, dict)][:4]
    cards = ""
    for k, p in enumerate(pts):
        kw = str(p.get("keyword", "")).strip("「」 ")
        ini = (kw[:1].upper() if kw else f"{k + 1:02d}")
        cards += (f'<div class="mm-rule"><b class="mm-ini">{_mm_e(ini)}</b><div><small>{_mm_e(kw or p.get("label", ""))}</small>'
                  f'<h4>{_mm_rich(p.get("line", ""))}</h4><p>{_mm_rich(p.get("desc", ""))}</p></div></div>')
    en = b.get("title_en") if b.get("title_en") and b.get("title_en") != b.get("title_ko") else ""
    kws = [str(p.get("keyword", "")).strip("「」 ") for p in pts if p.get("keyword")]
    summ = (f'<p class="mm-sum">' + " · ".join(f"<mark>{_mm_e(k)}</mark>" for k in kws) + '</p>') if len(kws) >= 2 else ""
    _latin = bool(en) and not re.search(r"[가-힣]", en) and len(en) <= 28 and bool(re.search(r"[a-z]", en))
    return (f'<section class="ed-sec mm-sec mm-dk2"><div class="ed-in">{_mm_head(en if _latin else "Point", b.get("title_ko") or "기획 의도", lead="" if _latin else en, serif_label=_latin)}'
            f'<div class="mm-rules n{len(pts)}">{cards}</div>{summ}</div></section>')

def mm_three_col(b, x):
    items = [it for it in (b.get("items") or []) if isinstance(it, dict)][:4]
    cards = "".join(
        f'<div class="mm-vp">' + (f'<p class="mm-bub">{_mm_rich(it.get("small"))}</p><i class="mm-down" aria-hidden="true"></i>' if it.get("small") else "")
        + f'<span class="mm-vp-n">{_mm_e(it.get("no") or f"{k + 1:02d}")}</span><h4>{_mm_rich(it.get("title", ""))}</h4><p>{_mm_rich(it.get("desc", ""))}</p></div>'
        for k, it in enumerate(items))
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head(b.get("title_en") or "Features", b.get("title_ko", ""))}'
            f'<div class="mm-vps n{len(items)}">{cards}</div></div></section>')

def mm_cascade(b, x):
    pairs = [p for p in (b.get("pairs") or []) if isinstance(p, dict)][:3]
    cols = "".join(f'<div class="mm-qa"><p class="mm-bub">{_mm_rich(p.get("worry", ""))}</p><i class="mm-down" aria-hidden="true"></i>'
                   f'<div class="mm-ans">' + (f'<span>{_mm_e(p.get("tag"))}</span>' if p.get("tag") else "") + f'<p>{_mm_rich(p.get("fix", ""))}</p></div></div>'
                   for p in pairs)
    return (f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in">{_mm_head(b.get("pre") or "Q&A", b.get("title", ""))}'
            f'<div class="mm-qas n{len(pairs)}">{cols}</div></div></section>')

def _mm_curr_row(k, left, pill, name, desc, badge=""):
    return (f'<div class="mm-cr"><div class="mm-cr-l" style="background:{MM_PASTEL[k % len(MM_PASTEL)]}">{_mm_e(left)}</div>'
            f'<div class="mm-cr-r">' + (f'<span class="mm-tag">{_mm_e(badge)}</span>' if badge else "")
            + (f'<span class="mm-pill">{_mm_e(pill)}</span>' if pill else "")
            + (f'<b>{_mm_e(name)}</b>' if name else "") + (f'<p>{_mm_rich(desc)}</p>' if desc else "") + '</div></div>')

def mm_flow(b, x):
    steps = [s_ for s_ in (b.get("steps") or []) if isinstance(s_, dict)]
    rows = "".join(_mm_curr_row(k, s_.get("label", ""), f"STEP {k + 1:02d}", "", s_.get("desc", "")) for k, s_ in enumerate(steps))
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head("Process", b.get("title", ""))}'
            f'<div class="mm-table"><p class="mm-table-h">학습 흐름</p>{rows}</div>'
            + (f'<p class="mm-res"><mark>{_mm_rich(b.get("result"))}</mark></p>' if b.get("result") else "") + '</div></section>')

def mm_course_stages(b, x):
    rows, k = "", 0
    for stg in (b.get("stages") or []):
        if not isinstance(stg, dict):
            continue
        for it in (stg.get("items") or []):
            if isinstance(it, dict):
                rows += _mm_curr_row(k, stg.get("label", ""), it.get("title", ""), it.get("name", ""), it.get("desc", ""), it.get("badge", ""))
        k += 1
    if not rows:
        return ""
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head("Curriculum", b.get("title") or "MAIN 커리큘럼")}'
            f'<div class="mm-table"><p class="mm-table-h">MAIN 커리큘럼</p>{rows}</div></div></section>')

def mm_stats(b, x):
    rows = x.get("stats") or []
    if not rows:
        return ""
    bands = "".join(f'<div class="mm-band{" r" if k % 2 else ""}"><div><small>{_mm_e(r[2])}</small>'
                    f'<p><b data-count="{_ehtml.escape(re.sub(r"[^0-9.]", "", r[0]) or r[0])}">{_mm_e(r[0])}</b>{_mm_e(r[1])}</p></div></div>'
                    for k, r in enumerate(rows[:5]))
    return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in"><p class="mm-big-en">RECORD</p>'
            f'{_mm_head("", b.get("title", ""), b.get("sub", ""))}<div class="mm-bands">{bands}</div></div></section>')

def mm_reviews(b, x):
    revs = x.get("reviews") or []
    if not revs:
        return ""
    cards = "".join(f'<figure class="mm-rv"><blockquote>{_mm_e(t)}</blockquote><figcaption>{_mm_e(n)}' + (f' · {_mm_e(c)}' if c else "") + '</figcaption></figure>'
                    for c, n, t in revs[:8])
    return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in">{_mm_head("Reviews", b.get("title") or "수많은 선택에는 이유가 있습니다", b.get("sub", ""))}'
            f'<div class="mm-rvs">{cards}</div></div></section>')

def mm_target(b, x):
    cards = ""
    for it in (b.get("checks") or []):
        t, d = (it.get("title", ""), it.get("desc", "")) if isinstance(it, dict) else (str(it), "")
        cards += f'<div class="mm-ck"><i aria-hidden="true">✓</i><div><b>{_mm_rich(t)}</b>' + (f'<p>{_mm_rich(d)}</p>' if d else "") + '</div></div>'
    return (f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in">{_mm_head("For you", b.get("title") or "이런 학생에게 추천합니다", b.get("sub", ""))}'
            f'<div class="mm-cks">{cards}</div>' + (f'<p class="mm-res">{_mm_rich(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></section>')

def mm_quote(b, x):
    body = "".join(f'<p>{_mm_rich(t)}</p>' for t in (b.get("body") or []))
    return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in mm-q"><i class="mm-qm" aria-hidden="true">“</i>'
            f'<h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2>' + (f'<p class="mm-q-lead">{_mm_rich(b.get("lead"))}</p>' if b.get("lead") else "")
            + f'<div class="mm-pro-b">{body}</div>' + (f'<p class="mm-pro-c">{_mm_rich(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></section>')

def mm_video(b, x):
    m = re.search(r"(?:youtu\.be/|v=|embed/|shorts/)([A-Za-z0-9_-]{11})", x.get("video") or "")
    if m:
        inner = (f'<iframe src="https://www.youtube.com/embed/{m.group(1)}" title="OT" loading="lazy" allowfullscreen '
                 'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"></iframe>')
    elif x.get("sb"):
        inner = '<div class="ed-wire"><b>OT 영상 영역 · 16:9</b><span>유튜브 링크를 넣으면 실제 영상이 들어갑니다</span></div>'
    else:
        return ""
    return (f'<section class="ed-sec mm-sec mm-dk2"><div class="ed-in"><p class="mm-serif sm">{_mm_e(b.get("label") or "Orientation")}</p>'
            f'<h2 class="mm-h acc">{_mm_title(b.get("title", ""))}</h2><div class="mm-video">{inner}</div></div></section>')

def mm_credentials(b, x):
    items = x.get("career") or []
    if not items:
        return ""
    ph = x.get("photo")
    lis = "".join(f'<li>{_mm_e(t)}</li>' for t in items)
    return (f'<section class="ed-sec mm-sec mm-dk mm-cred{" ph" if ph else ""}"><div class="ed-in">'
            + (f'<div class="mm-cred-ph"><img src="{ph}" alt=""></div>' if ph else "")
            + f'<div class="mm-cred-t"><p class="mm-lab">Instructor</p><h2 class="mm-h">{_mm_title(b.get("title") or (x.get("inst", "") + " 선생님"))}</h2>'
            + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "") + f'<ul class="mm-cred-l">{lis}</ul></div></div></section>')

def mm_lineup(b, x):
    imgs = x.get("books") or []
    books = [bk for bk in (b.get("books") or []) if isinstance(bk, dict)]
    if not imgs and not books:
        return ""
    shelf = "".join(f'<figure><img src="{s}" alt="">' + (f'<figcaption>{_mm_e(books[k].get("name", ""))}</figcaption>' if k < len(books) else "") + '</figure>'
                    for k, s in enumerate(imgs[:5]))
    cards = "".join(f'<div class="mm-bk"><b>{_mm_e(bk.get("name", ""))}</b>' + "".join(f'<p>{_mm_e(t)}</p>' for t in (bk.get("items") or [])) + '</div>'
                    for bk in books)
    struct = "".join(_mm_curr_row(k, s.get("name", ""), s.get("no", ""), "", s.get("desc", "")) for k, s in enumerate(b.get("structure") or []) if isinstance(s, dict))
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head(b.get("title_en") or "Textbook", b.get("title_ko", ""))}'
            + (f'<div class="mm-shelf">{shelf}</div>' if shelf else "") + (f'<div class="mm-bks">{cards}</div>' if cards else "")
            + (f'<div class="mm-table"><p class="mm-table-h">교재 구성</p>{struct}</div>' if struct else "") + '</div></section>')

def mm_pass(b, x):
    p = x.get("pass") or {}
    if not (p.get("name") or p.get("price")) and not x.get("sb"):
        return ""
    inc = [t.strip() for t in str(p.get("includes") or "").splitlines() if t.strip()]
    orig, price = _ed_won(p.get("orig", "")), _ed_won(p.get("price", ""))
    disc = str(p.get("disc", "") or "").strip()
    if re.fullmatch(r"\d+(\.\d+)?", disc):
        disc += "%"
    link = _ed_safe_url(p.get("link"))
    imgs = x.get("books") or []
    shelf = "".join(f'<figure><img src="{s}" alt="">' + (f'<figcaption>{_mm_e(inc[k])}</figcaption>' if k < len(inc) else "") + '</figure>'
                    for k, s in enumerate(imgs[:4]))
    rest = inc[len(imgs[:4]):] if shelf else inc
    btn = (f'<a class="mm-buy" href="{_ehtml.escape(link)}" data-cta="purchase">구매하기 ▶</a>' if link
           else '<span class="mm-buy off">구매 링크 입력 필요</span>')
    return (f'<section class="ed-sec mm-sec mm-tint mm-order"><div class="ed-in">{_mm_head("Order", b.get("title") or p.get("name") or "수강 신청")}'
            f'<div class="mm-box"><p class="mm-box-n">{_mm_e(p.get("name") or "[상품명 입력]")}</p>'
            + (f'<div class="mm-shelf sm">{shelf}</div>' if shelf else "")
            + ('<ul class="mm-inc">' + "".join(f'<li>{_mm_e(t)}</li>' for t in rest) + '</ul>' if rest else "")
            + '<div class="mm-pbar">' + (f'<span class="mm-pbar-d">{_mm_e(disc)} <small>할인</small></span>' if disc else '<span class="mm-pbar-d"><small>판매가</small></span>')
            + '<span class="mm-pbar-p">' + (f'<s>{_mm_e(orig)}</s>' if orig else "") + f'<b>{_mm_e(price or "[가격 입력]")}</b></span></div>'
            + btn + (f'<p class="mm-box-note">{_mm_e(p.get("note"))}</p>' if p.get("note") else "") + '</div></div></section>')

def mm_benefit(b, x):
    rows = [r for r in (b.get("rows") or []) if isinstance(r, (list, tuple)) and len(r) >= 2]
    if not rows:
        return ""
    lis = "".join(f'<li><span>{_mm_e(k)}</span><p>{_mm_e(v)}</p></li>' for k, v in rows)
    return (f'<section class="ed-sec mm-sec mm-ev"><div class="ed-in"><p class="mm-evlab">EVENT</p>'
            f'<h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2><ul class="mm-evl">{lis}</ul></div></section>')

def mm_closing(b, x):
    ph = x.get("photo")
    wm = x.get("label", "")
    return (f'<section class="mm-hero mm-close{" ph" if ph else ""}">{_mm_sky(x)}<div class="mm-close-in"><div class="mm-close-t">'
            + (f'<p class="mm-script">{_mm_e(b.get("en"))}</p>' if b.get("en") else "")
            + (f'<p class="mm-close-s">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "")
            + f'<h2 class="mm-close-h">{_mm_title(b.get("title", ""))}</h2><p class="mm-close-wm">{_mm_e(wm)}</p>{_mm_btns(x, not ph)}</div>'
            + (f'<img class="mm-ph c" src="{ph}" alt="">' if ph else "") + '</div></section>')

def mm_marquee(b, x):
    words = [str(w) for w in (b.get("words") or []) if str(w).strip()] or [x.get("label", "")]
    unit = "".join(f"<span>{_mm_e(w)}</span><i>✦</i>" for w in words)
    return f'<div class="mm-mq" aria-hidden="true"><div>{unit * 4}</div></div>'

MM_RENDERERS = {"hero": _mm_hero, "prologue": mm_prologue, "statement": mm_statement, "points": mm_points,
                "three_col": mm_three_col, "cascade": mm_cascade, "flow": mm_flow, "course_stages": mm_course_stages,
                "stats": mm_stats, "reviews": mm_reviews, "target": mm_target, "quote": mm_quote, "video": mm_video,
                "credentials": mm_credentials, "lineup": mm_lineup, "pass_box": mm_pass, "benefit": mm_benefit,
                "closing": mm_closing, "marquee": mm_marquee, "quick_nav": lambda b, x: ""}

def mm_css(theme: str) -> str:
    tk = MM_THEMES[theme]["tk"]
    root = ("#dm-promo-wrap{" + ";".join(f"--{k}:{v}" for k, v in tk.items() if k != "en")
            + f";--mmen:{tk['en']},var(--sans);background:var(--lt,#fff);color:var(--ink)}}")
    return root + MM_CSS_BASE + MM_CSS_THEME.get(theme, "")

MM_CSS_BASE = r"""
#dm-promo-wrap{--lt:#FFFFFF;--script:'Great Vibes',cursive}
.mm-sec{padding:130px 24px;position:relative;overflow:hidden}
.mm-sec .ed-in{max-width:1100px;text-align:center}
.mm-lt{background:var(--lt);color:var(--ink)}
.mm-tint{background:var(--tint);color:var(--ink)}
.mm-dk,.mm-dk2,.mm-ev{color:#fff;--ink:#fff;--sub:rgba(255,255,255,.66)}
.mm-dk{background:var(--dk)}
.mm-dk2{background:radial-gradient(ellipse 70% 60% at 50% 0%,color-mix(in srgb,var(--glow) 22%,transparent),transparent 70%),var(--dk2)}
.mm-ev{background:linear-gradient(180deg,color-mix(in srgb,var(--acc2) 70%,#000),color-mix(in srgb,var(--acc2) 45%,#000))}
.mm-head{margin:0 auto 64px;max-width:860px}
.mm-lab{display:inline-block;font-family:'Montserrat',var(--sans);font-weight:800;font-size:14px;letter-spacing:.22em;text-transform:uppercase;color:var(--acc);margin:0 0 18px}
.mm-lab-s{font-family:var(--script);font-size:44px;line-height:1;color:var(--acc);margin:0 0 8px}
.mm-lead{font-size:clamp(18px,1.8vw,22px);color:var(--sub);margin:0 0 10px;letter-spacing:-.02em}
.mm-h{font-weight:800;font-size:clamp(30px,4vw,52px);line-height:1.28;letter-spacing:-.045em;margin:0;color:var(--ink);word-break:keep-all}
.mm-h em,.mm-kvs-h em,.mm-kvt-h em,.mm-close-h em,.mm-hero-sub em,.mm-rule h4 em,.mm-vp h4 em{font-style:normal;color:var(--acc)}
.mm-h.acc{color:var(--acc)}
.mm-hs{font-size:17px;line-height:1.75;color:var(--sub);margin:20px auto 0;max-width:640px}
.mm-hs em,.mm-pro-b em,.mm-p em{font-style:normal;color:var(--acc);font-weight:700}
mark{background:none;color:inherit;padding:0 .1em;box-shadow:inset 0 -.42em 0 color-mix(in srgb,var(--hl) 75%,transparent)}
.mm-dk mark,.mm-dk2 mark,.mm-ev mark{box-shadow:none;color:var(--hl)}
/* 버튼 */
.mm-btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:34px}.mm-btns.c{justify-content:center}
.mm-btn{display:inline-flex;align-items:center;gap:10px;padding:16px 28px;border-radius:999px;font-weight:800;font-size:15.5px;text-decoration:none;letter-spacing:-.02em;transition:transform .2s,filter .2s}
.mm-btn i{font-style:normal;font-size:10px}.mm-btn:hover{transform:translateY(-2px);filter:brightness(1.08)}
.mm-btn.fill{background:var(--acc2);color:#fff;box-shadow:0 10px 30px color-mix(in srgb,var(--acc2) 45%,transparent)}
.mm-btn.line{border:1.5px solid color-mix(in srgb,var(--hon) 45%,transparent);color:var(--hon)}
/* 히어로 공통 — 키비주얼 하늘 */
.mm-hero{position:relative;overflow:hidden;color:var(--hon);background:linear-gradient(180deg,var(--k1) 0%,var(--k2) 55%,var(--k3) 100%);isolation:isolate}
.mm-sky{position:absolute;inset:0;z-index:-1;pointer-events:none}
.mm-sky i{position:absolute;inset:0;display:block}
.mm-stars{background-image:radial-gradient(1.2px 1.2px at 12% 18%,#fff 50%,transparent 51%),radial-gradient(1px 1px at 28% 42%,#fff 50%,transparent 51%),
 radial-gradient(1.4px 1.4px at 46% 12%,#fff 50%,transparent 51%),radial-gradient(1px 1px at 63% 30%,#fff 50%,transparent 51%),
 radial-gradient(1.6px 1.6px at 78% 16%,#fff 50%,transparent 51%),radial-gradient(1px 1px at 88% 44%,#fff 50%,transparent 51%),
 radial-gradient(1.2px 1.2px at 6% 52%,#fff 50%,transparent 51%),radial-gradient(1px 1px at 36% 8%,#fff 50%,transparent 51%),
 radial-gradient(1px 1px at 56% 48%,#fff 50%,transparent 51%),radial-gradient(1.3px 1.3px at 94% 8%,#fff 50%,transparent 51%);
 background-size:620px 520px;opacity:.55;mask-image:linear-gradient(180deg,#000 30%,transparent 75%);-webkit-mask-image:linear-gradient(180deg,#000 30%,transparent 75%)}
.mm-glow{background:radial-gradient(ellipse 70% 42% at 50% 104%,color-mix(in srgb,var(--glow) 75%,transparent),transparent 70%),
 radial-gradient(ellipse 40% 30% at 85% 10%,color-mix(in srgb,var(--glow) 18%,transparent),transparent 70%)}
.mm-horizon{top:auto!important;height:1px;bottom:9%!important;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--glow) 80%,#fff),transparent);opacity:.55;box-shadow:0 0 24px 2px color-mix(in srgb,var(--glow) 60%,transparent)}
.mm-kvimg{position:absolute;inset:0;z-index:-1;background-size:cover;background-position:center}
.mm-kvimg:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,color-mix(in srgb,var(--k1) 78%,transparent),transparent 60%),linear-gradient(0deg,color-mix(in srgb,var(--k1) 60%,transparent),transparent 40%)}
.mm-logo{font-family:var(--mmen);font-weight:900;line-height:.95;letter-spacing:-.03em;margin:0;text-transform:none;
 background:linear-gradient(180deg,#fff 30%,color-mix(in srgb,var(--acc) 55%,#fff));-webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 6px 30px color-mix(in srgb,var(--glow) 55%,transparent))}
.mm-script{font-family:var(--script);font-size:clamp(28px,3vw,40px);color:var(--acc);margin:10px 0 0;line-height:1.1}
.mm-script.big{font-size:clamp(40px,5vw,68px);margin:0 0 -6px}
.mm-hero-sub{font-size:17px;line-height:1.7;color:color-mix(in srgb,var(--hon) 78%,transparent);margin:22px 0 0;max-width:520px}
.mm-spaced{position:relative;z-index:3;text-align:center;font-size:15px;font-weight:500;color:color-mix(in srgb,var(--hon) 80%,transparent);margin:0;padding-top:64px;letter-spacing:.06em}
.mm-ph{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:88%;max-width:38%;object-fit:contain;object-position:bottom;z-index:2;
 -webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 99%);mask-image:linear-gradient(180deg,#000 72%,transparent 99%)}
/* kv_photo */
.mm-kvp{min-height:860px}
.mm-kvp-g{position:relative;z-index:3;max-width:1160px;margin:0 auto;display:grid;grid-template-columns:1fr 34% 1fr;grid-template-rows:auto auto;align-content:center;column-gap:0;min-height:700px;padding:0 32px}
.mm-kvp-h{display:contents;font-weight:900}
.mm-kvp-h .a{grid-column:1;grid-row:1;justify-self:end;text-align:right}.mm-kvp-h .b{grid-column:3;grid-row:1;justify-self:start}
.mm-kvp-l{grid-column:1;grid-row:2}.mm-kvp-r{grid-column:3;grid-row:2;align-self:start;padding-top:18px}
.mm-kvp-l{text-align:right;justify-self:end;min-width:0}.mm-kvp-r{min-width:0}.mm-kvp-l .mm-hero-sub{max-width:360px}.mm-kvp-l .mm-hero-sub{margin-left:auto}.mm-kvp-l .mm-btns{justify-content:flex-end}
.mm-kvp-r{text-align:left}
.mm-kvp-sl{font-size:13px;letter-spacing:.32em;color:color-mix(in srgb,var(--hon) 72%,transparent);margin:14px 0 0;text-transform:uppercase}
.mm-kvp .mm-logo{white-space:nowrap;display:block}
/* kv_split */
.mm-kvs{min-height:820px}
.mm-kvs-in{position:relative;max-width:1200px;margin:0 auto;display:grid;grid-template-columns:1.05fr .95fr;align-items:center;min-height:820px;padding:90px 32px 70px}
.mm-frame{position:relative;display:inline-block;border:5px solid var(--acc2);padding:26px 70px 26px 30px;background:color-mix(in srgb,var(--k1) 35%,transparent);backdrop-filter:blur(2px)}
.mm-frame:before{content:"";position:absolute;inset:6px;border:1px solid color-mix(in srgb,var(--acc) 40%,transparent);pointer-events:none}
.mm-logo.f{line-height:.98;text-transform:uppercase}
.mm-frame-y{position:absolute;right:18px;bottom:24px;writing-mode:vertical-rl;font-family:'Montserrat',sans-serif;font-weight:800;font-size:14px;letter-spacing:.3em;background:#fff;color:var(--k1);padding:10px 4px}
.mm-kvs-h{font-size:clamp(24px,2.6vw,34px);font-weight:800;line-height:1.4;letter-spacing:-.04em;margin:28px 0 0}
.mm-kvs-r{position:relative;align-self:stretch}
.mm-kvs.solo .mm-kvs-in{grid-template-columns:1fr;text-align:center;justify-items:center}.mm-kvs.solo .mm-btns{justify-content:center}.mm-kvs.solo .mm-hero-sub{margin:20px auto 0}.mm-kvs.solo .mm-kvs-h{font-size:clamp(26px,3vw,40px)}
.mm-kvs .mm-ph.s{left:auto;right:-4%;transform:none;height:96%;max-width:115%}
.mm-book{position:absolute;inset:8% 6%;margin:0;display:flex;align-items:center;justify-content:center}
.mm-book img{max-width:78%;max-height:100%;object-fit:contain;transform:rotate(-4deg);filter:drop-shadow(0 30px 50px rgba(0,0,0,.5))}
/* kv_type */
.mm-kvt{min-height:780px;display:flex;align-items:center;justify-content:center;text-align:center}
.mm-kvt-in{position:relative;padding:110px 24px 150px;max-width:1100px}
.mm-kvt-top{font-size:16px;color:color-mix(in srgb,var(--hon) 82%,transparent);margin:0 0 22px;letter-spacing:.02em}
.mm-kvt-h{font-weight:900;line-height:1.14;letter-spacing:-.05em;margin:0;
 background:linear-gradient(180deg,#fff 20%,var(--hl) 85%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 8px 40px color-mix(in srgb,var(--glow) 50%,transparent))}
.mm-kvt-h em{color:transparent!important}
.mm-kvt-wm{font-family:var(--mmen);font-weight:800;font-size:15px;letter-spacing:.4em;text-transform:uppercase;color:color-mix(in srgb,var(--hon) 75%,transparent);margin:26px 0 0}
.mm-spark{display:block;font-style:normal;color:var(--hl);font-size:18px;margin:22px 0 0;text-shadow:0 0 18px var(--hl)}
.mm-kvt .mm-hero-sub{margin:14px auto 0}
/* 탭 바 · 플로팅 배너 */
.mm-tabs{position:sticky;top:0;z-index:100;background:color-mix(in srgb,var(--dk) 94%,transparent);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.08)}
.mm-tabs div{max-width:1100px;margin:0 auto;display:flex;justify-content:center;overflow-x:auto;scrollbar-width:none}
.mm-tabs a{flex:0 0 auto;padding:18px 22px;color:rgba(255,255,255,.62);text-decoration:none;font-size:15px;font-weight:700;border-bottom:2px solid transparent;transition:color .2s,border-color .2s}
.mm-tabs a:hover{color:#fff;border-color:var(--acc)}
.mm-float{position:fixed;right:22px;top:50%;transform:translateY(-50%);z-index:120}
.mm-float a{display:flex;flex-direction:column;align-items:center;gap:6px;width:120px;padding:18px 12px;border-radius:16px;background:var(--dk);color:#fff;text-decoration:none;text-align:center;box-shadow:0 18px 40px rgba(0,0,0,.35);border:1px solid color-mix(in srgb,var(--acc) 40%,transparent)}
.mm-float small{background:var(--acc2);color:#fff;font-weight:800;font-size:12px;padding:4px 10px;border-radius:99px}
.mm-float b{font-size:14px;line-height:1.35;word-break:keep-all}
.mm-float span{display:block;width:100%;background:var(--hl);color:#111;font-weight:800;font-size:13px;padding:8px 0;border-radius:8px;margin-top:4px}
@media(max-width:1480px){.mm-float{display:none}}
/* 프롤로그 */
.mm-serif{font-family:'Playfair Display',serif;font-weight:600;font-size:clamp(34px,4vw,54px);color:var(--ink);margin:0 0 26px;letter-spacing:-.01em}
.mm-serif.sm{font-family:var(--script);font-weight:400;font-size:40px;color:var(--acc);margin:0 0 6px}
.mm-pro .mm-h{font-size:clamp(26px,3vw,38px)}
.mm-pro-b{max-width:720px;margin:34px auto 0}
.mm-pro-b p{font-size:clamp(17px,1.6vw,19px);line-height:1.9;color:var(--sub);margin:0 0 14px}
.mm-pro-c{font-size:clamp(19px,2vw,24px);font-weight:800;margin:34px 0 0;color:var(--hl);letter-spacing:-.03em}
/* 선언 */
.mm-stmt{padding:120px 24px}
.mm-stmt-l{font-weight:800;font-size:clamp(28px,3.8vw,50px);line-height:1.38;letter-spacing:-.045em;margin:0}
/* 포인트 — 교육 철학 카드 */
.mm-rules{display:grid;grid-template-columns:repeat(2,1fr);gap:18px;text-align:left}
.mm-rules.n3{grid-template-columns:repeat(3,1fr)}.mm-rules.n1{grid-template-columns:1fr;max-width:640px;margin:0 auto}
.mm-rule{display:flex;gap:22px;padding:34px 30px;border-radius:20px;background:linear-gradient(160deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.1)}
.mm-rules.n3 .mm-rule{flex-direction:column;gap:14px}
.mm-ini{flex:0 0 auto;font-family:var(--mmen);font-weight:900;font-size:58px;line-height:.9;color:var(--acc);text-shadow:0 0 26px color-mix(in srgb,var(--glow) 70%,transparent)}
.mm-rule small{display:block;color:var(--acc);font-weight:800;font-size:14px;margin:0 0 8px}
.mm-rule h4{font-size:21px;font-weight:800;letter-spacing:-.035em;margin:0 0 10px;line-height:1.4}
.mm-rule p{font-size:15.5px;line-height:1.75;color:var(--sub);margin:0}
.mm-sum{margin:46px 0 0;font-size:clamp(20px,2.2vw,26px);font-weight:800;letter-spacing:-.03em}
/* 특징 — 질문 말풍선 → 답 */
.mm-vps{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.mm-vps.n2{grid-template-columns:repeat(2,1fr)}.mm-vps.n4{grid-template-columns:repeat(2,1fr)}
.mm-vp{position:relative;background:#fff;border-radius:22px;padding:34px 28px 36px;box-shadow:0 18px 50px rgba(16,24,48,.08);border:1px solid rgba(16,24,48,.06)}
.mm-tint .mm-vp{box-shadow:0 14px 40px rgba(16,24,48,.06)}
.mm-bub{display:inline-block;position:relative;background:var(--tint);color:var(--sub);font-size:15px;font-weight:600;padding:12px 20px;border-radius:14px;margin:0;line-height:1.5}
.mm-down{display:block;width:2px;height:26px;margin:12px auto;background:linear-gradient(var(--acc),transparent)}
.mm-vp-n{display:block;font-family:'Montserrat',sans-serif;font-weight:800;font-size:13px;letter-spacing:.2em;color:var(--acc);margin:6px 0 10px}
.mm-vp h4{font-size:24px;font-weight:800;letter-spacing:-.04em;margin:0 0 12px;color:var(--ink)}
.mm-vp p{font-size:15.5px;line-height:1.75;color:var(--sub);margin:0}
/* 고민 → 해결 */
.mm-qas{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.mm-qas.n2{grid-template-columns:repeat(2,1fr)}
.mm-qa .mm-bub{background:#fff;box-shadow:0 8px 24px rgba(16,24,48,.07);font-size:16px;color:var(--ink)}
.mm-qa .mm-bub:after{content:"";position:absolute;left:50%;bottom:-8px;transform:translateX(-50%) rotate(45deg);width:14px;height:14px;background:#fff}
.mm-ans{background:var(--dk);color:#fff;border-radius:20px;padding:28px 24px}
.mm-ans span{display:inline-block;background:var(--hl);color:#111;font-weight:800;font-size:13px;padding:5px 12px;border-radius:99px;margin-bottom:12px}
.mm-ans p{margin:0;font-size:16px;line-height:1.7;font-weight:600}
/* 표형 커리큘럼 */
.mm-table{text-align:left;max-width:960px;margin:0 auto}
.mm-table-h{background:#F1F2F5;color:#222;text-align:center;font-weight:800;font-size:18px;padding:14px;border-radius:12px;margin:0 0 14px}
.mm-cr{display:grid;grid-template-columns:220px 1fr;min-height:120px;border-radius:14px;overflow:hidden;margin:0 0 12px;background:#fff;border:1px solid #E7E8EC}
.mm-cr-l{display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:19px;color:#1d1d1f;padding:20px}
.mm-cr-r{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:22px 26px;gap:8px}
.mm-pill{display:inline-block;border:1.5px solid #222;border-radius:99px;padding:4px 14px;font-size:13px;font-weight:700;color:#222}
.mm-tag{display:inline-block;background:var(--acc2);color:#fff;font-size:11.5px;font-weight:800;padding:3px 8px;border-radius:4px}
.mm-cr-r b{font-size:20px;font-weight:800;letter-spacing:-.03em;color:#111}
.mm-cr-r p{margin:0;font-size:15px;line-height:1.65;color:#555}
.mm-res{margin:44px 0 0;font-size:clamp(20px,2.2vw,26px);font-weight:800;letter-spacing:-.03em}
/* 실적 밴드 */
.mm-big-en{font-family:'Montserrat',sans-serif;font-weight:900;font-size:clamp(46px,7vw,96px);letter-spacing:-.02em;line-height:1;margin:0 0 18px;color:var(--acc);text-shadow:0 0 40px color-mix(in srgb,var(--glow) 55%,transparent)}
.mm-bands{display:grid;gap:18px;max-width:900px;margin:0 auto}
.mm-band{display:flex;justify-content:flex-start;padding:34px 60px;border-radius:999px;background:linear-gradient(90deg,var(--dk2),color-mix(in srgb,var(--dk2) 60%,transparent));margin-right:12%}
.mm-band.r{justify-content:flex-end;margin:0 0 0 12%;background:linear-gradient(270deg,var(--dk2),color-mix(in srgb,var(--dk2) 60%,transparent));text-align:right}
.mm-band small{display:block;font-size:15px;color:rgba(255,255,255,.86);margin-bottom:6px}
.mm-band p{margin:0;font-weight:900;font-size:clamp(30px,3.6vw,46px);letter-spacing:-.03em;color:var(--hl)}
/* 후기 */
.mm-rvs{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;text-align:left}
.mm-rv{margin:0;padding:26px 22px;border-radius:16px;background:var(--dk2);border:1px solid rgba(255,255,255,.08);display:flex;flex-direction:column;justify-content:space-between;gap:18px}
.mm-rv:nth-child(3n+2){border-color:color-mix(in srgb,var(--acc) 55%,transparent)}
.mm-rv blockquote{margin:0;font-size:14.5px;line-height:1.75;color:rgba(255,255,255,.86);display:-webkit-box;-webkit-line-clamp:7;-webkit-box-orient:vertical;overflow:hidden}
.mm-rv figcaption{font-size:12.5px;color:var(--acc)}
/* 수강 대상 */
.mm-cks{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;text-align:left;max-width:960px;margin:0 auto}
.mm-ck{display:flex;gap:16px;align-items:flex-start;background:#fff;border-radius:18px;padding:26px 26px;box-shadow:0 10px 30px rgba(16,24,48,.06)}
.mm-ck i{flex:0 0 32px;height:32px;border-radius:50%;background:var(--acc2);color:#fff;font-style:normal;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:15px}
.mm-ck b{display:block;font-size:17.5px;letter-spacing:-.03em;margin:3px 0 6px}
.mm-ck p{margin:0;font-size:15px;line-height:1.65;color:var(--sub)}
/* 인용 */
.mm-q{max-width:860px!important}.mm-qm{display:block;font-family:'Playfair Display',serif;font-style:normal;font-size:120px;line-height:.6;color:var(--acc);margin-bottom:16px}
.mm-q-lead{font-size:20px;font-weight:700;margin:30px 0 0}
/* 영상 */
.mm-video{position:relative;aspect-ratio:16/9;max-width:960px;margin:44px auto 0;border-radius:18px;overflow:hidden;border:2px solid color-mix(in srgb,var(--acc) 60%,transparent);box-shadow:0 30px 80px rgba(0,0,0,.4)}
.mm-video iframe,.mm-video .ed-wire{position:absolute;inset:0;width:100%;height:100%;border:0}
/* 강사 */
.mm-cred.ph .ed-in{display:grid;grid-template-columns:.9fr 1.1fr;gap:60px;align-items:end;text-align:left}
.mm-cred.ph{padding-bottom:0}
.mm-cred-ph img{display:block;width:100%;max-height:620px;object-fit:contain;object-position:bottom;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent);mask-image:linear-gradient(180deg,#000 75%,transparent)}
.mm-cred.ph .mm-cred-t{padding-bottom:110px}
.mm-cred-l{list-style:none;padding:0;margin:34px 0 0;display:grid;gap:12px;text-align:left;max-width:620px}
.mm-cred:not(.ph) .mm-cred-l{margin:34px auto 0}
.mm-cred-l li{padding:16px 20px;border-radius:12px;background:rgba(255,255,255,.06);font-size:16px;border-left:3px solid var(--acc)}
/* 교재 */
.mm-shelf{display:flex;justify-content:center;gap:34px;flex-wrap:wrap;margin:0 0 50px}
.mm-shelf figure{margin:0;width:200px}.mm-shelf.sm figure{width:150px}
.mm-shelf img{width:100%;aspect-ratio:3/4;object-fit:contain;filter:drop-shadow(0 18px 30px rgba(0,0,0,.22))}
.mm-shelf figcaption{font-size:14px;font-weight:700;margin-top:12px;color:var(--ink)}
.mm-bks{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:0 0 40px;text-align:left}
.mm-bk{background:var(--tint);border-radius:16px;padding:24px}.mm-bk b{display:block;font-size:18px;margin-bottom:10px}.mm-bk p{margin:0 0 4px;font-size:14.5px;color:var(--sub)}
/* 구매 박스 */
.mm-box{max-width:900px;margin:0 auto;background:#fff;border-radius:26px;padding:40px 44px 44px;box-shadow:0 30px 80px rgba(16,24,48,.10)}
.mm-box-n{font-size:22px;font-weight:800;letter-spacing:-.03em;margin:0 0 28px;color:var(--ink)}
.mm-inc{list-style:none;padding:0;margin:0 0 26px;display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
.mm-inc li{background:var(--tint);border-radius:99px;padding:8px 16px;font-size:14.5px;font-weight:600;color:var(--ink)}
.mm-pbar{display:flex;align-items:center;justify-content:space-between;gap:16px;background:#14151A;color:#fff;border-radius:14px;padding:20px 28px;flex-wrap:wrap}
.mm-pbar-d{font-family:'Montserrat',var(--sans);font-weight:900;font-size:30px;color:var(--hl)}
.mm-pbar-d small{font-family:var(--sans);font-size:16px;color:#fff;font-weight:700}
.mm-pbar-p{display:flex;align-items:baseline;gap:14px}.mm-pbar-p s{color:rgba(255,255,255,.45);font-size:17px}
.mm-pbar-p b{font-size:34px;font-weight:900;letter-spacing:-.03em}
.mm-buy{display:block;margin:14px 0 0;padding:20px;border-radius:14px;background:var(--acc2);color:#fff;text-align:center;text-decoration:none;font-weight:800;font-size:19px}
.mm-buy.off{opacity:.45}
.mm-box-note{font-size:13px;color:var(--sub);margin:14px 0 0}
/* 이벤트 */
.mm-evlab{display:inline-block;background:#fff;color:var(--acc2);font-family:'Montserrat',sans-serif;font-weight:800;letter-spacing:.2em;font-size:13px;padding:6px 18px;border-radius:99px;margin:0 0 20px}
.mm-evl{list-style:none;padding:0;margin:44px auto 0;max-width:760px;display:grid;gap:12px;text-align:left}
.mm-evl li{display:grid;grid-template-columns:150px 1fr;gap:18px;align-items:center}
.mm-evl span{background:#111;color:#fff;font-weight:800;font-size:14.5px;text-align:center;padding:10px;border-radius:8px}
.mm-evl p{margin:0;font-size:16px;font-weight:600}
/* 클로징 */
.mm-close{min-height:600px;display:flex;align-items:center;background:linear-gradient(180deg,var(--k1),var(--k2))}
.mm-close-in{position:relative;width:100%;max-width:1200px;margin:0 auto;padding:120px 32px;min-height:600px;display:flex;align-items:center}
.mm-close:not(.ph) .mm-close-in{justify-content:center;text-align:center}
.mm-close-t{position:relative;z-index:3;max-width:620px}
.mm-close-s{font-size:18px;line-height:1.7;color:color-mix(in srgb,var(--hon) 80%,transparent);margin:0 0 14px}
.mm-close-h{font-weight:900;font-size:clamp(32px,4.4vw,58px);line-height:1.22;letter-spacing:-.05em;margin:0;color:var(--hon)}
.mm-close-wm{font-family:var(--mmen);font-weight:800;font-size:16px;letter-spacing:.32em;text-transform:uppercase;color:var(--acc);margin:24px 0 0}
.mm-close .mm-ph.c{left:auto;right:4%;transform:none;height:94%;max-width:44%}
/* 키워드 띠 */
.mm-mq{overflow:hidden;background:var(--acc2);color:#fff;padding:20px 0;white-space:nowrap}
.mm-mq div{display:inline-flex;gap:28px;align-items:center;animation:mmmq 30s linear infinite}
.mm-mq span{font-family:var(--mmen);font-weight:800;font-size:26px;letter-spacing:-.01em}.mm-mq i{font-style:normal;color:var(--hl)}
@keyframes mmmq{to{transform:translateX(-50%)}}
/* 유의사항 · 모바일 버튼 */
.ed-notice{background:#0A0A0B!important}
.ed-mcta a{background:var(--acc2)!important}
.fx-on .mm-hero .mm-logo,.fx-on .mm-kvt-h{animation:mmrise 1.1s cubic-bezier(.2,.7,.2,1) both}
.fx-on .mm-ph{animation:mmph 1.3s cubic-bezier(.2,.7,.2,1) both}
@keyframes mmrise{from{opacity:0;transform:translateY(30px)}}
@keyframes mmph{from{opacity:0;transform:translateX(-50%) translateY(24px)}}
.fx-on .mm-kvs .mm-ph,.fx-on .mm-close .mm-ph{animation:none}
@media (prefers-reduced-motion: reduce){.mm-mq div{animation:none}.fx-on .mm-hero .mm-logo,.fx-on .mm-kvt-h,.fx-on .mm-ph{animation:none}}
@media(max-width:900px){
 .mm-sec{padding:90px 20px}.mm-head{margin-bottom:44px}
 .mm-kvp{min-height:0;padding-bottom:0}.mm-kvp-g{grid-template-columns:1fr;min-height:0;padding:30px 20px 0;text-align:center}
 .mm-kvp-l,.mm-kvp-r{text-align:center;justify-self:center}.mm-kvp-l .mm-btns{justify-content:center}.mm-kvp-l .mm-hero-sub{margin:18px auto 0}
 .mm-kvp-h{display:block;text-align:center}.mm-kvp-h .mm-logo{display:block;text-align:center!important;white-space:normal;justify-self:auto!important}
 .mm-kvp-r{grid-column:1;grid-row:auto;padding-top:0}.mm-kvp-l{grid-column:1;grid-row:auto}.mm-kvp-r{display:none}
 .mm-tabs div{justify-content:flex-start}
 .mm-kvp .mm-ph{position:relative;left:auto;transform:none;display:block;margin:30px auto 0;height:auto;width:78%;max-width:420px}
 .mm-spaced{padding-top:40px;font-size:13px;letter-spacing:0;padding-left:20px;padding-right:20px}
 .mm-kvs-in{grid-template-columns:1fr;min-height:0;padding:60px 20px 0;text-align:center}
 .mm-kvs .mm-btns{justify-content:center}.mm-kvs .mm-hero-sub{margin:18px auto 0}
 .mm-kvs-r{min-height:380px;margin-top:20px}.mm-kvs .mm-ph.s{right:50%;transform:translateX(50%);height:100%;max-width:90%}
 .mm-frame{padding:20px 56px 20px 22px}
 .mm-kvt{min-height:620px}.mm-kvt-in{padding:80px 20px 110px}
 .mm-rules,.mm-rules.n3,.mm-vps,.mm-vps.n2,.mm-vps.n4,.mm-qas,.mm-qas.n2,.mm-cks{grid-template-columns:1fr}
 .mm-rvs{grid-template-columns:1fr 1fr}
 .mm-cr{grid-template-columns:1fr}.mm-cr-l{min-height:64px}
 .mm-band,.mm-band.r{margin:0;padding:26px 30px;border-radius:24px;justify-content:center;text-align:center}
 .mm-cred.ph .ed-in{grid-template-columns:1fr;text-align:center}.mm-cred.ph .mm-cred-t{padding-bottom:70px;order:-1}.mm-cred-l{margin:30px auto 0}
 .mm-box{padding:28px 20px}.mm-pbar{justify-content:center;text-align:center}.mm-evl li{grid-template-columns:1fr;gap:8px}
 .mm-close-in{flex-direction:column;padding:80px 20px 0;min-height:0}.mm-close.ph .mm-close-t{text-align:center}.mm-close.ph .mm-btns{justify-content:center}
 .mm-close .mm-ph.c{position:relative;right:auto;height:auto;width:72%;max-width:380px;margin-top:30px}
 .mm-close:not(.ph) .mm-close-in{padding-bottom:90px}
}
@media(max-width:520px){.mm-rvs{grid-template-columns:1fr}.mm-ini{font-size:46px}.mm-rule{padding:26px 22px}}
"""

MM_CSS_THEME = {
    "mm_bright": """
.mm-hero{color:var(--hon)}
.mm-stars{display:none}
.mm-logo{background:linear-gradient(180deg,var(--k1) 0%,var(--k1) 0%);background:linear-gradient(180deg,#0F1530 40%,var(--acc2));-webkit-background-clip:text;background-clip:text;filter:none}
.mm-kvt-h{background:linear-gradient(180deg,#0F1530 30%,var(--acc2));-webkit-background-clip:text;background-clip:text;filter:none}
.mm-btn.line{border-color:rgba(15,21,48,.25)}
.mm-frame{background:rgba(255,255,255,.55)}.mm-frame-y{background:var(--acc2);color:#fff}
.mm-spark{color:var(--acc2);text-shadow:none}
.mm-kvimg:after{background:linear-gradient(90deg,rgba(243,246,255,.85),transparent 60%)}
""",
    "mm_forest": """
.mm-logo{background:linear-gradient(180deg,#fff 20%,var(--acc));-webkit-background-clip:text;background-clip:text}
.mm-h{letter-spacing:-.035em}
""",
    "mm_dusk": """
.mm-stars{opacity:.35}
.mm-horizon{bottom:16%!important;opacity:.35}
""",
}


# ── [v24] MM 확장: 히어로 8종 · FAQ · 라인업 · 교재 구성 · 편지 · 메시지 · 유의사항 섹션 · 섹션별 톤/크기/정렬 · 브랜드 컬러 ──
MM_HERO_LABELS.update({
    "kv_photo": "중앙 강사 강조형", "kv_split": "좌측 문구 + 우측 강사형", "kv_logo": "중앙 워드마크 강조형",
    "kv_book": "교재 중심 키비주얼형", "kv_type": "전면 배경 + 대형 타이포형", "kv_duo": "강사 · 교재 분리 배치형",
    "kv_stack": "상하 2단 분할형", "kv_immersive": "이미지 몰입형 (영상 버튼)",
})
MM_HERO_ORDER = ["kv_image", "kv_photo", "kv_split", "kv_logo", "kv_book", "kv_type", "kv_duo", "kv_stack", "kv_immersive"]
# 필요한 이미지: photo=강사 누끼, book=교재 표지, bg=배경(또는 강사 사진)
MM_HERO_NEEDS = {"kv_photo": {"photo"}, "kv_split": set(), "kv_logo": set(), "kv_book": {"book"}, "kv_type": set(),
                 "kv_duo": {"photo", "book"}, "kv_stack": set(), "kv_immersive": {"bg"}, "kv_image": {"bg"}}
MM_HERO_LABELS["kv_image"] = "KV 이미지형"
MM_HERO_DESC_KV = "완성된 KV 이미지(일러스트·캐릭터 포함)를 그대로 살리고, 문구는 비어 있는 쪽에 — KV가 있으면 1순위"
MM_HERO_DESC = {
    "kv_photo": "강사 누끼를 가운데 크게, 강좌명을 양옆에 — 강사 브랜딩·런칭",
    "kv_split": "왼쪽에 액자 로고와 슬로건, 오른쪽에 강사(또는 교재) — 가장 무난한 기본형",
    "kv_logo": "사진 없이 액자 로고를 가운데 — 강좌명이 브랜드일 때",
    "kv_book": "교재 표지를 무대처럼 가운데에 — 교재·교재패스 판매",
    "kv_type": "배경 위 큰 두 줄 슬로건 — 사진이 없어도 임팩트",
    "kv_duo": "강사와 교재를 함께 — 강좌 + 교재 패키지",
    "kv_stack": "위는 키비주얼, 아래는 정보 띠 — 정보가 많은 런칭",
    "kv_immersive": "배경 이미지를 화면 가득, OT 버튼 — 영상·이미지가 좋을 때",
}
MM_HERO_DESC["kv_image"] = MM_HERO_DESC_KV
for _t in MM_THEMES.values():
    _t["heroes"] = list(dict.fromkeys(_t["heroes"] + MM_HERO_ORDER))
MM_THEMES["mm_midnight"]["name"] = "프리미엄 나이트 — 퍼플 키비주얼"
MM_THEMES["mm_ember"]["name"] = "비주얼 임팩트 — 차콜 레드"
MM_THEMES["mm_dusk"]["name"] = "감성 에디토리얼 — 선셋 그라데이션"
MM_THEMES["mm_ocean"]["name"] = "다크 테크 — 딥 블루"
MM_THEMES["mm_forest"]["name"] = "프리미엄 클래식 — 포레스트 골드"
MM_THEMES["mm_bright"]["name"] = "모던 미니멀 — 화이트 & 블루"

_mm_hero_base = _mm_hero

def _mm_hero(b, x):
    th = x.get("mm_theme")
    v = b.get("variant") if b.get("variant") in MM_THEMES[th]["heroes"] else MM_THEMES[th]["heroes"][0]
    photo = x.get("photo")
    books = [s for s in (x.get("books") or []) if s]
    bg = _ed_img(x, "hero_bg")
    wm = strip_hanja(str(b.get("wordmark") or x.get("label") or "")).strip()
    kicker, sub = str(b.get("kicker") or ""), str(b.get("sub") or "")
    slogan = [t.strip() for t in str(b.get("slogan") or "").split("/") if t.strip()]
    en = str(b.get("en_line") or "")
    en = "" if len(en.split()) > 7 else en
    subj, inst, tgt = x.get("subject", ""), x.get("inst", ""), x.get("target", "")
    year = str(get_season().get("year", ""))
    top = kicker or " · ".join(t for t in (f"{year} 수능", subj, inst and inst + " 선생님") if t)
    if v == "kv_image" and not bg:
        v = "kv_book" if books else "kv_type"
    if v == "kv_image":
        pos = b.get("text_pos") if b.get("text_pos") in ("left", "right", "center", "bottom") else "left"
        focus = b.get("focus") if b.get("focus") in ("left", "center", "right") else "center"
        with_ph = bool(b.get("with_photo")) and bool(photo)
        fs = _mm_fit(wm, 520 if pos in ("left", "right") else 900, 112)
        head = "<br>".join(_mm_rich(t) for t in (slogan or ([kicker] if kicker else [])))
        return (f'<section class="mm-hero mm-kvx tp-{pos}{" wph" if with_ph else ""}"><div class="mm-kvx-img" style="background-image:url(\'{bg}\');background-position:{focus} center"></div>'
                f'<i class="mm-kvx-scrim" aria-hidden="true"></i><div class="mm-kvx-in"><div class="mm-kvx-t">'
                f'<p class="mm-kvx-top">{_mm_rich(top)}</p><h1 class="mm-logo" style="font-size:clamp(40px,{fs / 14.4:.1f}vw,{fs}px)">{_mm_e(wm)}</h1>'
                + (f'<p class="mm-script">{_mm_e(en)}</p>' if en else "")
                + (f'<p class="mm-kvx-h">{head}</p>' if head else "")
                + f'<p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x, pos == "center")}</div></div>'
                + (f'<img class="mm-kvx-ph" src="{photo}" alt="{_mm_e(inst)}">' if with_ph else "") + '</section>')
    if v == "kv_logo":
        return _mm_hero_base(dict(b, variant="kv_split"), dict(x, photo="", books=[]))
    if v == "kv_book" and not books:
        v = "kv_split"
    if v == "kv_duo" and not (photo and books):
        v = "kv_split"
    if v == "kv_immersive" and not (bg or photo):
        v = "kv_type"
    if v not in ("kv_book", "kv_duo", "kv_stack", "kv_immersive"):
        return _mm_hero_base(dict(b, variant=v), x)
    script = f'<p class="mm-script">{_mm_e(en)}</p>' if en else ""
    head = "<br>".join(_mm_rich(t) for t in (slogan or [kicker or wm]))
    if v == "kv_book":
        bk = books[:3]
        order = [bk[1], bk[0], bk[2]] if len(bk) == 3 else bk
        fan = "".join(f'<img class="mm-fan{" c" if (len(order) == 3 and k == 1) or len(order) == 1 else ""}" src="{s}" alt="">' for k, s in enumerate(order))
        fs = _mm_fit(wm, 900, 96)
        return (f'<section class="mm-hero mm-kvb">{_mm_sky(x)}<div class="mm-kvb-in"><p class="mm-kvt-top">{_mm_rich(top)}</p>'
                f'<h1 class="mm-logo" style="font-size:clamp(38px,{fs / 14.4:.1f}vw,{fs}px)">{_mm_e(wm)}</h1>{script}'
                f'<div class="mm-fans n{len(order)}">{fan}<i class="mm-floor" aria-hidden="true"></i></div>'
                f'<p class="mm-kvb-h">{head}</p><p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x, True)}</div></section>')
    if v == "kv_duo":
        fs = min(_mm_fit(p, 520, 104) for p in (wm.split() or [wm]))
        return (f'<section class="mm-hero mm-kvd">{_mm_sky(x)}<div class="mm-kvd-in"><div class="mm-kvd-t">'
                f'<p class="mm-kvt-top" style="text-align:left">{_mm_rich(top)}</p>'
                f'<h1 class="mm-logo" style="font-size:clamp(38px,{fs / 14.4:.1f}vw,{fs}px)">{"<br>".join(_mm_e(p) for p in (wm.split() if 2 <= len(wm.split()) <= 3 else [wm]))}</h1>{script}'
                f'<p class="mm-kvs-h">{head}</p><p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x)}</div>'
                f'<div class="mm-kvd-v"><img class="mm-kvd-ph" src="{photo}" alt="{_mm_e(inst)}"><img class="mm-kvd-bk" src="{books[0]}" alt=""></div></div></section>')
    if v == "kv_stack":
        fs = _mm_fit(wm, 1000, 128)
        chips = "".join(f'<span><small>{k}</small>{_mm_e(t)}</span>' for k, t in (("과목", subj), ("대상", tgt), ("강사", inst and inst + " 선생님")) if t)
        return (f'<section class="mm-kvk{" ph" if photo else ""}"><div class="mm-hero mm-kvk-top">{_mm_sky(x)}<div class="mm-kvk-in">'
                f'<p class="mm-kvt-top">{_mm_rich(top)}</p><h1 class="mm-logo" style="font-size:clamp(40px,{fs / 14.4:.1f}vw,{fs}px)">{_mm_e(wm)}</h1>{script}</div>'
                + (f'<img class="mm-kvk-ph" src="{photo}" alt="{_mm_e(inst)}">' if photo else "")
                + f'</div><div class="mm-kvk-bot"><div class="mm-kvk-bin"><p class="mm-kvk-h">{head}</p><p class="mm-kvk-s">{_mm_rich(sub)}</p>'
                f'<div class="mm-chips">{chips}</div>{_mm_btns(x)}</div></div></section>')
    # kv_immersive
    img = bg or photo
    vid = (x.get("anchors") or {}).get("video")
    play = (f'<a class="mm-play" href="#{vid}" data-cta="hero-play"><i>▶</i><span>OT 영상 보기</span></a>' if vid else "")
    return (f'<section class="mm-hero mm-kvi{"" if bg else " pho"}"><div class="mm-kvi-img" style="background-image:url(\'{img}\')"></div>'
            f'<div class="mm-kvi-in"><p class="mm-kvt-top" style="text-align:left">{_mm_rich(top)}</p>'
            f'<p class="mm-kvi-wm">{_mm_e(wm)}</p><h1 class="mm-kvi-h">{head}</h1><p class="mm-hero-sub">{_mm_rich(sub)}</p>'
            f'<div class="mm-kvi-act">{_mm_btns(x)}{play}</div></div></section>')

def mm_faq(b, x):
    items = x.get("faq") or []
    if not items:
        return ""
    qa = "".join(f'<details class="mm-faq"{" open" if k == 0 else ""}><summary><b>Q.</b>{_mm_e(q)}</summary><p>{_mm_e(a)}</p></details>'
                 for k, (q, a) in enumerate(items[:12]))
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head("FAQ", b.get("title") or "자주 묻는 질문", b.get("sub", ""))}'
            f'<div class="mm-faqs">{qa}</div></div></section>')

def mm_index_tiles(b, x):
    tiles = [str(t) for t in (b.get("tiles") or []) if str(t).strip()]
    if not tiles:
        return ""
    cells = "".join(f'<div class="mm-tile"><span>{k + 1:02d}</span><b>{_mm_e(t)}</b></div>' for k, t in enumerate(tiles))
    return (f'<section class="ed-sec mm-sec mm-dk2"><div class="ed-in">{_mm_head(b.get("eyebrow") or "Line-up", b.get("title", ""), b.get("sub", ""))}'
            f'<div class="mm-tiles">{cells}</div></div></section>')

def mm_feature_stat(b, x):
    feats = [f for f in (b.get("features") or []) if isinstance(f, dict)]
    tags = "".join(f'<span>{_mm_e(t)}</span>' for t in (b.get("tags") or []))
    cards = "".join(f'<div class="mm-ck"><i aria-hidden="true">{k + 1}</i><div><b>{_mm_rich(f.get("title", ""))}</b><p>{_mm_rich(f.get("desc", ""))}</p></div></div>'
                    for k, f in enumerate(feats))
    return (f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in">{_mm_head("Structure", b.get("title", ""))}'
            + (f'<p class="mm-big-stat">{_mm_e(b.get("stat"))}</p>' if b.get("stat") else "")
            + (f'<div class="mm-tags">{tags}</div>' if tags else "") + (f'<p class="mm-hs">{_mm_rich(b.get("caption"))}</p>' if b.get("caption") else "")
            + (f'<p class="mm-res">{_mm_rich(b.get("bridge"))}</p>' if b.get("bridge") else "")
            + (f'<div class="mm-cks" style="margin-top:34px">{cards}</div>' if cards else "") + '</div></section>')

def mm_combo(b, x):
    def side(d, res):
        d = d if isinstance(d, dict) else {}
        return (f'<div class="mm-cb"><span class="mm-cb-t">{_mm_e(d.get("tag", ""))}</span><ul>'
                + "".join(f'<li>{_mm_e(t)}</li>' for t in (d.get("items") or [])) + '</ul>'
                + (f'<p>{_mm_rich(res)}</p>' if res else "") + '</div>')
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head("Composition", b.get("title", ""))}'
            f'<div class="mm-cbs">{side(b.get("left"), b.get("left_result"))}<i class="mm-plus" aria-hidden="true">+</i>{side(b.get("right"), b.get("right_result"))}</div></div></section>')

def mm_letter(b, x):
    body = "".join(f'<p>{_mm_rich(t)}</p>' for t in (b.get("body") or []))
    inst = x.get("inst", "")
    return (f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in"><div class="mm-letter"><p class="mm-lab">Letter</p>'
            f'<h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2><div class="mm-letter-b">{body}</div>'
            + (f'<p class="mm-letter-l">{_mm_rich(b.get("last"))}</p>' if b.get("last") else "")
            + (f'<p class="mm-sign">{_mm_e(inst)} 드림</p>' if inst else "") + '</div></div></section>')

def mm_manifesto(b, x):
    body = "".join(f'<p>{_mm_rich(t)}</p>' for t in (b.get("body") or []))
    return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in">{_mm_head("", b.get("title", ""), lead=b.get("kicker", ""))}'
            + (f'<p class="mm-box-q">{_mm_rich(b.get("box"))}</p>' if b.get("box") else "")
            + f'<div class="mm-pro-b">{body}</div>' + (f'<p class="mm-pro-c">{_mm_rich(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></section>')

MM_RENDERERS.update({"hero": _mm_hero, "faq": mm_faq, "index_tiles": mm_index_tiles, "feature_stat": mm_feature_stat,
                     "combo": mm_combo, "letter": mm_letter, "manifesto": mm_manifesto})

_mm_css_base_fn = mm_css

def mm_css(theme: str, brand: str = "") -> str:
    tk = MM_THEMES[theme]["tk"]
    extra = f"#dm-promo-wrap{{--ink0:{tk['ink']};--sub0:{tk['sub']}}}"
    if brand and re.fullmatch(r"#[0-9A-Fa-f]{6}", brand):
        dark = _feat_mix(brand, .78, "#000000")
        extra += f"#dm-promo-wrap{{--acc:{brand};--acc2:{dark if _hex_luminance(brand) > .35 else brand};--glow:{brand}}}"
    return _mm_css_base_fn(theme) + extra + MM_CSS_EXT

MM_CSS_EXT = r"""
/* [v24] 히어로 추가 4종 */
.mm-kvb{min-height:860px;text-align:center}
.mm-kvb-in{position:relative;max-width:1100px;margin:0 auto;padding:90px 24px 90px}
.mm-fans{position:relative;display:flex;justify-content:center;align-items:flex-end;gap:0;margin:40px auto 34px;height:360px}
.mm-fan{height:300px;width:auto;max-width:240px;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55));position:relative;z-index:1}
.mm-fans.n3 .mm-fan:first-child{transform:rotate(-9deg) translate(40px,10px)}.mm-fans.n3 .mm-fan:last-child{transform:rotate(9deg) translate(-40px,10px)}
.mm-fans.n2 .mm-fan:first-child{transform:rotate(-6deg) translateX(20px)}.mm-fans.n2 .mm-fan:last-child{transform:rotate(6deg) translateX(-20px)}
.mm-fan.c{height:350px;max-width:280px;z-index:2}
.mm-floor{position:absolute;left:15%;right:15%;bottom:-6px;height:40px;border-radius:50%;background:radial-gradient(ellipse at center,color-mix(in srgb,var(--glow) 70%,transparent),transparent 70%);filter:blur(6px);z-index:0}
.mm-kvb-h{font-size:clamp(24px,2.6vw,34px);font-weight:800;line-height:1.4;letter-spacing:-.04em;margin:0}
.mm-kvb .mm-hero-sub{margin:14px auto 0}
.mm-kvd{min-height:820px}
.mm-kvd-in{position:relative;max-width:1200px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;min-height:820px;padding:0 32px;align-items:center}
.mm-kvd-t{position:relative;z-index:3;padding:80px 0}
.mm-kvd-t .mm-logo{text-transform:uppercase}
.mm-kvd-v{position:relative;align-self:stretch}
.mm-kvd-ph{position:absolute;bottom:0;left:0;height:92%;max-width:80%;object-fit:contain;object-position:bottom;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent);mask-image:linear-gradient(180deg,#000 75%,transparent)}
.mm-kvd-bk{position:absolute;right:0;bottom:10%;width:44%;max-width:280px;transform:rotate(6deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.5));z-index:2}
.mm-kvk-top{min-height:540px;display:flex;align-items:center;justify-content:center;text-align:center}
.mm-kvk-in{position:relative;z-index:3;padding:80px 24px 90px}
.mm-kvk.ph .mm-kvk-top{justify-content:flex-start;text-align:left}.mm-kvk.ph .mm-kvk-in{width:100%;max-width:1100px;margin:0 auto;padding-right:40%}.mm-kvk.ph .mm-kvt-top{text-align:left}
.mm-kvk-ph{position:absolute;right:6%;bottom:0;height:90%;max-width:34%;object-fit:contain;object-position:bottom;z-index:2;-webkit-mask-image:linear-gradient(180deg,#000 80%,transparent);mask-image:linear-gradient(180deg,#000 80%,transparent)}
.mm-kvk-bot{background:var(--lt);color:var(--ink0);border-bottom:1px solid #eceef2}
.mm-kvk-bin{max-width:1100px;margin:0 auto;padding:46px 32px 52px;display:grid;grid-template-columns:1.2fr 1fr;gap:10px 40px;align-items:center}
.mm-kvk-h{grid-column:1;font-size:clamp(24px,2.6vw,34px);font-weight:800;line-height:1.38;letter-spacing:-.04em;margin:0}
.mm-kvk-h em{font-style:normal;color:var(--acc2)}
.mm-kvk-s{grid-column:1;margin:4px 0 0;color:var(--sub0);font-size:16px;line-height:1.7}
.mm-chips{grid-column:2;grid-row:1/3;display:grid;gap:8px}
.mm-chips span{display:flex;gap:14px;align-items:center;background:var(--tint);border-radius:12px;padding:12px 18px;font-weight:700;font-size:15px}
.mm-chips small{font-size:12px;color:var(--acc2);font-weight:800;min-width:30px}
.mm-kvk-bot .mm-btns{grid-column:1/3;margin-top:14px}
.mm-kvk-bot .mm-btn.line{color:var(--ink0);border-color:rgba(0,0,0,.2)}
.mm-kvi{min-height:820px;display:flex;align-items:flex-end}
.mm-kvi-img{position:absolute;inset:0;z-index:-1;background-size:cover;background-position:center}
.mm-kvi.pho .mm-kvi-img{background-size:auto 92%;background-position:right 8% bottom;background-repeat:no-repeat}
.mm-kvi-img:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,color-mix(in srgb,var(--k1) 92%,transparent) 0%,color-mix(in srgb,var(--k1) 40%,transparent) 55%,transparent 100%),linear-gradient(90deg,color-mix(in srgb,var(--k1) 65%,transparent),transparent 65%)}
.mm-kvi-in{position:relative;max-width:1200px;width:100%;margin:0 auto;padding:0 32px 90px;color:#fff;--hon:#fff}
.mm-kvi-wm{font-family:var(--mmen);font-weight:800;letter-spacing:.3em;text-transform:uppercase;color:var(--acc);margin:0 0 10px;font-size:15px}
.mm-kvi-h{font-weight:900;font-size:clamp(36px,5.4vw,76px);line-height:1.15;letter-spacing:-.05em;margin:0;max-width:900px}
.mm-kvi-h em{font-style:normal;color:var(--hl)}
.mm-kvi-act{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.mm-play{display:inline-flex;align-items:center;gap:12px;color:#fff;text-decoration:none;font-weight:800;margin-top:34px}
.mm-play i{width:58px;height:58px;border-radius:50%;border:2px solid rgba(255,255,255,.7);display:flex;align-items:center;justify-content:center;font-style:normal;font-size:16px;background:rgba(255,255,255,.08);backdrop-filter:blur(6px)}
/* [v25] KV 이미지형 */
.mm-kvx{min-height:780px;display:flex;align-items:stretch;color:var(--hon)}
.mm-kvx-img{position:absolute;inset:0;z-index:-2;background-size:cover;background-repeat:no-repeat}
.mm-kvx-scrim{position:absolute;inset:0;z-index:-1;pointer-events:none}
.tp-left .mm-kvx-scrim{background:linear-gradient(90deg,color-mix(in srgb,var(--k1) 90%,transparent) 0%,color-mix(in srgb,var(--k1) 62%,transparent) 34%,transparent 64%)}
.tp-right .mm-kvx-scrim{background:linear-gradient(270deg,color-mix(in srgb,var(--k1) 90%,transparent) 0%,color-mix(in srgb,var(--k1) 62%,transparent) 34%,transparent 64%)}
.tp-center .mm-kvx-scrim{background:radial-gradient(ellipse 52% 48% at 50% 50%,color-mix(in srgb,var(--k1) 72%,transparent),transparent 78%),color-mix(in srgb,var(--k1) 22%,transparent)}
.tp-bottom .mm-kvx-scrim{background:linear-gradient(0deg,color-mix(in srgb,var(--k1) 94%,transparent) 0%,color-mix(in srgb,var(--k1) 60%,transparent) 34%,transparent 62%)}
.mm-kvx-in{position:relative;z-index:2;width:100%;max-width:1200px;margin:0 auto;padding:90px 40px;display:flex}
.tp-left .mm-kvx-in{align-items:center;justify-content:flex-start}.tp-right .mm-kvx-in{align-items:center;justify-content:flex-end}
.tp-center .mm-kvx-in{align-items:center;justify-content:center;text-align:center}.tp-bottom .mm-kvx-in{align-items:flex-end;justify-content:flex-start}
.mm-kvx-t{max-width:540px}.tp-center .mm-kvx-t{max-width:820px}.tp-bottom .mm-kvx-t{max-width:760px}
.tp-center .mm-hero-sub{margin-left:auto;margin-right:auto}
.mm-kvx-top{font-size:15px;font-weight:600;letter-spacing:.02em;margin:0 0 16px;color:color-mix(in srgb,var(--hon) 85%,transparent)}
.mm-kvx-h{font-size:clamp(24px,2.6vw,36px);font-weight:800;line-height:1.38;letter-spacing:-.04em;margin:24px 0 0}
.mm-kvx-h em{font-style:normal;color:var(--hl)}
.mm-kvx-t>*{text-shadow:0 2px 22px color-mix(in srgb,var(--k1) 70%,transparent)}
.mm-kvx-ph{position:absolute;bottom:0;right:5%;height:88%;max-width:36%;object-fit:contain;object-position:bottom;z-index:1;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent 99%);mask-image:linear-gradient(180deg,#000 75%,transparent 99%)}
.tp-right .mm-kvx-ph{right:auto;left:5%}
/* [v25] 배경 이미지 위 글자 가독성 · 배경 있는 강사 사진 좌우 페이드 · 워드마크 줄바꿈 금지 */
.mm-kvimg:after{background:color-mix(in srgb,var(--k1) 46%,transparent)!important}
.mm-kvimg~div *,.mm-kvimg~p,.mm-kvimg~div{text-shadow:0 2px 20px color-mix(in srgb,var(--k1) 65%,transparent)}
.mm-logo{white-space:nowrap}
#dm-promo-wrap.ph-box .mm-ph,#dm-promo-wrap.ph-box .mm-kvd-ph,#dm-promo-wrap.ph-box .mm-kvk-ph,#dm-promo-wrap.ph-box .mm-kvx-ph,#dm-promo-wrap.ph-box .mm-cred-ph img,#dm-promo-wrap.ph-box .mm-kvi.pho .mm-kvi-img{
 -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 16%,#000 84%,transparent 100%),linear-gradient(180deg,transparent 0,#000 14%,#000 72%,transparent 99%);-webkit-mask-composite:source-in;
 mask-image:linear-gradient(90deg,transparent 0,#000 16%,#000 84%,transparent 100%),linear-gradient(180deg,transparent 0,#000 14%,#000 72%,transparent 99%);mask-composite:intersect}
@media(max-width:900px){
 .mm-kvx{flex-direction:column;min-height:0;background:var(--k1)}
 .mm-kvx-img{position:relative;inset:auto;z-index:0;height:62vw;background-size:cover}
 .mm-kvx-scrim{top:auto;bottom:auto;height:62vw;background:linear-gradient(0deg,var(--k1) 0%,transparent 40%)!important}
 .mm-kvx-in{padding:10px 20px 70px;justify-content:center!important;text-align:center}.mm-kvx-t{max-width:none}.mm-kvx .mm-btns{justify-content:center}.mm-kvx .mm-hero-sub{margin:16px auto 0}
 .mm-kvx-ph{display:none}
}
/* [v24] 섹션 추가 */
.mm-faqs{max-width:860px;margin:0 auto;text-align:left;display:grid;gap:10px}
.mm-faq{border:1px solid #E5E7EB;border-radius:14px;background:#fff;overflow:hidden}
.mm-faq summary{cursor:pointer;list-style:none;padding:20px 24px;font-weight:700;font-size:16.5px;display:flex;gap:12px}
.mm-faq summary::-webkit-details-marker{display:none}.mm-faq summary b{color:var(--acc2)}
.mm-faq summary:after{content:"+";margin-left:auto;color:var(--sub0);font-weight:400;font-size:22px;line-height:1}.mm-faq[open] summary:after{content:"–"}
.mm-faq p{margin:0;padding:0 24px 22px 54px;color:var(--sub0);font-size:15.5px;line-height:1.75}
.mm-tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.mm-tile{padding:30px 24px;border-radius:18px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);text-align:left}
.mm-tile span{font-family:'Montserrat',sans-serif;font-weight:800;color:var(--acc);font-size:14px;letter-spacing:.1em}
.mm-tile b{display:block;font-size:20px;margin-top:12px;letter-spacing:-.03em}
.mm-big-stat{font-family:'Montserrat',var(--sans);font-weight:900;font-size:clamp(36px,5vw,64px);color:var(--acc2);margin:0 0 16px;letter-spacing:-.02em}
.mm-tags{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}.mm-tags span{background:#fff;border-radius:99px;padding:8px 16px;font-weight:700;font-size:14px}
.mm-cbs{display:grid;grid-template-columns:1fr auto 1fr;gap:20px;align-items:center;text-align:left}
.mm-cb{background:var(--tint);border-radius:20px;padding:30px 28px}.mm-cb-t{display:inline-block;background:var(--acc2);color:#fff;font-weight:800;padding:6px 14px;border-radius:99px;font-size:14px}
.mm-cb ul{margin:16px 0 0;padding-left:18px}.mm-cb li{font-size:15.5px;line-height:1.9}.mm-cb p{margin:14px 0 0;font-weight:700;color:var(--ink)}
.mm-plus{font-style:normal;font-size:40px;font-weight:300;color:var(--acc)}
.mm-letter{max-width:760px;margin:0 auto;background:#fff;border-radius:24px;padding:60px 56px;box-shadow:0 20px 60px rgba(16,24,48,.08);text-align:left}
.mm-letter .mm-h{font-size:clamp(26px,3vw,36px)}.mm-letter-b{margin-top:28px}.mm-letter-b p{font-size:17px;line-height:1.95;color:var(--sub);margin:0 0 16px}
.mm-letter-l{font-weight:800;font-size:19px;margin:26px 0 0}.mm-sign{font-family:var(--script);font-size:34px;color:var(--acc2);text-align:right;margin:24px 0 0}
.mm-box-q{max-width:760px;margin:0 auto;padding:26px 30px;border:1.5px solid var(--acc);border-radius:16px;font-size:clamp(18px,2vw,22px);font-weight:800;color:var(--hl)}
.mm-secimg{max-width:1100px;margin:0 auto;padding:0 24px 80px}.mm-secimg img{display:block;width:100%;border-radius:20px;max-height:620px;object-fit:cover}
/* [v24] 섹션별 톤 · 크기 · 정렬 (편집 패널에서 지정) */
.tone-light .mm-sec{background:var(--lt)!important;color:var(--ink0)!important;--ink:var(--ink0);--sub:var(--sub0)}
.tone-tint .mm-sec{background:var(--tint)!important;color:var(--ink0)!important;--ink:var(--ink0);--sub:var(--sub0)}
.tone-dark .mm-sec{background:var(--dk)!important;color:#fff!important;--ink:#fff;--sub:rgba(255,255,255,.66)}
.sz-s .mm-h{font-size:clamp(24px,2.8vw,36px)!important}.sz-l .mm-h{font-size:clamp(36px,5vw,66px)!important}
.sz-s .mm-stmt-l{font-size:clamp(22px,2.8vw,34px)!important}.sz-l .mm-stmt-l{font-size:clamp(34px,5vw,66px)!important}
.al-left .mm-sec .ed-in{text-align:left}.al-left .mm-head{margin-left:0}.al-left .mm-hs{margin-left:0}.al-left .mm-pro-b{margin-left:0}
@media(max-width:900px){
 .mm-kvb{min-height:0}.mm-fans{height:250px}.mm-fan{height:200px;max-width:150px}.mm-fan.c{height:240px;max-width:180px}
 .mm-kvd-in{grid-template-columns:1fr;min-height:0;padding:0 20px;text-align:center}.mm-kvd-t{padding:60px 0 10px}.mm-kvd-t .mm-btns{justify-content:center}.mm-kvd-t .mm-hero-sub{margin:18px auto 0}
 .mm-kvd-t .mm-kvt-top{text-align:center!important}.mm-kvd-v{min-height:380px}.mm-kvd-ph{left:4%;height:100%}.mm-kvd-bk{width:40%}
 .mm-kvk-top{min-height:420px}.mm-kvk-ph{display:none}.mm-kvk.ph .mm-kvk-in{padding-right:20px;text-align:center}.mm-kvk.ph .mm-kvt-top{text-align:center}.mm-kvi.pho .mm-kvi-img{opacity:.45;background-position:center bottom}.mm-kvk-bin{grid-template-columns:1fr;padding:34px 20px 40px}.mm-chips{grid-column:1;grid-row:auto}.mm-kvk-bot .mm-btns{grid-column:1}
 .mm-kvi{min-height:640px}.mm-kvi-in{padding:0 20px 70px}
 .mm-cbs{grid-template-columns:1fr}.mm-plus{text-align:center}.mm-letter{padding:40px 24px}
 .al-left .mm-sec .ed-in{text-align:center}
}
"""


# ── [v26] 섹션별 레이아웃 변형 · 자동 배치 · 대비 자동 보정 ─────────────────────
# 같은 카드가 반복되지 않게, 섹션 성격에 맞는 레이아웃을 여러 개 두고 페이지 흐름에 맞춰 자동으로 고른다.
MM_LAYOUTS = {   # type → [(키, 이름, 모양)]  모양이 같은 섹션이 연달아 오지 않게 배치
    "points": [("zigzag", "지그재그 (번호 · 키워드 강조)", "rows"), ("split", "2단 분할 (제목 고정 + 목록)", "split"), ("cards", "카드 (교육 철학형)", "card3")],
    "three_col": [("rows", "번호 리스트 (큰 번호 · 가로 줄)", "rows"), ("feature", "대표 특징 강조 (1 + 나머지)", "bento"), ("bubble", "질문 → 답 카드", "card3")],
    "cascade": [("versus", "대비형 (고민 ↔ 해결)", "split"), ("chat", "대화형 (말풍선)", "chat"), ("qa", "고민 카드 → 해결 카드", "card3")],
    "flow": [("steps", "3단계 프로세스 (큰 번호 · 화살표)", "process"), ("timeline", "세로 타임라인", "timeline"), ("table", "표형 (단계 블록)", "table")],
    "course_stages": [("roadmap", "로드맵 (단계 노드)", "roadmap"), ("table", "표형 커리큘럼", "table"), ("timeline", "세로 타임라인", "timeline")],
    "target": [("checks", "체크 카드 2열", "grid2"), ("persona", "페르소나 (학생 상황 인용)", "persona"), ("list", "체크리스트 (한 줄씩 크게)", "list")],
    "reviews": [("featured", "대표 후기 인용 + 목록", "quote"), ("carousel", "가로로 넘기는 후기", "carousel"), ("grid", "후기 그리드", "grid")],
    "credentials": [("timeline", "경력 타임라인", "timeline"), ("profile", "프로필 + 이력 목록", "split")],
    "lineup": [("feature", "대형 교재 이미지 + 상세 구성", "split"), ("shelf", "교재 진열", "shelf")],
    "stats": [("grid", "숫자 강조 그리드", "grid"), ("bands", "가로 띠", "bands")],
    "statement": [("mark", "형광펜 강조", "center"), ("big", "대형 문장 + 세로 바", "big")],
    "prologue": [("center", "가운데 정렬 (서체 타이틀)", "center"), ("split", "2단 (제목 + 본문)", "split")],
    "quote": [("center", "큰 따옴표 인용", "center"), ("split", "2단 인용", "split")],
}
MM_LAYOUT_NAME = {t: {k: n for k, n, _ in v} for t, v in MM_LAYOUTS.items()}
MM_LAYOUT_SHAPE = {t: {k: s for k, _, s in v} for t, v in MM_LAYOUTS.items()}

MM_TONE_TYPE = {"hero": "d", "statement": "l", "prologue": "d", "cascade": "t", "points": "d", "three_col": "l", "flow": "l", "course_stages": "l",
                "target": "t", "reviews": "d", "credentials": "d", "stats": "d", "lineup": "l", "faq": "l", "pass_box": "t", "closing": "d", "notice": "d",
                "video": "d", "index_tiles": "d", "manifesto": "d", "benefit": "d", "combo": "l", "letter": "t", "feature_stat": "t", "quote": "d", "marquee": "x"}
MM_TONE_LAY = {("points", "zigzag"): "l", ("three_col", "rows"): "t", ("cascade", "versus"): "l", ("flow", "steps"): "d", ("course_stages", "roadmap"): "t",
               ("target", "persona"): "d", ("target", "list"): "l", ("statement", "big"): "d", ("prologue", "split"): "l", ("quote", "split"): "t"}

def mm_block_tone(b) -> str:
    s_ = b.get("_style") or {}
    if s_.get("tone") in ("light", "tint", "dark"):
        return {"light": "l", "tint": "t", "dark": "d"}[s_["tone"]]
    return MM_TONE_LAY.get((b.get("type"), b.get("mm_layout")), MM_TONE_TYPE.get(b.get("type"), "l"))

def mm_balance_tones(blocks: list) -> list:
    """어두운 섹션이 3번 연달아 나오거나 같은 밝은 배경이 붙지 않게, 자동으로 고른 섹션만 배경 톤을 조정"""
    for b in blocks:
        s_ = b.get("_style") or {}
        if s_.get("auto"):
            s_.pop("tone", None); s_.pop("auto", None)
    hist = []
    for b in blocks:
        if b.get("hidden") or b.get("type") in ("marquee",):
            continue
        t = mm_block_tone(b)
        s_ = b.get("_style") or {}
        user = s_.get("tone") and not s_.get("auto")
        if not user and b.get("type") not in ("hero", "closing", "notice", "pass_box"):
            if t == "d" and hist[-2:] == ["d", "d"]:
                b.setdefault("_style", {}).update(tone="tint" if (hist and hist[-1] != "t") else "light", auto=1); t = mm_block_tone(b)
            elif t in ("l", "t") and hist and hist[-1] == t:
                b.setdefault("_style", {}).update(tone="tint" if t == "l" else "light", auto=1); t = mm_block_tone(b)
        hist.append(t)
    return blocks

def mm_assign_layouts(blocks: list, seed: int = None, keep_manual: bool = True, only_missing: bool = False) -> list:
    """섹션 목적에 맞는 레이아웃을 고르되, 바로 앞 섹션과 같은 모양·3단 카드 반복을 피한다"""
    rnd = random.Random(seed)
    prev, card3, used = "hero", 0, set()
    for b in blocks:
        if b.get("hidden"):
            continue
        t = b.get("type")
        opts = MM_LAYOUTS.get(t)
        if not opts:
            prev = t
            continue
        if ((keep_manual and b.get("_lay_manual")) or only_missing) and b.get("mm_layout") in MM_LAYOUT_NAME[t]:
            prev = MM_LAYOUT_SHAPE[t][b["mm_layout"]]
            card3 += prev == "card3"
            continue
        order = list(opts)
        if len(order) > 2 and rnd.random() < .35:          # 매번 똑같지 않게 1·2순위를 가끔 바꿈
            order[0], order[1] = order[1], order[0]
        pick = None
        for k, _, shp in order:
            if shp == prev or (shp == "card3" and card3 >= 1) or (t, k) in used:
                continue
            pick = (k, shp); break
        if not pick:
            pick = next(((k, s) for k, _, s in order if s != prev), (order[0][0], order[0][2]))
        b["mm_layout"] = pick[0]
        used.add((t, pick[0]))
        card3 += pick[1] == "card3"
        prev = pick[1]
    return mm_balance_tones(blocks)

def _mm_lay(b, t, default):
    v = b.get("mm_layout")
    return v if v in MM_LAYOUT_NAME.get(t, {}) else default

# ── 변형 렌더러 ──
_mm_points_cards, _mm_three_bubble, _mm_cascade_qa = mm_points, mm_three_col, mm_cascade
_mm_flow_table, _mm_course_table, _mm_target_checks = mm_flow, mm_course_stages, mm_target
_mm_reviews_grid, _mm_cred_profile, _mm_lineup_shelf = mm_reviews, mm_credentials, mm_lineup
_mm_stats_bands, _mm_stmt_mark, _mm_pro_center, _mm_quote_center = mm_stats, mm_statement, mm_prologue, mm_quote

def _mm_kw(p):
    return str(p.get("keyword", "")).strip("「」 ")

def mm_points_v(b, x):
    lay = _mm_lay(b, "points", "cards")
    pts = [p for p in (b.get("points") or []) if isinstance(p, dict)][:5]
    en = b.get("title_en") if b.get("title_en") and b.get("title_en") != b.get("title_ko") else ""
    if lay == "cards" or not pts:
        return _mm_points_cards(b, x)
    if lay == "zigzag":
        rows = "".join(f'<div class="mz-row{" r" if k % 2 else ""}"><div class="mz-n"><span>{k + 1:02d}</span><b>{_mm_e(_mm_kw(p) or p.get("label", ""))}</b></div>'
                       f'<div class="mz-t"><h4>{_mm_rich(p.get("line", ""))}</h4><p>{_mm_rich(p.get("desc", ""))}</p></div></div>' for k, p in enumerate(pts))
        return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head(en or "Point", b.get("title_ko") or "기획 의도")}'
                f'<div class="mz">{rows}</div></div></section>')
    items = "".join(f'<li><span class="ms-no">{k + 1:02d}</span><div><em class="ms-kw">{_mm_e(_mm_kw(p))}</em><h4>{_mm_rich(p.get("line", ""))}</h4><p>{_mm_rich(p.get("desc", ""))}</p></div></li>'
                    for k, p in enumerate(pts))
    return (f'<section class="ed-sec mm-sec mm-dk2"><div class="ed-in ms"><div class="ms-l"><p class="mm-lab">{_mm_e(en or "Point")}</p>'
            f'<h2 class="mm-h">{_mm_title(b.get("title_ko") or "기획 의도")}</h2></div><ol class="ms-r">{items}</ol></div></section>')

def mm_three_col_v(b, x):
    lay = _mm_lay(b, "three_col", "bubble")
    items = [it for it in (b.get("items") or []) if isinstance(it, dict)][:5]
    if lay == "bubble" or not items:
        return _mm_three_bubble(b, x)
    head = _mm_head(b.get("title_en") or "Features", b.get("title_ko", ""))
    if lay == "rows":
        rows = "".join(f'<div class="mr-row"><span class="mr-n">{_mm_e(it.get("no") or f"{k + 1:02d}")}</span><div class="mr-t"><h4>{_mm_rich(it.get("title", ""))}</h4>'
                       f'<p>{_mm_rich(it.get("desc", ""))}</p></div>' + (f'<span class="mr-tag">{_mm_e(it.get("small"))}</span>' if it.get("small") else "") + '</div>'
                       for k, it in enumerate(items))
        return f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in">{head}<div class="mr">{rows}</div></div></section>'
    first, rest = items[0], items[1:]
    side = "".join(f'<div class="mf-s"><span>{_mm_e(it.get("no") or f"{k + 2:02d}")}</span><div><h4>{_mm_rich(it.get("title", ""))}</h4><p>{_mm_rich(it.get("desc", ""))}</p></div></div>'
                   for k, it in enumerate(rest))
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{head}<div class="mf"><div class="mf-main">'
            + (f'<small>{_mm_e(first.get("small"))}</small>' if first.get("small") else "")
            + f'<span class="mf-no">{_mm_e(first.get("no") or "01")}</span><h3>{_mm_rich(first.get("title", ""))}</h3><p>{_mm_rich(first.get("desc", ""))}</p></div>'
            f'<div class="mf-side">{side}</div></div></div></section>')

def mm_cascade_v(b, x):
    lay = _mm_lay(b, "cascade", "qa")
    pairs = [p for p in (b.get("pairs") or []) if isinstance(p, dict)][:4]
    if lay == "qa" or not pairs:
        return _mm_cascade_qa(b, x)
    head = _mm_head(b.get("pre") or "Q&A", b.get("title", ""))
    if lay == "versus":
        L = "".join(f'<li><i aria-hidden="true">?</i>{_mm_rich(p.get("worry", ""))}</li>' for p in pairs)
        R = "".join(f'<li><i aria-hidden="true">✓</i><div>' + (f'<b>{_mm_e(p.get("tag"))}</b>' if p.get("tag") else "") + f'{_mm_rich(p.get("fix", ""))}</div></li>' for p in pairs)
        return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{head}<div class="mv"><div class="mv-l"><p class="mv-h">이런 고민이라면</p><ul>{L}</ul></div>'
                f'<i class="mv-ar" aria-hidden="true">→</i><div class="mv-r"><p class="mv-h">이렇게 해결합니다</p><ul>{R}</ul></div></div></div></section>')
    rows = "".join(f'<div class="mc-q"><span>{_mm_rich(p.get("worry", ""))}</span></div><div class="mc-a"><span>'
                   + (f'<b>{_mm_e(p.get("tag"))}</b>' if p.get("tag") else "") + f'{_mm_rich(p.get("fix", ""))}</span></div>' for p in pairs)
    return f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in">{head}<div class="mc">{rows}</div></div></section>'

def mm_flow_v(b, x):
    lay = _mm_lay(b, "flow", "table")
    steps = [s_ for s_ in (b.get("steps") or []) if isinstance(s_, dict)][:5]
    if lay == "table" or not steps:
        return _mm_flow_table(b, x)
    res = f'<p class="mm-res"><mark>{_mm_rich(b.get("result"))}</mark></p>' if b.get("result") else ""
    if lay == "steps":
        cells = "".join(f'<div class="mp-s"><span class="mp-n">{k + 1:02d}</span><h4>{_mm_rich(s_.get("label", ""))}</h4><p>{_mm_rich(s_.get("desc", ""))}</p></div>'
                        + ('<i class="mp-ar" aria-hidden="true"></i>' if k < len(steps) - 1 else "") for k, s_ in enumerate(steps))
        return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in">{_mm_head("Process", b.get("title", ""))}'
                f'<div class="mp n{len(steps)}">{cells}</div>{res}</div></section>')
    nodes = "".join(f'<div class="mt-i{" r" if k % 2 else ""}"><span class="mt-dot">{k + 1}</span><div class="mt-c"><small>STEP {k + 1:02d}</small>'
                    f'<h4>{_mm_rich(s_.get("label", ""))}</h4><p>{_mm_rich(s_.get("desc", ""))}</p></div></div>' for k, s_ in enumerate(steps))
    return f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head("Process", b.get("title", ""))}<div class="mt">{nodes}</div>{res}</div></section>'

def mm_course_v(b, x):
    lay = _mm_lay(b, "course_stages", "table")
    stages = [s_ for s_ in (b.get("stages") or []) if isinstance(s_, dict)]
    if lay == "table" or not stages:
        return _mm_course_table(b, x)
    head = _mm_head("Curriculum", b.get("title") or "MAIN 커리큘럼")
    def items_html(stg):
        return "".join(f'<div class="mrm-it">' + (f'<span class="mm-tag">{_mm_e(it.get("badge"))}</span>' if it.get("badge") else "")
                       + f'<b>{_mm_e(it.get("name", ""))}</b>' + (f'<em>{_mm_rich(it.get("title"))}</em>' if it.get("title") else "")
                       + (f'<p>{_mm_rich(it.get("desc"))}</p>' if it.get("desc") else "") + '</div>' for it in (stg.get("items") or []) if isinstance(it, dict))
    if lay == "roadmap":
        cols = "".join(f'<div class="mrm-c"><div class="mrm-node"><span>{k + 1:02d}</span></div><p class="mrm-l">{_mm_e(stg.get("label", ""))}</p>{items_html(stg)}</div>'
                       for k, stg in enumerate(stages))
        return f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in">{head}<div class="mrm n{min(len(stages), 4)}">{cols}</div></div></section>'
    nodes = "".join(f'<div class="mt-i"><span class="mt-dot">{k + 1}</span><div class="mt-c"><small>{_mm_e(stg.get("label", ""))}</small>{items_html(stg)}</div></div>'
                    for k, stg in enumerate(stages))
    return f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{head}<div class="mt left">{nodes}</div></div></section>'

def mm_target_v(b, x):
    lay = _mm_lay(b, "target", "checks")
    checks = [(it.get("title", ""), it.get("desc", "")) if isinstance(it, dict) else (str(it), "") for it in (b.get("checks") or [])]
    if lay == "checks" or not checks:
        return _mm_target_checks(b, x)
    head = _mm_head("For you", b.get("title") or "이런 학생에게 추천합니다", b.get("sub", ""))
    if lay == "persona":
        cards = "".join(f'<div class="mpe"><span class="mpe-av">{"ABCDEF"[k]}</span><p class="mpe-q">“{_mm_rich(t)}”</p>'
                        + (f'<p class="mpe-a">{_mm_rich(d)}</p>' if d else "") + '</div>' for k, (t, d) in enumerate(checks[:6]))
        return f'<section class="ed-sec mm-sec mm-dk2"><div class="ed-in">{head}<div class="mpes">{cards}</div></div></section>'
    lis = "".join(f'<li><i aria-hidden="true">✓</i><div><b>{_mm_rich(t)}</b>' + (f'<span>{_mm_rich(d)}</span>' if d else "") + '</div></li>' for t, d in checks)
    return f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{head}<ul class="mli">{lis}</ul></div></section>'

def mm_reviews_v(b, x):
    lay = _mm_lay(b, "reviews", "grid")
    revs = x.get("reviews") or []
    if lay == "grid" or not revs:
        return _mm_reviews_grid(b, x)
    head = _mm_head("Reviews", b.get("title") or "수많은 선택에는 이유가 있습니다", b.get("sub", ""))
    card = lambda c, n, t: f'<figure class="mm-rv"><blockquote>{_mm_e(t)}</blockquote><figcaption>{_mm_e(n)}' + (f' · {_mm_e(c)}' if c else "") + '</figcaption></figure>'
    if lay == "featured":
        c0, n0, t0 = revs[0]
        rest = "".join(card(*r) for r in revs[1:5])
        return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in">{head}<figure class="mq-big"><i aria-hidden="true">“</i><blockquote>{_mm_e(t0)}</blockquote>'
                f'<figcaption>{_mm_e(n0)}' + (f' · {_mm_e(c0)}' if c0 else "") + f'</figcaption></figure>' + (f'<div class="mm-rvs n{min(len(revs) - 1, 4)}">{rest}</div>' if rest else "") + '</div></section>')
    cards = "".join(card(*r) for r in revs[:10])
    return (f'<section class="ed-sec mm-sec mm-dk"><div class="ed-in">{head}<div class="mca">{cards}</div>'
            '<p class="mca-hint">옆으로 넘겨 보세요 →</p></div></section>')

def mm_credentials_v(b, x):
    lay = _mm_lay(b, "credentials", "profile")
    items = x.get("career") or []
    if lay == "profile" or not items:
        return _mm_cred_profile(b, x)
    ph = x.get("photo")
    nodes = "".join(f'<li><span class="mct-dot"></span>{_mm_e(t)}</li>' for t in items)
    return (f'<section class="ed-sec mm-sec mm-dk mm-cred{" ph" if ph else ""}"><div class="ed-in">'
            + (f'<div class="mm-cred-ph"><img src="{ph}" alt=""></div>' if ph else "")
            + f'<div class="mm-cred-t"><p class="mm-lab">Instructor</p><h2 class="mm-h">{_mm_title(b.get("title") or (x.get("inst", "") + " 선생님"))}</h2>'
            + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "") + f'<ul class="mct">{nodes}</ul></div></div></section>')

def mm_lineup_v(b, x):
    lay = _mm_lay(b, "lineup", "shelf")
    imgs = x.get("books") or []
    books = [bk for bk in (b.get("books") or []) if isinstance(bk, dict)]
    if lay == "shelf" or not imgs:
        return _mm_lineup_shelf(b, x)
    det = "".join(f'<div class="mlf-b"><b>{_mm_e(bk.get("name", ""))}</b><ul>' + "".join(f'<li>{_mm_e(t)}</li>' for t in (bk.get("items") or [])) + '</ul></div>' for bk in books)
    st_ = "".join(f'<li><span>{_mm_e(s.get("no") or f"{k + 1:02d}")}</span><div><b>{_mm_e(s.get("name", ""))}</b><p>{_mm_rich(s.get("desc", ""))}</p></div></li>'
                  for k, s in enumerate(b.get("structure") or []) if isinstance(s, dict))
    thumbs = "".join(f'<img src="{s}" alt="">' for s in imgs[1:4])
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in">{_mm_head(b.get("title_en") or "Textbook", b.get("title_ko", ""))}'
            f'<div class="mlf"><div class="mlf-img"><img class="mlf-main" src="{imgs[0]}" alt="">' + (f'<div class="mlf-th">{thumbs}</div>' if thumbs else "") + '</div>'
            f'<div class="mlf-t">{det}' + (f'<ol class="mlf-s">{st_}</ol>' if st_ else "") + '</div></div></div></section>')

def mm_stats_v(b, x):
    lay = _mm_lay(b, "stats", "bands")
    rows = x.get("stats") or []
    if lay == "bands" or not rows:
        return _mm_stats_bands(b, x)
    cells = "".join(f'<div class="msg-c"><p><b data-count="{_ehtml.escape(re.sub(r"[^0-9.]", "", r[0]) or r[0])}">{_mm_e(r[0])}</b><span>{_mm_e(r[1])}</span></p><small>{_mm_e(r[2])}</small></div>'
                    for r in rows[:4])
    return (f'<section class="ed-sec mm-sec mm-dk2"><div class="ed-in">{_mm_head("Record", b.get("title", ""), b.get("sub", ""))}'
            f'<div class="msg n{min(len(rows), 4)}">{cells}</div></div></section>')

def mm_statement_v(b, x):
    if _mm_lay(b, "statement", "mark") == "mark":
        return _mm_stmt_mark(b, x)
    return (f'<section class="ed-sec mm-sec mm-dk mm-big"><div class="ed-in"><p class="mm-big-l">{_mm_rich(b.get("line", ""))}</p>'
            + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "") + '</div></section>')

def mm_prologue_v(b, x):
    if _mm_lay(b, "prologue", "center") == "center":
        return _mm_pro_center(b, x)
    body = "".join(f'<p>{_mm_rich(t)}</p>' for t in (b.get("body") or []) if t)
    return (f'<section class="ed-sec mm-sec mm-lt"><div class="ed-in m2"><div class="m2-l"><p class="mm-lab">{_mm_e(b.get("script") or "Prologue")}</p>'
            f'<h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2>' + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "")
            + f'</div><div class="m2-r">{body}' + (f'<p class="m2-c">{_mm_rich(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></div></section>')

def mm_quote_v(b, x):
    if _mm_lay(b, "quote", "center") == "center":
        return _mm_quote_center(b, x)
    body = "".join(f'<p>{_mm_rich(t)}</p>' for t in (b.get("body") or []))
    return (f'<section class="ed-sec mm-sec mm-tint"><div class="ed-in m2"><div class="m2-l"><i class="mm-qm" aria-hidden="true">“</i>'
            f'<h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2></div><div class="m2-r">'
            + (f'<p class="m2-lead">{_mm_rich(b.get("lead"))}</p>' if b.get("lead") else "") + body
            + (f'<p class="m2-c">{_mm_rich(b.get("closing"))}</p>' if b.get("closing") else "") + '</div></div></section>')

MM_RENDERERS.update({"points": mm_points_v, "three_col": mm_three_col_v, "cascade": mm_cascade_v, "flow": mm_flow_v,
                     "course_stages": mm_course_v, "target": mm_target_v, "reviews": mm_reviews_v, "credentials": mm_credentials_v,
                     "lineup": mm_lineup_v, "stats": mm_stats_v, "statement": mm_statement_v, "prologue": mm_prologue_v, "quote": mm_quote_v})

# ── 대비(가독성) 자동 보정: 테마 색을 실제 쓰이는 배경마다 계산해 4.5:1 이상으로 맞춘 '안전 색'을 만든다 ──
def _cg_rgb(h):
    h = str(h).lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[k:k + 2], 16) for k in (0, 2, 4))

def _cg_hex(c):
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in c)

def _cg_mix(a, b, t):
    a, b = _cg_rgb(a), _cg_rgb(b)
    return _cg_hex(tuple(a[k] * (1 - t) + b[k] * t for k in range(3)))

def cg_ratio(fg, bg) -> float:
    la, lb = _hex_luminance(fg), _hex_luminance(bg)
    return (max(la, lb) + .05) / (min(la, lb) + .05)

def cg_fit(fg, bgs, target=4.5):
    """fg를 bgs 모두에서 target 이상이 될 때까지 진하게(밝은 배경) 또는 밝게(어두운 배경) 조정"""
    avg = sum(_hex_luminance(b) for b in bgs) / len(bgs)
    toward = "#000000" if avg > .3 else "#FFFFFF"
    c = fg
    for k in range(21):
        if min(cg_ratio(c, b) for b in bgs) >= target:
            return c, k > 0
        c = _cg_mix(fg, toward, (k + 1) * .05)
    return toward, True

def mm_safe_tokens(theme: str, brand: str = ""):
    """(CSS 변수 문자열, 보고서 목록[(역할, 보정 전 대비, 보정 후 대비, 보정 여부)])"""
    tk = dict(MM_THEMES[theme]["tk"])
    if brand and re.fullmatch(r"#[0-9A-Fa-f]{6}", brand):
        tk["acc"] = brand
        tk["acc2"] = _feat_mix(brand, .78, "#000000") if _hex_luminance(brand) > .35 else brand
        tk["glow"] = brand
    light = ["#FFFFFF", tk["tint"]]
    dark = [tk["dk"], tk["dk2"]]
    hero = [tk["k1"], tk["k2"]]
    rep, out = [], {}
    def fit(name, role, fg, bgs, target=4.5):
        new, ch = cg_fit(fg, bgs, target)
        rep.append((role, round(min(cg_ratio(fg, b) for b in bgs), 2), round(min(cg_ratio(new, b) for b in bgs), 2), ch))
        out[name] = new
    fit("acc-l", "밝은 섹션의 포인트 색 글자 (라벨·강조어·번호)", tk["acc"], light)
    fit("acc-d", "어두운 섹션의 포인트 색 글자", tk["acc"], dark)
    fit("acc-h", "히어로의 포인트 색 글자", tk["acc"], hero)
    fit("acc2", "버튼·배지 배경 위 흰 글자 · 밝은 배경의 진한 포인트 글자", tk["acc2"], ["#FFFFFF", tk["tint"]])
    fit("hl-d", "어두운 섹션의 노란 강조 글자", tk["hl"], dark)
    fit("ink0", "밝은 섹션 제목 글자", tk["ink"], light)
    fit("sub0", "밝은 섹션 본문·설명 글자", tk["sub"], light)
    fit("hon", "히어로 기본 글자", tk["hon"], hero, 3.0)
    a = .66                                               # 어두운 섹션 설명 글자(반투명 흰색)
    while a < 1 and min(cg_ratio(_cg_mix(d, "#FFFFFF", a), d) for d in dark) < 4.5:
        a += .04
    rep.append(("어두운 섹션 본문·설명 글자", round(min(cg_ratio(_cg_mix(d, "#FFFFFF", .66), d) for d in dark), 2),
                round(min(cg_ratio(_cg_mix(d, "#FFFFFF", min(a, 1)), d) for d in dark), 2), a > .66))
    out["subd"] = f"rgba(255,255,255,{min(a, 1):.2f})"
    css = "#dm-promo-wrap{" + ";".join(f"--{k}:{v}" for k, v in out.items()) + "}"
    return css, rep

MM_CSS_CG = r"""
/* [v26] 배경별 안전 글자색 — 섹션이 놓인 배경에 맞는 색으로 자동 전환 */
.mm-lt,.mm-tint,.tone-light .mm-sec,.tone-tint .mm-sec,.mm-kvk-bot{--acc:var(--acc-l);--hl-t:var(--acc2)}
.mm-dk,.mm-dk2,.mm-ev,.tone-dark .mm-sec{--acc:var(--acc-d);--hl-t:var(--hl-d);--sub:var(--subd)}
.mm-hero{--acc:var(--acc-h);--hl-t:var(--hl)}
.tone-light .mm-sec,.tone-tint .mm-sec{--ink:var(--ink0);--sub:var(--sub0)}
/* 섹션 톤과 상관없이 배경이 고정된 카드는 카드 배경 기준으로 */
.mm-vp,.mm-ck,.mm-box,.mm-faq,.mm-letter,.mm-cr,.mm-bk,.mm-cb,.mm-chips span,.mm-tags span,.mm-inc li,.mm-qa .mm-bub,.mf-s,.mv-l,.mc-q span,.mrm-it,.mt-c,.mli li,.mr-row,.mlf-b,.mz-row
 {--ink:var(--ink0);--sub:var(--sub0);--acc:var(--acc-l);color:var(--ink0)}
.mm-ans,.mm-rv,.mm-band,.mm-pbar,.mf-main,.mv-r,.mc-a span
 {--ink:#fff;--sub:var(--subd);--acc:var(--acc-d);--hl-t:var(--hl-d);color:#fff}
.mm-pro-c,.mm-box-q,.mm-band p{color:var(--hl-t)!important}
.tone-light .mm-sec mark,.tone-tint .mm-sec mark{color:inherit!important;box-shadow:inset 0 -.42em 0 color-mix(in srgb,var(--hl) 75%,transparent)!important}
.tone-dark .mm-sec mark{box-shadow:none!important;color:var(--hl-d)!important}
.mm-btn.fill,.mm-buy,.mm-tag,.mm-cb-t,.mm-ck i,.mm-float small{background:var(--acc2)!important;color:#fff!important}
.mm-mq{background:var(--acc2)}
/* [v26] 레이아웃 변형 */
.mz{max-width:1000px;margin:0 auto;display:grid;gap:14px}
.mz-row{display:grid;grid-template-columns:260px 1fr;gap:40px;align-items:center;text-align:left;padding:34px 40px;border-radius:22px;background:var(--tint)}
.mz-row.r{grid-template-columns:1fr 260px;background:#fff;border:1px solid #E6E8EE}.mz-row.r .mz-n{order:2;text-align:right}
.mz-n span{display:block;font-family:'Montserrat',sans-serif;font-weight:900;font-size:56px;line-height:1;color:transparent;-webkit-text-stroke:1.5px var(--acc)}
.mz-n b{display:block;font-size:30px;font-weight:900;letter-spacing:-.04em;margin-top:8px;color:var(--acc)}
.mz-t h4{font-size:22px;font-weight:800;letter-spacing:-.035em;margin:0 0 8px}.mz-t p{margin:0;font-size:16px;line-height:1.75;color:var(--sub)}
.ms{display:grid;grid-template-columns:.85fr 1.15fr;gap:70px;text-align:left!important;align-items:start}
.ms-l{position:sticky;top:90px}.ms-l .mm-h{font-size:clamp(28px,3.4vw,44px)}
.ms-r{list-style:none;margin:0;padding:0;display:grid;gap:0}
.ms-r li{display:grid;grid-template-columns:64px 1fr;gap:18px;padding:28px 0;border-top:1px solid rgba(255,255,255,.14)}.ms-r li:last-child{border-bottom:1px solid rgba(255,255,255,.14)}
.ms-no{font-family:'Montserrat',sans-serif;font-weight:800;font-size:22px;color:var(--acc)}
.ms-kw{display:inline-block;font-style:normal;font-size:13px;font-weight:800;color:#111;background:var(--hl);border-radius:6px;padding:3px 10px;margin-bottom:10px}
.ms-r h4{font-size:21px;font-weight:800;letter-spacing:-.03em;margin:0 0 8px}.ms-r p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.75}
.mr{max-width:1000px;margin:0 auto}
.mr-row{display:grid;grid-template-columns:120px 1fr auto;gap:30px;align-items:center;text-align:left;background:#fff;border-radius:18px;padding:30px 36px;margin-bottom:12px}
.mr-n{font-family:'Montserrat',sans-serif;font-weight:900;font-size:58px;line-height:1;color:var(--acc)}
.mr-t h4{font-size:22px;font-weight:800;letter-spacing:-.035em;margin:0 0 6px}.mr-t p{margin:0;font-size:15.5px;line-height:1.7;color:var(--sub)}
.mr-tag{font-size:13px;font-weight:700;color:var(--sub0);border:1px solid #DADDE4;border-radius:99px;padding:6px 14px;white-space:nowrap}
.mf{display:grid;grid-template-columns:1.1fr 1fr;gap:16px;text-align:left}
.mf-main{position:relative;background:var(--dk);border-radius:24px;padding:46px 42px;display:flex;flex-direction:column;justify-content:flex-end;min-height:380px;overflow:hidden}
.mf-main:before{content:"";position:absolute;right:-60px;top:-60px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--glow) 60%,transparent),transparent 70%)}
.mf-main small{position:relative;color:var(--hl-t);font-weight:800;font-size:14px}.mf-no{position:relative;font-family:'Montserrat',sans-serif;font-weight:900;font-size:72px;line-height:1;color:var(--acc);margin:6px 0 10px}
.mf-main h3{position:relative;font-size:30px;font-weight:900;letter-spacing:-.04em;margin:0 0 12px;color:#fff}.mf-main p{position:relative;margin:0;color:var(--subd);font-size:16px;line-height:1.75}
.mf-side{display:grid;gap:16px}
.mf-s{display:grid;grid-template-columns:56px 1fr;gap:14px;background:var(--tint);border-radius:20px;padding:28px 26px;align-items:start}
.mf-s span{font-family:'Montserrat',sans-serif;font-weight:800;font-size:22px;color:var(--acc)}.mf-s h4{font-size:19px;font-weight:800;margin:0 0 6px;letter-spacing:-.03em}.mf-s p{margin:0;font-size:15px;line-height:1.7;color:var(--sub)}
.mv{display:grid;grid-template-columns:1fr auto 1fr;gap:20px;align-items:stretch;text-align:left;max-width:1060px;margin:0 auto}
.mv-l,.mv-r{border-radius:24px;padding:36px 34px}.mv-l{background:#F1F2F5}.mv-r{background:var(--dk)}
.mv-h{font-weight:900;font-size:20px;letter-spacing:-.03em;margin:0 0 18px}.mv-l .mv-h{color:#4B5563}
.mv ul{list-style:none;margin:0;padding:0;display:grid;gap:14px}.mv li{display:flex;gap:12px;font-size:16.5px;line-height:1.6;font-weight:600}
.mv li i{flex:0 0 26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:13px;font-weight:900}
.mv-l li i{background:#D7DAE1;color:#374151}.mv-r li i{background:var(--acc2);color:#fff}
.mv-r li b{display:block;color:var(--hl-d);font-size:13.5px;margin-bottom:2px}
.mv-ar{align-self:center;font-style:normal;font-size:30px;color:var(--acc);font-weight:300}
.mc{max-width:760px;margin:0 auto;display:grid;gap:14px}
.mc-q{display:flex;justify-content:flex-start}.mc-a{display:flex;justify-content:flex-end}
.mc-q span,.mc-a span{max-width:78%;text-align:left;padding:18px 24px;border-radius:22px;font-size:16.5px;line-height:1.6}
.mc-q span{background:#fff;border-bottom-left-radius:6px;box-shadow:0 6px 18px rgba(16,24,48,.06);font-weight:600}
.mc-a span{background:var(--dk);border-bottom-right-radius:6px}.mc-a b{display:block;color:var(--hl-d);font-size:13px;margin-bottom:4px}
.mp{display:grid;grid-template-columns:1fr 40px 1fr 40px 1fr;align-items:start;text-align:left;gap:0}
.mp.n2{grid-template-columns:1fr 40px 1fr}.mp.n4{grid-template-columns:1fr 30px 1fr 30px 1fr 30px 1fr}.mp.n5{grid-template-columns:repeat(4,1fr 24px) 1fr}
.mp-n{display:block;font-family:'Montserrat',sans-serif;font-weight:900;font-size:64px;line-height:1;color:var(--acc);margin-bottom:16px}
.mp-s h4{font-size:24px;font-weight:900;letter-spacing:-.04em;margin:0 0 10px}.mp-s p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.75}
.mp-ar{display:block;height:2px;margin-top:34px;background:linear-gradient(90deg,var(--acc),transparent);position:relative}
.mp-ar:after{content:"";position:absolute;right:0;top:-4px;border:5px solid transparent;border-left:7px solid var(--acc)}
.mt{position:relative;max-width:900px;margin:0 auto;text-align:left}
.mt:before{content:"";position:absolute;left:50%;top:0;bottom:0;width:2px;background:linear-gradient(var(--acc),color-mix(in srgb,var(--acc) 20%,transparent));transform:translateX(-1px)}
.mt-i{position:relative;display:flex;justify-content:flex-start;padding:0 0 34px;width:50%;padding-right:48px}
.mt-i.r{margin-left:50%;padding-right:0;padding-left:48px}
.mt-dot{position:absolute;right:-17px;top:4px;width:34px;height:34px;border-radius:50%;background:var(--acc2);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:14px;z-index:1}
.mt-i.r .mt-dot{right:auto;left:-17px}
.mt-c{background:#fff;border:1px solid #E6E8EE;border-radius:18px;padding:22px 26px;width:100%}
.mt-c small{color:var(--acc);font-weight:800;font-size:12.5px;letter-spacing:.08em}.mt-c h4{font-size:20px;font-weight:800;margin:6px 0 6px;letter-spacing:-.03em}.mt-c p{margin:0;font-size:15px;line-height:1.7;color:var(--sub)}
.mt.left:before{left:17px}.mt.left .mt-i{width:100%;padding:0 0 26px 60px;margin:0}.mt.left .mt-dot{left:0;right:auto}
.mt.left .mt-c small{display:block;margin-bottom:10px}
.mrm{position:relative;display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:18px;text-align:left}
.mrm.n2{--n:2}.mrm.n3{--n:3}.mrm.n4{--n:4}.mrm.n1{--n:1}
.mrm:before{content:"";position:absolute;left:4%;right:4%;top:23px;height:3px;border-radius:3px;background:linear-gradient(90deg,var(--acc),var(--acc2))}
.mrm-node{position:relative;width:48px;height:48px;border-radius:50%;background:#fff;border:3px solid var(--acc2);display:flex;align-items:center;justify-content:center}
.mrm-node span{font-family:'Montserrat',sans-serif;font-weight:900;color:var(--acc2);font-size:15px}
.mrm-l{font-weight:900;font-size:20px;letter-spacing:-.03em;margin:16px 0 12px}
.mrm-it{background:#fff;border-radius:16px;padding:18px 20px;margin-bottom:10px}
.mrm-it b{display:block;font-size:17px;font-weight:800;margin:4px 0 2px}.mrm-it em{display:block;font-style:normal;font-size:14px;font-weight:600;color:var(--acc)}.mrm-it p{margin:6px 0 0;font-size:14px;line-height:1.65;color:var(--sub)}
.mpes{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;text-align:left}
.mpe{border-radius:22px;padding:30px 30px 28px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}
.mpe-av{display:inline-flex;width:44px;height:44px;border-radius:50%;align-items:center;justify-content:center;background:var(--acc2);font-family:'Montserrat',sans-serif;font-weight:900;color:#fff}
.mpe-q{font-size:19px;font-weight:800;line-height:1.5;letter-spacing:-.03em;margin:16px 0 10px}.mpe-a{margin:0;color:var(--sub);font-size:15.5px;line-height:1.7}
.mli{list-style:none;margin:0 auto;padding:0;max-width:820px;text-align:left}
.mli li{display:flex;gap:20px;align-items:flex-start;padding:24px 28px;border-radius:16px;margin-bottom:10px;background:var(--tint)}
.mli li i{flex:0 0 36px;height:36px;border-radius:10px;background:var(--acc2);color:#fff;font-style:normal;font-weight:900;display:flex;align-items:center;justify-content:center}
.mli b{display:block;font-size:19px;letter-spacing:-.03em}.mli span{display:block;margin-top:4px;color:var(--sub);font-size:15.5px;line-height:1.65}
.mq-big{max-width:880px;margin:0 auto 34px;padding:44px 50px;border-radius:26px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);text-align:left;position:relative}
.mq-big i{position:absolute;top:10px;left:26px;font-style:normal;font-family:'Playfair Display',serif;font-size:110px;line-height:1;color:var(--acc);opacity:.6}
.mq-big blockquote{position:relative;margin:0;font-size:clamp(19px,2vw,24px);font-weight:700;line-height:1.7;letter-spacing:-.03em}
.mq-big figcaption{margin-top:18px;color:var(--acc);font-size:14px;font-weight:700}
.mm-rvs.n1{grid-template-columns:1fr;max-width:600px;margin:0 auto}.mm-rvs.n2{grid-template-columns:1fr 1fr}.mm-rvs.n3{grid-template-columns:repeat(3,1fr)}
.mca{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 18px;text-align:left;scrollbar-width:thin}
.mca .mm-rv{flex:0 0 320px;scroll-snap-align:start}
.mca-hint{font-size:13px;color:var(--sub);margin:4px 0 0;text-align:right}
.mct{list-style:none;margin:30px 0 0;padding:0 0 0 6px;border-left:2px solid color-mix(in srgb,var(--acc) 50%,transparent);text-align:left}
.mct li{position:relative;padding:0 0 22px 26px;font-size:16.5px;line-height:1.6}
.mct-dot{position:absolute;left:-13px;top:4px;width:16px;height:16px;border-radius:50%;background:var(--acc);border:4px solid var(--dk)}
.mlf{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center;text-align:left}
.mlf-img{text-align:center}.mlf-main{width:78%;max-width:380px;transform:rotate(-3deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.25))}
.mlf-th{display:flex;justify-content:center;gap:12px;margin-top:22px}.mlf-th img{width:70px;filter:drop-shadow(0 8px 12px rgba(0,0,0,.18))}
.mlf-b{background:var(--tint);border-radius:18px;padding:22px 26px;margin-bottom:12px}.mlf-b b{display:block;font-size:19px;margin-bottom:8px}
.mlf-b ul{margin:0;padding-left:18px}.mlf-b li{font-size:15px;line-height:1.85;color:var(--sub)}
.mlf-s{list-style:none;margin:18px 0 0;padding:0}.mlf-s li{display:grid;grid-template-columns:48px 1fr;gap:12px;padding:14px 0;border-top:1px solid #E6E8EE}
.mlf-s span{font-family:'Montserrat',sans-serif;font-weight:800;color:var(--acc)}.mlf-s b{font-size:16.5px}.mlf-s p{margin:4px 0 0;font-size:14.5px;color:var(--sub);line-height:1.6}
.msg{display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:14px}.msg.n1{--n:1}.msg.n2{--n:2}.msg.n3{--n:3}.msg.n4{--n:4}
.msg-c{border-radius:22px;padding:40px 24px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}
.msg-c p{margin:0;font-family:'Montserrat',var(--sans);font-weight:900;font-size:clamp(40px,5vw,64px);line-height:1;color:var(--hl-t)}.msg-c p span{font-size:.45em;margin-left:4px}
.msg-c small{display:block;margin-top:14px;font-size:15px;color:var(--sub)}
.mm-big .ed-in{text-align:left!important;max-width:1000px}
.mm-big-l{font-weight:900;font-size:clamp(32px,4.6vw,62px);line-height:1.3;letter-spacing:-.05em;margin:0;padding-left:32px;border-left:8px solid var(--acc)}
.mm-big .mm-hs{margin:24px 0 0 40px}
.m2{display:grid;grid-template-columns:.9fr 1.1fr;gap:70px;text-align:left!important;align-items:start}
.m2-l .mm-h{font-size:clamp(28px,3.4vw,44px)}.m2-l .mm-qm{display:block;margin:0 0 8px}
.m2-r p{font-size:17px;line-height:1.9;color:var(--sub);margin:0 0 16px}.m2-lead{font-weight:800;color:var(--ink)!important;font-size:19px!important}
.m2-c{font-weight:900;color:var(--acc)!important;font-size:19px!important;margin-top:26px!important}
@media(max-width:900px){
 .mz-row,.mz-row.r{grid-template-columns:1fr;gap:14px;padding:28px 24px}.mz-row.r .mz-n{order:0;text-align:left}
 .ms,.m2{grid-template-columns:1fr;gap:30px}.ms-l{position:static}
 .mr-row{grid-template-columns:60px 1fr;padding:24px 20px;gap:16px}.mr-n{font-size:40px}.mr-tag{display:none}
 .mf{grid-template-columns:1fr}.mf-main{min-height:300px;padding:34px 28px}
 .mv{grid-template-columns:1fr}.mv-ar{transform:rotate(90deg);text-align:center}
 .mc-q span,.mc-a span{max-width:90%}
 .mp,.mp.n2,.mp.n4,.mp.n5{grid-template-columns:1fr;gap:26px}.mp-ar{display:none}.mp-n{font-size:48px}
 .mt:before{left:17px}.mt-i,.mt-i.r{width:100%;margin:0;padding:0 0 24px 60px}.mt-dot,.mt-i.r .mt-dot{left:0;right:auto}
 .mrm{grid-template-columns:1fr}.mrm:before{display:none}
 .mpes{grid-template-columns:1fr}.mlf{grid-template-columns:1fr;gap:30px}
 .msg{grid-template-columns:1fr 1fr}.mm-rvs.n2,.mm-rvs.n3{grid-template-columns:1fr}
 .mm-big-l{padding-left:20px;border-left-width:6px}.mm-big .mm-hs{margin-left:26px}
}
"""

_mm_css_v25 = mm_css

def mm_css(theme: str, brand: str = "") -> str:
    return _mm_css_v25(theme, brand) + mm_safe_tokens(theme, brand)[0] + MM_CSS_CG

# ── 브라우저에서 실제 글자마다 놓인 배경을 계산해 대비를 다시 확인 · 보정하는 스크립트 ──
#   (반투명·상속·투명 배경까지 합성해서 계산 / 이미지 위 글자는 그림자로 보강)
MM_GUARD_JS = r"""<script>(function(){var w=document.getElementById('dm-promo-wrap');if(!w||w.getAttribute('data-cg')==='off')return;
function P(c){c=c||'';var m=/color\(srgb\s+([\d.e-]+)\s+([\d.e-]+)\s+([\d.e-]+)(?:\s*\/\s*([\d.]+))?\)/.exec(c);if(m)return [m[1]*255,m[2]*255,m[3]*255,m[4]!==undefined?parseFloat(m[4]):1];m=/rgba?\(([^)]+)\)/.exec(c);if(!m)return null;var p=m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat);if(p.length<3)return null;return [p[0],p[1],p[2],p.length>3?p[3]:1]}
function L(c){var a=[c[0],c[1],c[2]].map(function(v){v/=255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]}
function O(f,b){var a=f[3];return [f[0]*a+b[0]*(1-a),f[1]*a+b[1]*(1-a),f[2]*a+b[2]*(1-a),1]}
function R(a,b){var x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)}
function G(bi,el,e){var out=[];bi.split(/,\s*(?=(?:linear|radial|conic|repeating-\w+)-gradient\()/).forEach(function(g){var cols=[],re=/(color\(srgb[^)]*\)|rgba?\([^)]*\))\s*([\d.]+%)?/g,m;while((m=re.exec(g)))cols.push([P(m[1]),m[2]?parseFloat(m[2])/100:null]);if(!cols.length)return;
 if(g.indexOf('linear-gradient(')===0){var hz=/linear-gradient\((90deg|270deg|to right|to left)/.test(g),er=e.getBoundingClientRect(),r=el.getBoundingClientRect();
  var f=hz?((r.left+r.width/2-er.left)/Math.max(er.width,1)):((r.top+r.height/2-er.top)/Math.max(er.height,1));if(/270deg|to left/.test(g))f=1-f;f=Math.max(0,Math.min(1,f));
  cols.forEach(function(c,i){if(c[1]===null)c[1]=cols.length>1?i/(cols.length-1):0});var a=cols[0],b=cols[cols.length-1];
  for(var i=0;i<cols.length-1;i++){if(f>=cols[i][1]&&f<=cols[i+1][1]){a=cols[i];b=cols[i+1];break}}if(!a[0]||!b[0])return;
  var t=(b[1]-a[1])?(f-a[1])/(b[1]-a[1]):0,c=[0,1,2,3].map(function(k){return a[0][k]*(1-t)+b[0][k]*t});if(c[3]>.35)out.push(c)}
 else cols.forEach(function(c){if(c[0]&&c[0][3]>.35)out.push(c[0])})});return out}
function BG(el,w){var lay=[],img=false,grads=[],e=el;while(e&&e.nodeType===1){var s=getComputedStyle(e),bi=s.backgroundImage;
 if(bi&&bi!=='none'){if(bi.indexOf('url(')>-1)img=true;else grads.push(G(bi,el,e))}
 var c=P(s.backgroundColor);if(c&&c[3]>0){lay.push(c);if(c[3]>=.99)break}
 if(e.classList&&e.classList.contains('mm-hero')&&e.querySelector('.mm-kvimg,.mm-kvx-img,.mm-kvi-img'))img=true;
 if(e===w)break;e=e.parentElement}
 var base=[255,255,255,1];for(var i=lay.length-1;i>=0;i--)base=O(lay[i],base);
 var cands=[base];grads.forEach(function(g){g.forEach(function(c){cands.push(O(c,base))})});if(cands.length>1)cands.shift();return {list:cands,img:img}}
function OP(el,w){var o=1,e=el;while(e&&e!==w.parentElement){if(!(e.classList&&e.classList.contains('ed-rv')))o*=parseFloat(getComputedStyle(e).opacity||1);e=e.parentElement}return o}
function TC(s){var fill=s.webkitTextFillColor||'';var c=P(fill&&fill!==s.color&&!/^rgba\(0, 0, 0, 0\)$/.test(fill)?fill:s.color);if(!c)return null;
 if(c[3]===0&&(s.webkitBackgroundClip==='text'||s.backgroundClip==='text'))return 'grad';if(c[3]===0&&parseFloat(s.webkitTextStrokeWidth)>0)c=P(s.webkitTextStrokeColor)||c;return c}
function TEXTS(w){var r=[];w.querySelectorAll('*').forEach(function(el){if(el.closest('svg,script,style,.mm-mq,[aria-hidden=true],#dm-cg-badge'))return;var own=false;for(var t=el.firstChild;t;t=t.nextSibling){if(t.nodeType===3&&t.nodeValue.trim()){own=true;break}}
 if(!own||!el.getClientRects().length)return;var s=getComputedStyle(el);if(s.visibility==='hidden')return;r.push(el)});return r}
function CHECK(el,w){var s=getComputedStyle(el),c=TC(s);if(!c||c==='grad')return null;var b=BG(el,w),fs=parseFloat(s.fontSize),big=fs>=24||(fs>=18.6&&parseInt(s.fontWeight)>=700),need=big?3:4.5;
 var a=c[3]*OP(el,w),worst=99;b.list.forEach(function(bg){worst=Math.min(worst,R(O([c[0],c[1],c[2],a],bg),bg))});return {r:worst,need:need,img:b.img,bgs:b.list,shadow:s.textShadow}}

var fixed=[],checked=0,imgN=0;
function run(){fixed=[];checked=0;imgN=0;TEXTS(w).forEach(function(el){var r=CHECK(el,w);if(!r)return;checked++;
 if(r.img){imgN++;if(!r.shadow||r.shadow==='none')el.style.setProperty('text-shadow','0 2px 14px rgba(0,0,0,.55)','important');return}
 if(r.r>=r.need)return;var avg=r.bgs.reduce(function(t,bg){return t+L(bg)},0)/r.bgs.length,nc=avg>.4?'#111827':'#FFFFFF';
 el.style.setProperty('color',nc,'important');el.style.setProperty('-webkit-text-fill-color',nc,'important');if(OP(el,w)<.95)el.style.setProperty('opacity','1','important');
 fixed.push({el:el,before:r.r.toFixed(2),need:r.need})});
 window.__dmContrast={checked:checked,fixed:fixed.map(function(f){return {text:f.el.textContent.trim().slice(0,30),before:f.before,need:f.need}}),onImage:imgN};
 var bd=document.getElementById('dm-cg-badge');if(bd){bd.textContent=fixed.length?('가독성 자동 보정 '+fixed.length+'곳 · 검사 '+checked+'개'):('가독성 검사 통과 · 글자 '+checked+'개');bd.style.background=fixed.length?'#B45309':'#15803D'}}
setTimeout(run,700);window.addEventListener('load',function(){setTimeout(run,300)});
var bd=document.getElementById('dm-cg-badge');if(bd)bd.addEventListener('click',function(){fixed.forEach(function(f){f.el.style.outline=f.el.style.outline?'':'2px dashed #F59E0B'})});
})();</script>"""
MM_GUARD_BADGE = ('<div id="dm-cg-badge" title="눌러서 보정된 글자 표시" style="position:fixed;left:12px;bottom:12px;z-index:9999;'
                  'font:600 12px Pretendard,sans-serif;color:#fff;background:#374151;padding:7px 12px;border-radius:99px;cursor:pointer;'
                  'box-shadow:0 4px 14px rgba(0,0,0,.2)">가독성 검사 중…</div>')

ED_HERO_VARIANTS.update(MM_HERO_LABELS)
for _k, _t in MM_THEMES.items():
    _tk = _t["tk"]
    ED_PACKS[_k] = {"name": "MM · " + _t["name"], "dark": _tk["dk"], "alt": _tk["tint"], "accent": _tk["acc"], "accent2": _tk["acc2"],
                    "en": _tk["en"], "wm": "white", "head": "sans"}
# [v23] 테마 선택 목록: 마이맥 런칭형(◆) → NX(★) → 예전 테마 순
ED_THEMES = {**{_k: {"name": "◆ " + _t["name"], "pack": _k, "tone": "mm", "heroes": list(_t["heroes"])} for _k, _t in MM_THEMES.items()},
             **{_k: _v for _k, _v in ED_THEMES.items() if _k in NX_THEMES}, **{_k: _v for _k, _v in ED_THEMES.items() if _k not in NX_THEMES}}

ED_WRAP_ID = "dm-promo-wrap"
_ED_RENDER_ERRORS = []

def _ed_scope_css(css: str, scope: str = "#" + ED_WRAP_ID) -> str:
    """[v15] 모든 선택자 앞에 #dm-promo-wrap — 사이트 GNB·푸터에 영향 없게.
    :root/html/body → 래퍼 자신, * → 래퍼 안쪽 전체. @media 안쪽도 처리, @keyframes는 그대로."""
    out, i, n = [], 0, len(css)
    def _pref(sel):
        parts = []
        for one in sel.split(","):
            t = one.strip()
            if not t:
                continue
            if t in (":root", "html", "body"):
                parts.append(scope)
            elif t == "*":
                parts += [scope, f"{scope} *"]
            elif t.startswith(scope):
                parts.append(t)
            else:
                parts.append(f"{scope} {t}")
        return ",".join(parts)
    def _block(txt):
        res, k = [], 0
        while k < len(txt):
            ob = txt.find("{", k)
            if ob == -1:
                res.append(txt[k:]); break
            head = txt[k:ob].strip()
            depth, m = 1, ob + 1
            while m < len(txt) and depth:
                depth += {"{": 1, "}": -1}.get(txt[m], 0); m += 1
            body = txt[ob + 1:m - 1]
            if head.startswith("@media") or head.startswith("@supports"):
                res.append(f"{head}{{{_block(body)}}}")
            elif head.startswith("@"):
                res.append(f"{head}{{{body}}}")
            else:
                res.append(f"{_pref(head)}{{{body}}}")
            k = m
        return "".join(res)
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = css.replace("html{scroll-behavior:smooth}", "")
    return _block(css)

def _ed_img_dims(uri: str):
    try:
        from PIL import Image
        import io
        m = re.match(r"data:image/\w+;base64,(.+)", uri, re.S)
        im = Image.open(io.BytesIO(base64.b64decode(m.group(1))))
        return im.width, im.height
    except Exception:
        return 1000, 560

ED_IMG_NAMES = {"hero_bg": "히어로 배경", "key_visual": "키 비주얼", "texture": "섹션 텍스처"}

def _ed_img_registry(x: dict) -> list:
    """(data URI, 파일명, 설명) 목록"""
    reg = []
    if x.get("photo"):
        reg.append((x["photo"], "instructor", "강사 사진(누끼)"))
    for k, u in enumerate(x.get("books") or []):
        reg.append((u, f"book_{k + 1}", f"교재·키비주얼 {k + 1}"))
    for slot, u in (x.get("imgs") or {}).items():
        if u:
            reg.append((u, slot, ED_IMG_NAMES.get(slot, slot)))
    return reg

def _ed_swap_images(html: str, x: dict, mode: str) -> str:
    """mode: embed(그대로) / path(images/파일) / placeholder(placehold.co + 주석)"""
    if mode == "embed":
        return html
    notes = []
    for uri, name, desc in _ed_img_registry(x):
        if not uri or uri not in html:
            continue
        w, h = _ed_img_dims(uri)
        ext = "png" if uri.startswith("data:image/png") else "jpg"
        if mode == "path":
            url = f"images/{name}.{ext}"
        else:
            url = f"https://placehold.co/{w}x{h}/16181c/FFFFFF?text={desc.replace(' ', '+')}+({w}x{h})"
        # <img> 바로 앞에 교체 안내 주석
        html = re.sub(r'(<img\b[^>]*?src=")' + re.escape(uri) + '"',
                      lambda m: f'<!-- [이미지 교체 영역] {desc} · 권장 사이즈: {w}x{h}px · {name}.{ext} -->' + m.group(1) + url + '"', html)
        html = html.replace(uri, url)      # CSS 배경(url(...)) 등 나머지
        notes.append(f"  - {name}.{ext} : {desc} · 권장 {w}x{h}px")
    if notes:
        head = "<!-- [이미지 교체 목록]\n" + "\n".join(notes) + "\n  ※ 실제 이미지 경로(CDN 주소)로 바꿔 넣으세요. 강사 사진은 실제 촬영본만 사용 -->\n"
        html = re.sub(r'<div id="' + ED_WRAP_ID + r'"', lambda m_: head + m_.group(0), html, count=1)
    return html

def _ed_font_links(pk: dict) -> str:
    pk = dict(pk); pk.setdefault("head", "sans")
    fam = ED_EN_FONTS.get(pk.get("en"), "Playfair+Display:wght@500;600;700")
    serif = "&family=Noto+Serif+KR:wght@500;600;700" if pk.get("head") == "serif" else ""
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="https://fonts.googleapis.com/css2?family={fam}{serif}&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'
            + (f'<link href="https://fonts.googleapis.com/css2?{NX_FONT_FAMS}&display=swap" rel="stylesheet">' if pk.get("nx") else "")
            + (f'<link href="https://fonts.googleapis.com/css2?{MM_FONT_FAMS}&display=swap" rel="stylesheet">' if pk.get("mm") else ""))

def _ed_block_ctx(b: dict, x: dict):
    """[v24] 섹션별 이미지 지정(_img) → 그 섹션에서만 쓰는 이미지로 바꿔 넣기. (x, 섹션 아래 이미지 띠) 반환"""
    a = (x.get("assets") or {}).get(b.get("_img") or "")
    if not a or not a.get("data"):
        return x, ""
    if b.get("type") in ("gift", "prizes", "showcase", "versions", "innov", "book_panels"):
        return x, ""
    kind = a.get("kind")
    if kind == "person":
        return dict(x, photo=a["data"]), ""
    if kind in ("book", "book_detail"):
        return dict(x, books=[a["data"]] + [s for s in (x.get("books") or []) if s != a["data"]]), ""
    if kind == "bg":
        return dict(x, imgs=dict(x.get("imgs") or {}, hero_bg=a["data"])), ""
    if b.get("type") == "hero":
        return dict(x, imgs=dict(x.get("imgs") or {}, hero_bg=a["data"])), ""
    return x, (f'<figure class="mm-secimg ed-secimg" style="max-width:1100px;margin:0 auto;padding:0 24px 80px">'
               f'<img src="{a["data"]}" alt="" style="display:block;width:100%;border-radius:20px;max-height:620px;object-fit:cover"></figure>')

def _ed_block_cls(b: dict) -> str:
    s_ = b.get("_style") or {}
    out = []
    if s_.get("tone") in ("light", "tint", "dark"):
        out.append("tone-" + s_["tone"])
    if s_.get("size") in ("s", "l"):
        out.append("sz-" + s_["size"])
    if s_.get("align") == "left":
        out.append("al-left")
    return " ".join(out)

def _ed_apply_kw(b: dict) -> dict:
    """[v24] 강조 키워드(_kw) → 제목 칸에서 처음 나오는 곳을 [[ ]]로 감싸 포인트 컬러"""
    kws = [k.strip() for k in str(b.get("_kw") or "").split(",") if k.strip()]
    if not kws:
        return b
    b = dict(b)
    for f in ("title", "title_ko", "line", "slogan", "closing", "kicker"):
        v = b.get(f)
        if isinstance(v, str):
            for kw in kws:
                if kw in v and f"[[{kw}" not in v:
                    v = v.replace(kw, f"[[{kw}]]", 1)
            b[f] = v
    return b

def ed_build_html(plan: dict, x: dict, export: bool = False, img_mode: str = "embed", fragment: bool = False) -> str:
    """미리보기·내보내기 공통.
    img_mode: embed(이미지 내장) / path(images/ 경로, 전달 패키지용) / placeholder(자리표시 + 교체 주석)
    fragment: True면 <html>·<head>·<body> 없이 CMS 본문에 붙여넣는 코드만"""
    th = ED_THEMES.get(plan.get("theme"))
    if th and not plan.get("pack"):
        plan["pack"] = th["pack"]
    pk = dict(ED_PACKS.get(plan.get("pack"), ED_PACKS["noir_navy"]))
    _theme_on = bool(th) and plan.get("pack") == th["pack"]
    pk["nx"] = plan.get("pack") in NX_THEMES
    pk["mm"] = plan.get("pack") in MM_THEMES
    if plan.get("head") in ("sans", "serif"):
        pk["head"] = plan["head"]
    blocks = plan.get("blocks") or []
    x = dict(x); x["motif"] = " ".join(str((plan.get("kit") or {}).get(k, "")) for k in ("motif", "concept_en"))
    x["concept_en"] = str((plan.get("kit") or {}).get("concept_en", "")); x["deco"] = plan.get("deco", False)
    x["sb"] = bool(plan.get("sb")) and not fragment
    _nx = plan.get("theme") in NX_THEMES and plan.get("pack") == plan.get("theme")
    x["nx_theme"] = plan.get("theme") if _nx else None
    _mm = plan.get("theme") in MM_THEMES and plan.get("pack") == plan.get("theme")
    x["mm_theme"] = plan.get("theme") if _mm else None
    _MM_CTX["label"] = strip_hanja(str(x.get("label") or "")) if _mm else ""
    _sk = sk_norm(plan.get("skin")) if (_mm and "sk_norm" in globals()) else None
    _MM_CTX["skin"] = _sk or {}
    _MM_CTX["pill"] = str((plan.get("kit") or {}).get("pill") or "").strip() if (_sk and _sk.get("pill")) else ""
    _MM_CTX["pill_n"] = 0
    _MM_CTX["lgt"] = _MM_CTX["label"] if (_sk and _sk.get("lgt")) else ""
    _kw = []
    for _b in blocks:
        if _b.get("type") == "points" and not _b.get("hidden"):
            _kw += [str(p.get("keyword", "")).strip("「」") for p in (_b.get("points") or []) if isinstance(p, dict)]
        if _b.get("type") == "flow" and not _b.get("hidden"):
            _kw += [str(s_.get("label", "")) for s_ in (_b.get("steps") or []) if isinstance(s_, dict)]
    _kw += [str(k).strip("「」") for k in ((plan.get("kit") or {}).get("keywords") or [])]
    x["kw"] = list(dict.fromkeys([k for k in _kw if k]))
    _ok_video = bool(re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", x.get("video") or ""))
    _ok_pass = bool((x.get("pass") or {}).get("name") or (x.get("pass") or {}).get("price"))
    def _show(b):
        if b.get("hidden"):
            return False
        t = b.get("type")
        if t == "video":
            return _ok_video or x["sb"]
        if t == "pass_box":
            return _ok_pass or x["sb"]
        if t in ED_DATA_BLOCKS:
            return True
        return t == "hero" or not _ed_is_empty(b)
    # [v17] 입력 데이터 (원문 그대로)
    g_ = st.session_state.get
    x.setdefault("inst", g_("ed_inst") or ""); x.setdefault("subject", g_("ed_subject") or ""); x.setdefault("target", g_("ed_target") or "")
    x.setdefault("open_date", g_("ed_open_date") or "")
    x.setdefault("faq", [tuple((t.split("|", 1) + [""])[:2]) for t in str(g_("ed_faq") or "").splitlines() if "|" in t])
    x["faq"] = [(q.strip(), a.strip()) for q, a in x["faq"] if q.strip() and a.strip()]
    x.setdefault("career", [t.strip() for t in str(g_("ed_career") or "").splitlines() if t.strip()])
    x.setdefault("stats", [([c.strip() for c in t.split("|")] + ["", "", ""])[:3] for t in str(g_("ed_stats") or "").splitlines() if t.strip()])
    x.setdefault("reviews", [(lambda c: (c[0], c[1], c[2]) if len(c) >= 3 else ("", "", c[-1]))([c.strip() for c in t.split("|")])
                             for t in str(g_("ed_reviews") or "").splitlines() if t.strip()])
    if "v27_inputs" in globals():
        v27_inputs(x)
    # 챕터 번호를 실제 순서대로 다시 매김 (Chapter 00/02/02… 뒤죽박죽 방지)
    _blocks2, _ch = [], 0
    for b in blocks:
        if _show(b) and str(b.get("chapter") or "").strip():
            _ch += 1
            b = dict(b)
            rest = re.sub(r"^\s*chapter\s*\d+\s*[.:·-]?\s*", "", str(b["chapter"]), flags=re.I)
            b["chapter"] = f"Chapter {_ch:02d}. {rest}".strip()
        _blocks2.append(b)
    blocks = _blocks2
    global _ED_RENDER_ERRORS
    _ED_RENDER_ERRORS = []
    navs, seen = [], set()
    for i, b in enumerate(blocks):
        lab = str(b.get("nav") or "").strip()
        if lab and b.get("type") != "hero" and _show(b) and lab not in seen:
            seen.add(lab); navs.append((f"ed-b{i}", lab))
    x["navs"] = navs
    x["anchors"] = {}
    for i, b in enumerate(blocks):
        if _show(b):
            x["anchors"].setdefault(b.get("type"), f"ed-b{i}")
    secs = []
    for i, b in enumerate(blocks):
        if not _show(b):
            continue
        fn = (NX_RENDERERS.get(b.get("type")) if _nx else MM_RENDERERS.get(b.get("type")) if _mm else None) or ED_RENDERERS.get(b.get("type"))
        if not fn:
            continue
        xb, _band = _ed_block_ctx(b, x)
        b = _ed_apply_kw(b)
        try:
            h = fn(b, xb)
        except Exception as e:
            _ED_RENDER_ERRORS.append((i, b.get("type"), str(e)))
            h = "" if export else f'<div style="padding:12px;color:#c00;font-size:12px">[{b.get("type")}] 렌더 오류: {_ehtml.escape(str(e))}</div>'
        if h and _mm and _sk:
            h = sk_decorate(h, b, sum(1 for z in secs if "ed-sec" in z) + 1, _sk, plan.get("kit") or {})
        if h:
            if x["sb"]:
                lab = ED_BLOCK_SPECS.get(b.get("type"), (b.get("type"),))[0].split(" (")[0].split(" —")[0]
                lay = ED_LAYOUT_BLOCKS.get(b.get("type"), "").split(" / ")
                lay_t = lay[["a", "b", "c"].index(b["layout"])] if b.get("layout") in ("a", "b", "c") and len(lay) > ["a", "b", "c"].index(b["layout"]) else \
                        (ED_HERO_VARIANTS.get(b.get("variant"), "") if b.get("type") == "hero" else "")
                _sbn = sum(1 for z in secs if 'class="ed-sbw' in z) + 1
                h = f'<div class="ed-sbtag">S{_sbn:02d} · {_ehtml.escape(lab)}{(" <em>/ " + _ehtml.escape(lay_t) + "</em>") if lay_t else ""}</div>' + h
                if _mm and "sb_note_html" in globals():
                    secs.append(f'<div id="ed-b{i}" class="ed-sbw sbx {_ed_block_cls(b)}"><div class="sbx-m">{h}{_band}</div>{sb_note_html(b, xb, plan, _sbn, _sk)}</div>')
                else:
                    secs.append(f'<div id="ed-b{i}" class="ed-sbw {_ed_block_cls(b)}">{h}{_band}</div>')
            else:
                secs.append(f'<div id="ed-b{i}" class="{_ed_block_cls(b)}">{h}{_band}</div>')
            if b.get("type") == "hero":
                if _nx:
                    secs.insert(len(secs) - 1, nx_nav(navs, x))     # 히어로 위에 떠 있는 글래스 내비
                elif _mm:
                    secs.append(mm_tabs(navs, x))                   # 히어로 아래 고정 탭 바 (실제 페이지형)
                else:
                    secs.append(ed_r_anchor_bar(navs))
    if x["sb"] and _mm and "sb_cover_html" in globals():
        secs.insert(0, sb_cover_html(plan, x, [b for b in blocks if _show(b) and (MM_RENDERERS.get(b.get("type")) or ED_RENDERERS.get(b.get("type")))], _sk))
    # 모바일 하단 고정 버튼 → 구매 박스로 이동 (페이지 안 이동이라 링크가 없어도 안전)
    _pi = next((f"ed-b{i}" for i, b in enumerate(blocks) if b.get("type") == "pass_box" and _show(b)), "")
    mcta = f'<div class="ed-mcta"><a href="#{_pi}" data-cta="mobile-bottom">수강 신청하기</a></div>' if _pi and _ok_pass else ""
    fx_on = plan.get("fx", True)
    theme_css = ED_THEME_CSS.get(plan.get("theme"), "").replace("{{", "{").replace("}}", "}") if _theme_on else ""
    theme_css += "" if (_theme_on and plan.get("theme") == "mono_editorial") else ".ed-pill{display:none}"
    theme_css += ".ed-eyebrow2{font-family:var(--en);font-size:13px;letter-spacing:.32em;text-transform:uppercase;color:var(--accent);margin:0 0 10px}"
    if _nx:
        theme_css += nx_css(plan["theme"])
    if _mm:
        theme_css += mm_css(plan["theme"], plan.get("brand", ""), plan.get("skin")) if "sk_norm" in globals() else mm_css(plan["theme"], plan.get("brand", ""))
        if x["sb"] and "SB_CSS" in globals():
            theme_css += SB_CSS
    if _mm and _sk:
        _tk = sk_tokens(_sk["key"], _sk["mode"])
        pk.update({"dark": _tk["dk"], "alt": _tk["tint"], "accent": _sk["key"], "accent2": _tk["acc2"]})
    css = _ed_scope_css(ed_css(pk) + theme_css) + f"#{ED_WRAP_ID}{{overflow-x:clip;scroll-behavior:smooth}}"
    fx_js = ("<script>(function(){var w=document.getElementById('" + ED_WRAP_ID + "');if(!w)return;"
             "var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;"
             "var pr=w.querySelector('.ed-prog i');function sp(){if(!pr)return;var r=w.getBoundingClientRect();var t=r.height-innerHeight;"
             "pr.style.width=Math.max(0,Math.min(100,(-r.top)/t*100))+'%'}addEventListener('scroll',sp,{passive:true});sp();"
             "w.addEventListener('click',function(e){var a=e.target.closest('[data-cta]');if(a){(window.dataLayer=window.dataLayer||[]).push({event:'promo_cta_click',cta:a.getAttribute('data-cta')})}});"
             + "w.querySelectorAll('.ed-rv-wrap').forEach(function(r){var t=r.querySelector('.ed-rv-track');"
               "r.querySelectorAll('.ed-rv-btn').forEach(function(b){b.addEventListener('click',function(){t.scrollBy({left:(b.classList.contains('next')?1:-1)*t.clientWidth*.8,behavior:'smooth'})})})});"
               "w.querySelectorAll('[data-spot]').forEach(function(h){h.addEventListener('pointermove',function(e){var r=h.getBoundingClientRect();"
               "h.style.setProperty('--mx',((e.clientX-r.left)/r.width*100)+'%');h.style.setProperty('--my',((e.clientY-r.top)/r.height*100)+'%')})});"
             + ("" if not fx_on else
                "if(rm||!('IntersectionObserver' in window))return;w.classList.add('fx-on');"
                "var els=w.querySelectorAll('.ed-sec .ed-in > *, .ed-tg-c, .ed-pcard, .ed-col, .ed-fl-s, .ed-st-c, .ed-qn-c');"
                "var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('on');io.unobserve(en.target)}})},{threshold:.12});"
                "els.forEach(function(el){el.classList.add('ed-rv');io.observe(el)});"
                "var co=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;var el=en.target,to=parseFloat(el.getAttribute('data-count'));"
                "co.unobserve(el);if(isNaN(to))return;var dec=(String(to).split('.')[1]||'').length,t0=null;function step(ts){t0=t0||ts;var p=Math.min(1,(ts-t0)/1400);"
                "el.textContent=(to*(1-Math.pow(1-p,3))).toFixed(dec).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');if(p<1)requestAnimationFrame(step)}requestAnimationFrame(step)})},{threshold:.5});"
                "w.querySelectorAll('[data-count]').forEach(function(el){co.observe(el)});")
             + "})();</script>")
    prog = '<div class="ed-prog"><i></i></div>'
    _auto_notice = "" if any(b.get("type") == "notice" for b in blocks) else ed_r_notice(x)
    _wcls = (["ph-box"] if str(x.get("photo") or "").startswith("data:image/jpeg") else []) + ([sk_wrap_cls(_sk)] if (_mm and _sk) else [])
    _phbox = f' class="{" ".join(_wcls)}"' if _wcls else ""
    _cg_on = _mm and plan.get("cg", True)
    _cgattr = "" if _cg_on else ' data-cg="off"'
    _badge = MM_GUARD_BADGE if (_cg_on and not export and not fragment) else ""
    inner = (f'<div id="{ED_WRAP_ID}"{_phbox}{_cgattr}>{prog}{"".join(secs)}{_auto_notice}{mcta}{mm_float(x) if _mm else ""}{_badge}</div>{fx_js}'
             + (MM_GUARD_JS if _cg_on else ""))
    if fragment:
        out = ("<!-- ▼ 대성마이맥 PR 페이지 본문 시작 — 이 블록 전체를 에디터의 HTML(소스) 모드에 붙여넣으세요 -->\n"
               + _ed_font_links(pk) + (sk_font_link(_sk) if _mm and "sk_font_link" in globals() else "") + f"\n<style>{css}</style>\n" + inner + "\n<!-- ▲ PR 페이지 본문 끝 -->")
    else:
        title = strip_hanja(str(x.get("label", "")))
        out = ('<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
               f'<title>{_ehtml.escape(title)}</title>{_ed_font_links(pk)}{sk_font_link(_sk) if _mm and "sk_font_link" in globals() else ""}<style>{css}</style>'
               '<style>body{margin:0}</style></head><body>' + inner + '</body></html>')
    return _ed_swap_images(out, x, img_mode)


# ── AI: 컨셉 키트 + 구성 ──────────────────────────────────
def _ed_inputs_text() -> str:
    g = st.session_state.get
    rows = [
        f"- 강사: {g('ed_inst') or '(미입력)'} / 과목: {g('ed_subject')} / 대상: {g('ed_target')}",
        f"- 강좌명(워드마크): {g('ed_label') or '(미입력)'} / 학년도: {g('target_year') or get_season().get('year')}",
        f"- 페이지 목적: {g('st_purpose') or '(미지정)'} / 핵심 컨셉: {g('ed_concept') or '(없음)'}",
        f"- 페이지 기획 의도: {g('ed_intent') or '(없음)'}",
        f"- 기획 메모·원고: {g('ed_memo') or '(없음)'}",
        f"- 강좌 라인업(강좌명 목록): {g('ed_courses') or '(없음)'}",
        f"- 교재 정보: {g('ed_books') or '(없음)'}",
        f"- 구매 상품: {g('ed_pass_name') or '(없음)'} / 구성: {(g('ed_pass_inc') or '').replace(chr(10), ', ') or '(없음)'}",
        f"- 혜택·이벤트: {g('ed_benefit') or '(없음)'}",
        f"- 강사 이력: {(g('ed_career') or '').replace(chr(10), ' / ') or '(없음 — 이력·경력은 쓰지 않는다)'}",
        f"- 숫자 실적: {(g('ed_stats') or '').replace(chr(10), ' / ') or '(없음 — 실적 숫자는 쓰지 않는다)'}",
        f"- 오픈일: {g('ed_open_date') or '(없음)'}",
        f"- 실제 수강후기: {'있음 (원문 그대로 카드로 표시 — 후기를 새로 쓰지 않는다)' if g('ed_reviews') else '(없음 — 후기를 지어내지 않는다)'}",
    ]
    return "\n".join(rows)

ED_EXAMPLE = json.dumps({'kit': {'concept_en': 'STEP', 'verb': '오르다', 'motif': '계단·디딤돌', 'keywords': ['어휘', '구문', '완독'], 'antithesis': '어려운 건 덜고, 쉬운 것부터 쌓고'}, 'blocks': [{'type': 'hero', 'variant': 'split_motif', 'kicker': '영어가 가장 막막한 과목이라면', 'sub': '수능 영어, 첫 계단부터 다시', 'wordmark': 'KEY STEP'}, {'type': 'prologue', 'nav': '프롤로그', 'script': 'Prologue', 'title': '첫 계단의 영어', 'sub': '6~8등급에게 필요한 건 더 높은 계단이 아닙니다', 'body': ['단어가 낯설고 문장이 끊겨 보이면, 수능 지문은 펼치는 순간부터 벽이 됩니다.', 'KEY STEP은 중학 영어 수준에서 출발해 어휘, 구문, 독해를 한 칸씩 쌓아 올리는 입문 강좌입니다.'], 'closing': '높이보다 순서. 한 계단씩 오릅니다.'}, {'type': 'points', 'nav': '기획 의도', 'title_en': 'KEY STEP', 'title_ko': '기획 의도', 'points': [{'label': 'Step Point 01', 'desc': '수능에 반복해서 나오는 기초 어휘부터 정리합니다.', 'line': '낯선 단어부터 줄여 가는', 'keyword': '어휘'}, {'label': 'Step Point 02', 'desc': '주어와 동사를 찾아 문장의 뼈대를 세웁니다.', 'line': '문장의 뼈대를 세우는', 'keyword': '구문'}, {'label': 'Step Point 03', 'desc': '짧은 지문부터 끝까지 읽어 내는 경험을 쌓습니다.', 'line': '지문을 끝까지 읽어 내는', 'keyword': '완독'}]}]}, ensure_ascii=False)

# 실제 대성마이맥 PR 페이지들에서 뽑은 '카피 기법' — 시안마다 3개를 무작위로 골라 지시 (문장은 새로 쓴다)
ED_COPY_TECHNIQUES = {
    "대구 슬로건": "두 구절을 대칭으로 맞춘 슬로건 (구조 예: '○○은 ~하게, △△는 ~하게'). 히어로 slogan에 사용",
    "쉼표 대구": "쉼표 하나로 두 구절에 무게를 싣는다 (구조 예: 'A의 시작이자, B의 서막.'). 히어로 slogan·클로징에 사용",
    "증명형": "주장 대신 근거를 앞세운다 (구조 예: '~는 주장하지 않습니다. ~로 보여드립니다.'). 근거가 입력 정보에 있을 때만",
    "속말 → 답": "학생이 속으로 하는 질문을 짧게, 그 아래 답을 굵게 (구조 예: '필요한 강좌가 너무 많은데?' → 한 줄 답). 특징·고민 섹션에 사용",
    "약속형 마무리": "담백한 다짐으로 끝낸다 (구조 예: '늘 그랬듯, 시작부터 끝까지'). 클로징에 사용",
    "영문 태그라인": "짧은 영문 한 줄로 분위기를 잡는다 (en_line). 영어는 장식, 뜻은 한글 문장이 전달",
    "짧은 단언": "6~12자 단언 한 줄 (구조 예: '한 권으로, 끝까지'). 클로징·띠 문구에 사용",
    "결론 먼저": "핵심을 맨 앞에서 선언하고 이유를 뒤에 붙인다 (구조 예: '결국은 ○○입니다')",
    "학생 질문": "학생이 실제로 하는 질문을 제목으로 (구조 예: '수업을 듣고 무엇이 달라졌을까요?')",
    "방향 대비": "흔한 방식과 이 강좌의 방식을 한 문장에서 대비 (구조 예: '남들처럼 ~ 말고, ~')",
    "시작 시점": "'오늘부터', '이번 겨울' 처럼 시작하는 때를 짚는다 (D-day 숫자 금지)",
    "장면 묘사": "시험장·자습실의 구체적 순간 하나를 그린다 (예: 시계를 보는 순간, 첫 문장에서 멈추는 펜)",
    "숫자 없는 대조": "전/후, 감/근거, 혼자/함께 같은 대조를 숫자 없이",
}

def _ed_pick_techniques() -> list:
    hist = st.session_state.get("_ed_tech_hist", [])
    pool = [k for k in ED_COPY_TECHNIQUES if k not in hist[-3:]] or list(ED_COPY_TECHNIQUES)
    pick = _erandom.sample(pool, min(3, len(pool)))
    st.session_state["_ed_tech_hist"] = (hist + pick)[-9:]
    st.session_state["_ed_cur_tech"] = pick
    return pick

def _ed_copy_history_text() -> str:
    h = st.session_state.get("_ed_copy_hist", [])
    return ("[이전 시안에서 이미 쓴 문구 — 같은 표현·같은 구조를 다시 쓰지 말 것]\n" + " / ".join(h[-24:])) if h else ""

def _ed_remember_copy(plan: dict):
    h = st.session_state.get("_ed_copy_hist", [])
    for b in plan.get("blocks") or []:
        for k in ("kicker", "slogan", "en_line", "title", "line", "closing", "sub"):
            v = b.get(k)
            if isinstance(v, str) and 4 <= len(v) <= 40 and b.get("type") in ("hero", "prologue", "statement", "manifesto", "closing", "quote"):
                h.append(v)
    st.session_state["_ed_copy_hist"] = h[-40:]

ED_TONES = {
    "담백 · 정확": "설명은 짧고 정확하게. 꾸밈보다 사실과 학습 방법이 먼저 보이게 쓴다.",
    "감각 · 트렌디": "짧은 명사형 제목과 리듬감 있는 끊어 쓰기. 영문 라벨을 적극적으로, 문장은 더 짧게. 단 유행어·과장은 쓰지 않는다.",
    "단호 · 강사 목소리": "강사가 학생에게 직접 말하듯 단정형으로. '~입니다/~하세요' 대신 '~다/~하자'를 섞어도 된다. 근거 없는 약속은 금지.",
    "질문형 · 공감": "섹션 제목을 학생이 속으로 하는 질문으로 시작하고, 본문이 그 질문에 답하게 쓴다. 질문은 섹션마다 다른 형태로.",
}

def ed_brief() -> str:
    concept = st.session_state.get("ed_concept", "").strip()
    tone = st.session_state.get("ed_tone") or list(ED_TONES)[0]
    subj = str(st.session_state.get("ed_subject") or "").strip()
    label = str(st.session_state.get("ed_label") or "").strip()
    rules = [
        f"[과목 — {subj or '미입력'}] 이 과목의 용어만 쓴다. 아래 모범 예시는 영어 강좌라서, 다른 과목이면 예시의 영어 학습 용어(구문, 해석, 주어·동사, 영단어, 지문 해석 등)를 절대 가져오지 않는다."
        if subj and subj != "영어" else "",
        f"[강좌명] '{label}' — 워드마크·강좌명은 이 표기 그대로 쓴다. 영어로 번역하거나 바꾸지 않는다. 영문 장식이 필요하면 en_line 에만 짧게." if label else "",
        "[어미] 설명 문장은 모두 '~합니다/~입니다'체로 통일한다 (톤이 '단호 · 강사 목소리'일 때만 '~다'체로 통일). 한 섹션 안에서 섞지 않는다. '우리 강좌는' 같은 주어는 쓰지 않는다.",
        "[숫자·글자 수] 지시문에 있는 '(20~40자)' 같은 글자 수 표시는 출력에 쓰지 않는다.",
        "[원고 우선] 기획 메모·원고에 있는 문장과 표현을 최대한 그대로 살린다. 새로 지어내는 문장보다 원고의 말을 다듬어 배치하는 것이 우선이다.",
        "[컨셉] 컨셉어는 강좌명·강사명·원고에서 나온 말로 정한다. 예시에 나온 '설계·파도·계단·여정' 같은 남의 컨셉을 빌리지 않는다. 영어 가짜 제목(A Clear Blueprint 류)을 만들지 않는다.",
    ]
    return "\n".join([
        "당신은 대성마이맥 컨텐츠기획실의 시니어 카피라이터 겸 PR 페이지 기획자입니다.",
        *[r for r in rules if r],
        ED_STYLE_GUIDE, ED_CRAFT_GUIDE, f"[카피 톤 — {tone}] {ED_TONES.get(tone, '')}",
        ("[이번 시안의 카피 기법 — 아래 3가지를 히어로·섹션 제목에 나눠 쓴다]\n" + "\n".join(f"- {t}: {ED_COPY_TECHNIQUES[t]}" for t in st.session_state.get("_ed_cur_tech", []) if t in ED_COPY_TECHNIQUES))
        if st.session_state.get("_ed_cur_tech") else "",
        _ed_copy_history_text(), season_prompt_block(),
        "[강좌 정보 — 여기에 없는 사실·숫자·가격·기간은 쓰지 않는다]", _ed_inputs_text(),
        (f"[컨셉 지정] {concept} — 이 단어/이미지로 컨셉 키트를 만든다." if concept else ""),
        "[모범 예시 — 영어 6~8등급 입문 강좌 'KEY STEP'의 앞부분 (과목이 다르면 용어는 버리고 구조만 참고). 컨셉 동사·「키워드」가 이어지는 방식과 말맛만 참고하고, 문장은 재사용하지 말 것]",
        ED_EXAMPLE,
    ])

def _ed_block_catalog() -> str:
    return "\n".join(f"- {k}: {v[0]}\n  {v[1]}" for k, v in ED_BLOCK_SPECS.items())

def ed_generate_plan(avoid: str = "") -> dict:
    _ed_pick_techniques()
    _theme = _ed_pick_theme()
    packs = ", ".join(f"{k}({v['name']})" for k, v in ED_PACKS.items())
    prompt = (
        f"{ed_brief()}\n\n[블록 라이브러리]\n{_ed_block_catalog()}\n\n"
        "[구성 규칙]\n"
        "1. 첫 블록은 hero. 이후 6~9개 블록을 이 강좌의 정보량과 컨셉에 맞게 골라 순서를 정한다.\n"
        "2. 정보가 없는 블록(lineup, balance, feature_stat, benefit, index_tiles 등)은 쓰지 않는다.\n"
        "3. 구매 상품 정보가 있으면 pass_box를, 혜택 정보가 있으면 benefit을 뒤쪽에 둔다.\n"
        "4. 같은 type은 한 번만(combo·feature_stat만 예외). layout은 a/b/c를 섞어 밝은 섹션과 어두운 섹션이 번갈아 나오게. statement는 섹션 사이 전환용으로 1번.\n"
        "4-1. 순서: hero → prologue → (points/quote/statement/three_col 등 강좌 설명) → video → lineup → pass_box → benefit. 구매 박스는 맨 뒤.\n"
        "5. 섹션 제목은 실제 대성마이맥 페이지처럼 학생에게 말을 거는 자연스러운 문장으로 쓴다. 핵심어 하나만 [[ ]]로 감싼다. 컨셉 동사를 억지로 변주하지 않는다.\n"
        f"6. pack은 다음 중 컨셉에 어울리는 하나: {packs}\n"
        + (f"7. 이전 구성과 다르게: {avoid}\n" if avoid else "")
        + '\nJSON 하나만 반환:\n{"kit":{"concept_en":"컨셉 영단어","verb":"컨셉 동사 (예: 설계하다)","motif":"시각 모티프",'
        '"keywords":["「키워드」1","2","3"],"antithesis":"대구 한 줄"},"pack":"팩 키","blocks":[ {블록}, ... ]}'
    )
    st.session_state["_last_ctx"] = _ed_inputs_text()   # 품질 검사에서 '입력된 숫자'로 인정
    plan = safe_json(call_ai(prompt, max_tokens=7000, temperature=0.85))
    plan["theme"] = _theme
    plan["blocks"] = _ed_freshen([b for b in (plan.get("blocks") or []) if isinstance(b, dict)])
    plan = _ed_cleanup(plan)
    plan = ed_polish(plan)
    plan = _ed_fix_subject(plan)
    plan = ed_copy_workshop(plan)
    plan = _ed_cleanup(plan)
    plan = _ed_fresh_pack(plan)
    _ed_remember_copy(plan)
    plan["blocks"] = proofread_copy(plan["blocks"], st.session_state.get("ed_label", ""))
    return plan


# ── [v14] 모든 섹션을 먼저 펼쳐 놓기 ─────────────────────────
def ed_block_needs() -> dict:
    """블록 type → 부족한 입력 정보 이름 ('' 이면 바로 작성 가능). 정보 없이 쓰면 내용을 지어내게 되는 블록만."""
    g = st.session_state.get
    memo = str(g("ed_memo") or "")
    courses = [t for t in str(g("ed_courses") or "").splitlines() if t.strip()]
    has_books = bool(str(g("ed_books") or "").strip() or g("ed_books_img"))
    return {
        "index_tiles": "" if len(courses) >= 3 else "강좌 라인업 3개 이상",
        "course_stages": "" if courses else "강좌 라인업",
        "balance": "" if re.search(r"\d+\s*%", memo) else "기획 메모에 비율(%)",
        "feature_stat": "" if re.search(r"\d+\s*(강|회|문항|문제|주|권|세트|Sessions?|Questions?)", memo, re.I) else "기획 메모에 회차·문항 수",
        "video": "" if g("ed_video") else "OT 영상 링크",
        "lineup": "" if has_books else "교재 정보",
        "pass_box": "" if g("ed_pass_name") else "구매 상품명",
        "benefit": "" if g("ed_benefit") else "혜택·이벤트",
        "credentials": "" if str(g("ed_career") or "").strip() else "강사 이력",
        "stats": "" if str(g("ed_stats") or "").strip() else "숫자 실적",
        "reviews": "" if str(g("ed_reviews") or "").strip() else "실제 수강후기",
        "faq": "" if "|" in str(g("ed_faq") or "") else "자주 묻는 질문 (Q | A)",
        "combo": "" if has_books else "교재 정보",
    }

def _ed_is_empty(b: dict) -> bool:
    return not any(v not in ("", [], {}, None) for k, v in b.items()
                   if k not in ("type", "layout", "variant", "nav", "hidden") and not str(k).startswith("_"))

def _ed_auto_layouts(blocks: list) -> list:
    """레이아웃이 비었으면 a/b/c를 돌려가며 — 밝은/어두운 섹션이 번갈아 나오게"""
    seq = ["b", "a", "c", "a", "b", "c"]
    j = 0
    for b in blocks:
        if b.get("type") in ED_LAYOUT_BLOCKS:
            n = len(ED_LAYOUT_BLOCKS[b["type"]].split(" / "))
            if b.get("layout") not in ("a", "b", "c")[:n]:
                b["layout"] = seq[j % len(seq)] if seq[j % len(seq)] in ("a", "b", "c")[:n] else "a"
            j += 1
    return blocks

def ed_generate_full(avoid: str = "") -> dict:
    """[v14] 블록 라이브러리의 모든 섹션을 한 번에 작성 → MD가 순서·표시를 직접 고른다.
    정보가 없는 섹션은 내용을 지어내지 않고 '숨김 + 필요한 정보' 상태로 자리만 만들어 둔다."""
    needs = ed_block_needs()
    _ed_pick_techniques()
    _theme = _ed_pick_theme()
    ai_types = [t for t in ED_FULL_ORDER if t != "hero" and t not in ED_AUTO_BLOCKS and not needs.get(t)]
    n1 = 5 if _groq_free() else 7          # 무료 요금제는 한 번에 쓸 양을 줄여 여러 번 나눠 씀
    g1, rest = ai_types[:n1], ai_types[n1:]
    chunks = [rest[k:k + n1] for k in range(0, len(rest), n1)]
    packs = ", ".join(f"{k}({v['name']})" for k, v in ED_PACKS.items())
    cat = lambda ts: "\n".join(f"- {t}: {ED_BLOCK_SPECS[t][0]}\n  {ED_BLOCK_SPECS[t][1]}" for t in ["hero"] + ts if t in ED_BLOCK_SPECS)
    rules = ("[작성 규칙]\n"
             "- 각 섹션은 페이지에서 서로 다른 역할을 한다. 같은 문장·같은 표현을 다른 섹션에서 반복하지 않는다.\n"
             "- prologue는 '왜 이 강좌인가', points/quote는 '어떻게 가르치는가', three_col은 '무엇이 다른가', manifesto는 '강사의 목소리'.\n"
             "- 섹션 제목은 실제 대성마이맥 페이지처럼 자연스러운 문장으로(핵심어 하나만 [[ ]]), 설명은 평이하게. 컨셉 동사를 억지로 변주하지 않는다.\n"
             "- MD가 이 중 일부만 골라 쓰므로, 어느 섹션을 빼도 페이지가 어색하지 않게 각 섹션을 독립적으로 쓴다.\n")
    st.session_state["_last_ctx"] = _ed_inputs_text()
    p1 = (f"{ed_brief()}\n\n[작성할 블록 — 아래 type을 이 순서대로 하나씩, 빠짐없이]\n{cat(g1)}\n\n{rules}"
          f"- pack은 다음 중 컨셉에 어울리는 하나: {packs}\n" + (f"- 이전 결과와 다른 컨셉으로: {avoid}\n" if avoid else "")
          + '\nJSON 하나만 반환:\n{"kit":{"concept_en":"컨셉 영단어","verb":"컨셉 동사","motif":"시각 모티프",'
          '"keywords":["「키워드」1","2","3"],"antithesis":"대구 한 줄"},"pack":"팩 키","blocks":[hero, ' + ", ".join(g1) + ']}')
    plan = safe_json(call_ai(p1, max_tokens=7000, temperature=0.85))
    blocks = [b for b in (plan.get("blocks") or []) if isinstance(b, dict)]
    for g2 in chunks:
        done = [{k: b.get(k) for k in ("type", "title", "title_ko", "kicker", "line", "closing") if b.get(k)} for b in blocks]
        p2 = (f"{ed_brief()}\n\n[이 페이지의 컨셉 키트]\n{json.dumps(plan.get('kit', {}), ensure_ascii=False)}\n"
              f"[이미 쓴 섹션 — 이 표현들과 겹치지 않게]\n{json.dumps(done, ensure_ascii=False)}\n\n"
              f"[작성할 블록 — 아래 type을 이 순서대로 하나씩, 빠짐없이]\n{cat(g2)}\n\n{rules}"
              '\nJSON 하나만 반환:\n{"blocks":[' + ", ".join(g2) + ']}')
        try:
            more = safe_json(call_ai(p2, max_tokens=6000, temperature=0.85))
            blocks += [b for b in (more.get("blocks") or []) if isinstance(b, dict)]
        except Exception:
            pass
    by_type = {}
    for b in blocks:
        by_type.setdefault(b.get("type"), b)
    final = []
    for t in ED_FULL_ORDER:
        if t in ED_AUTO_BLOCKS:
            b = {"type": t}
            if t == "marquee":
                kit = plan.get("kit") or {}
                b["words"] = [w for w in [st.session_state.get("ed_label"), kit.get("concept_en")] + list(kit.get("keywords") or []) if w][:6]
        elif t in by_type:
            b = by_type[t]
        elif needs.get(t):
            b = {"type": t, "hidden": True, "_needs": needs[t]}
        else:
            b = {"type": t, "hidden": True, "_needs": "다시 쓰기"}   # AI가 빠뜨린 블록 — 자리만
        final.append(b)
    plan["theme"] = _theme
    plan["blocks"] = _ed_freshen(final)
    plan["full"] = True
    plan["tech"] = st.session_state.get("_ed_cur_tech", [])
    plan = _ed_cleanup(plan)
    plan = ed_polish(plan)
    plan = _ed_recommend_visible(plan)
    plan = _ed_fix_subject(plan)
    plan = ed_copy_workshop(plan)
    plan["blocks"] = proofread_copy(plan["blocks"], st.session_state.get("ed_label", ""))
    plan = _ed_cleanup(plan)
    plan = _ed_fresh_pack(plan)
    _ed_remember_copy(plan)
    return plan


ED_SUBJECT_FOREIGN = {   # 과목별로 나오면 안 되는 다른 과목 용어
    "국어": ["구문", "주어와 동사", "주어·동사", "주어, 동사", "영단어", "영어 지문", "해석하"],
    "수학": ["구문", "주어와 동사", "영단어", "지문 해석", "독해"],
    "사회": ["구문", "주어와 동사", "영단어"], "과학": ["구문", "주어와 동사", "영단어"],
}
_ED_LEAK_RE = re.compile(r"\s*[\(（]\s*\d+\s*(?:~|-|–)?\s*\d*\s*자\s*(?:내외|이내)?\s*[\)）]")

def _ed_cleanup(plan: dict) -> dict:
    """[v19] AI 결과 정리 — 워드마크=입력한 강좌명, 지시문 누출 삭제"""
    label = str(st.session_state.get("ed_label") or "").strip()
    def _clean(v):
        if isinstance(v, str):
            return _ED_LEAK_RE.sub("", v).strip()
        if isinstance(v, list):
            return [_clean(t) for t in v]
        if isinstance(v, dict):
            return {k: _clean(t) for k, t in v.items()}
        return v
    for b in plan.get("blocks") or []:
        for k in list(b.keys()):
            if not str(k).startswith("_") and k not in ("type", "layout", "variant", "hidden"):
                b[k] = _clean(b[k])
        if b.get("type") == "hero" and label:
            b["wordmark"] = label
        for _k in ("kicker", "title", "closing", "line"):
            if isinstance(b.get(_k), str) and _ed_is_pun(b[_k]):
                b[_k] = ""                    # 말장난 문구는 비워 두고 기본 문구로 (워크숍·편집에서 다시 채움)
        if b.get("type") == "points" and label and b.get("title_en") and b["title_en"] != label:
            b["title_en"] = label
    return plan

def ed_subject_report(plan: dict) -> list:
    """다른 과목 용어가 들어간 블록 번호"""
    subj = str(st.session_state.get("ed_subject") or "")
    bad = next((v for k, v in ED_SUBJECT_FOREIGN.items() if k in subj), [])
    out = []
    for i, b in enumerate(plan.get("blocks") or []):
        txt = json.dumps({k: v for k, v in b.items() if not str(k).startswith("_")}, ensure_ascii=False)
        hit = [w for w in bad if w in txt]
        if hit and not b.get("hidden"):
            out.append((i, hit))
    return out

def _ed_fix_subject(plan: dict) -> dict:
    """다른 과목 용어가 나온 블록만 1회 다시 쓰기"""
    rep_ = ed_subject_report(plan)
    if not rep_ or not st.session_state.get("api_key"):
        return plan
    for i, hit in rep_[:8]:
        try:
            plan["blocks"][i] = ed_regen_block(plan, i, f"이 강좌는 {st.session_state.get('ed_subject')} 강좌입니다. "
                                                        f"다른 과목 용어({', '.join(hit)})를 빼고 이 과목에 맞게 다시 쓰기")
        except Exception:
            pass
    return plan

ED_DEFAULT_ON = ["hero", "credentials", "prologue", "statement", "stats", "points", "flow", "three_col",
                 "course_stages", "reviews", "target", "video", "lineup", "pass_box", "benefit", "closing"]

def _ed_recommend_visible(plan: dict) -> dict:
    """[v19] 처음엔 흐름이 겹치지 않는 추천 섹션만 켜고 나머지는 숨김(목록에는 남김)"""
    x_photo = bool(st.session_state.get("ed_photo"))
    on = set(ED_DEFAULT_ON)
    if x_photo:
        on.add("orbit")
    seen_flow = False
    for b in plan.get("blocks") or []:
        t = b.get("type")
        if b.get("_needs") and _ed_is_empty(b):
            b["hidden"] = True
            continue
        if t in ("flow", "cascade"):          # 흐름형은 하나만
            b["hidden"] = seen_flow or t not in on
            seen_flow = seen_flow or not b["hidden"]
            continue
        b["hidden"] = t not in on
    return plan

ED_PHOTO_HEROES = {"kv_photo", "kv_duo", "split_name", "name_slogan", "tri_split", "toggle_on", "pill_bar", "wordmark_photo", "framed_spaced", "typo_stack"}

def _ed_freshen(blocks: list) -> list:
    """[v17] 매번 새롭게 — 최근에 쓴 히어로 형태·레이아웃은 피해서 무작위로 고른다"""
    S_ = st.session_state
    hh = S_.get("_ed_hero_hist", [])
    for b in blocks:
        if b.get("type") == "hero":
            allowed = [k for k in ED_HERO_VARIANTS if st.session_state.get("ed_photo") or k not in ED_PHOTO_HEROES]
            _has_img = bool(st.session_state.get("ed_photo") or st.session_state.get("ed_books_img") or (st.session_state.get("ed_imgs") or {}).get("hero_bg"))
            if not _has_img:
                allowed = [k for k in allowed if k not in ("poster_grid", "fullbleed", "bottom_wordmark", "split_motif", "light_editorial")] or allowed
            if not st.session_state.get("ed_books_img"):
                allowed = [k for k in allowed if k not in ("kv_book", "kv_duo")] or allowed
            if not (st.session_state.get("ed_photo") or (st.session_state.get("ed_imgs") or {}).get("hero_bg")):
                allowed = [k for k in allowed if k != "kv_immersive"] or allowed
            if not st.session_state.get("ed_open_date"):
                allowed = [k for k in allowed if k != "teaser"] or allowed
            th_ = ED_THEMES.get(S_.get("_ed_theme_cur"))
            if S_.get("_ed_theme_cur") not in NX_THEMES:
                allowed = [k for k in allowed if k not in NX_HERO_LABELS] or allowed
            if S_.get("_ed_theme_cur") not in MM_THEMES:
                allowed = [k for k in allowed if k not in MM_HERO_LABELS] or allowed
            if th_:
                allowed = [k for k in allowed if k in th_["heroes"]] or [k for k in th_["heroes"] if k not in ED_PHOTO_HEROES] or allowed
            pool = [k for k in allowed if k not in hh[-5:]] or allowed
            b["variant"] = _erandom.choice(pool)          # 매번 최근 5번과 다른 히어로
            S_["_ed_hero_hist"] = (hh + [b["variant"]])[-8:]
    lh = S_.get("_ed_lay_hist", {})
    last = None
    for b in blocks:
        t = b.get("type")
        if t in ED_LAYOUT_BLOCKS:
            opts = ["a", "b", "c"][:len(ED_LAYOUT_BLOCKS[t].split(" / "))]
            pool = [o for o in opts if o != lh.get(t) and o != last] or opts
            b["layout"] = _erandom.choice(pool)
            lh[t] = last = b["layout"]
    S_["_ed_lay_hist"] = lh
    return blocks

def _ed_pick_theme(plan: dict = None) -> str:
    """최근 테마는 피해서 하나 고르기 (사용자가 고정했으면 그대로)"""
    fixed = st.session_state.get("ed_theme_fixed")
    if fixed in ED_THEMES:
        t = fixed
    else:
        h = st.session_state.get("_ed_theme_hist", [])
        base = list(MM_THEMES)            # [v23] 기본은 실제 마이맥 페이지 문법(MM)에서 고름 — NX·예전 테마는 직접 선택
        pool = [k for k in base if k not in h[-2:]] or base
        t = _erandom.choice(pool)
        st.session_state["_ed_theme_hist"] = (h + [t])[-6:]
    st.session_state["_ed_theme_cur"] = t
    return t

def _ed_fresh_pack(plan: dict) -> dict:
    if plan.get("theme") in ED_THEMES:
        plan["pack"] = ED_THEMES[plan["theme"]]["pack"]
        return plan
    ph = st.session_state.get("_ed_pack_hist", [])
    if plan.get("pack") not in ED_PACKS or plan.get("pack") in ph[-2:]:
        pool = [k for k in ED_PACKS if k not in ph[-2:]] or list(ED_PACKS)
        plan["pack"] = _erandom.choice(pool)
    st.session_state["_ed_pack_hist"] = (ph + [plan["pack"]])[-6:]
    return plan


# ── [v14] 카피 워크숍: 핵심 문구마다 후보 3개 → 디렉터가 하나 고르기 ───────────
_ED_PUN_RE = re.compile(r"의\s?[가-힣]{2,}(올리기|내리기|밀기|쌓기)$|(밀어|끌어|올려)\s?올리다$")

def _ed_is_pun(t: str) -> bool:
    """강좌명+조사+동사 말장난('PUSH-UP를 밀어올리다', '센스의 밀어올리기') 감지"""
    t = str(t or "").strip().rstrip(".!")
    lab = str(st.session_state.get("ed_label") or "").strip()
    if lab and re.match(re.escape(lab) + r"\s*[을를이가은는]\s+\S+다$", t):
        return True
    return bool(_ED_PUN_RE.search(t))

def _ed_cand_ok(t: str, orig: str) -> bool:
    if not isinstance(t, str) or not t.strip():
        return False
    if _ed_is_pun(t):
        return False
    season, facts = get_season(), _user_facts()
    if any(not _allowed_hit(m.group(0), season, facts) for m in list(_DDAY_ANY_RE.finditer(t)) + list(_FAKE_NUM_RE.finditer(t))):
        return False
    if any(w in t for w in CLICHE_WORDS) or any(ph in t for ph in ED_COPIED_PHRASES):
        return False
    return len(t) <= max(44, int(len(orig or "") * 1.8))

def ed_copy_workshop(plan: dict, only_idx=None) -> dict:
    """히어로·제목·선언 같은 핵심 문구마다 서로 다른 각도의 후보 3개를 쓰고,
    크리에이티브 디렉터 기준으로 하나를 고른다. 나머지 후보는 블록 편집에서 바꿔 끼울 수 있게 보관."""
    if not st.session_state.get("api_key"):
        return plan
    blocks = plan.get("blocks") or []
    fields, flat = [], {}
    for i, b in enumerate(blocks):
        if only_idx is not None and i != only_idx:
            continue
        if b.get("hidden") and only_idx is None:
            continue
        for k, role in ED_KEY_FIELDS.get(b.get("type"), {}).items():
            v = b.get(k)
            if isinstance(v, str) and v.strip():
                fid = f"f{len(fields)}"
                fields.append((i, k))
                ctx_txt = " / ".join(str(vv) for kk, vv in b.items()
                                     if isinstance(vv, str) and kk not in ("type", "layout", "variant", "nav", k) and vv.strip())[:160]
                flat[fid] = {"섹션": ED_BLOCK_SPECS.get(b.get("type"), ("",))[0].split(" (")[0], "역할": role,
                             "현재": v, "같은 섹션의 다른 문구": ctx_txt}
    if not fields:
        return plan
    kit = plan.get("kit") or {}
    others = [b.get(k) for b in blocks for k in ED_KEY_FIELDS.get(b.get("type"), {}) if isinstance(b.get(k), str)] if only_idx is not None else []
    prompt = (
        f"{ed_brief()}\n\n[이 페이지의 컨셉 키트]\n{json.dumps(kit, ensure_ascii=False)}\n"
        + (f"[페이지의 다른 핵심 문구 — 겹치지 않게]\n{json.dumps(others, ensure_ascii=False)}\n" if others else "")
        + "\n당신은 이 페이지의 크리에이티브 디렉터입니다. 아래 핵심 문구마다 두 단계로 작업하세요.\n"
        "1) 서로 다른 각도의 후보 3개를 새로 씁니다.\n"
        "   A안: 이 강좌를 들을 학생의 실제 고민·속마음에서 출발\n"
        "   B안: 강좌가 실제로 하는 일을 구체적이고 정확하게\n"
        f"   C안: 컨셉어({kit.get('concept_en', '')}·{kit.get('verb', '')})를 한 번만, 절제해서\n"
        "2) '현재' 문구까지 4개 중 가장 좋은 것을 고릅니다. 기준 —\n"
        "   ① 읽자마자 뜻이 통하는가 ② 구체적인가 ③ 다른 강좌에 붙이면 어색한가(이 강좌에만 맞는 말인가)\n"
        "   ④ 과장·상투어·억지 비유가 없는가 ⑤ 소리 내 읽었을 때 리듬이 좋은가\n"
        "- 길이는 현재 문구와 비슷하게(±40%). 숫자·사실은 강좌 정보에 있는 것만. 「 」·[[ ]] 표시는 써도 된다.\n"
        "- 문구끼리도 비교해, 같은 어미·같은 문장 구조가 페이지에서 반복되지 않게 고른다.\n"
        "- 후보는 그 칸의 '섹션'과 '역할'에만 맞게 쓴다. 히어로 첫 줄과 메시지 섹션 윗줄처럼 칸이 다르면 후보도 완전히 달라야 하며, "
        "한 칸의 후보를 다른 칸에 다시 쓰지 않는다. '같은 섹션의 다른 문구'와 자연스럽게 이어져야 한다.\n\n"
        f"{json.dumps(flat, ensure_ascii=False)}\n\n"
        'JSON만 반환: {"f0":{"cands":["A안","B안","C안"],"pick":0,"why":"고른 이유 한 줄"}, ...}  (pick: 0=현재 유지, 1~3=후보 번호)'
    )
    try:
        res = safe_json(call_ai(prompt, max_tokens=5000, temperature=0.8))
    except Exception:
        return plan
    used = set()                       # 다른 칸에 이미 나온 후보는 빼기 (칸마다 다른 후보만 남게)
    for b in blocks:
        for kk, vv in b.items():
            if isinstance(vv, str) and kk in ED_KEY_FIELDS.get(b.get("type"), {}):
                used.add(re.sub(r"\s", "", vv))
    for n, (i, k) in enumerate(fields):
        r = res.get(f"f{n}")
        if not isinstance(r, dict):
            continue
        orig = blocks[i][k]
        cands = [strip_hanja(str(c)).strip() for c in (r.get("cands") or [])][:3]
        ok = []
        for c in cands:
            sig = re.sub(r"\s", "", c)
            if _ed_cand_ok(c, orig) and c != orig and sig not in used:
                ok.append(c); used.add(sig)
        try:
            pick = int(r.get("pick", 0))
        except Exception:
            pick = 0
        chosen = cands[pick - 1] if 1 <= pick <= len(cands) and cands[pick - 1] in ok else orig
        opts = []
        for c in [chosen, orig] + ok:
            if c and c not in opts:
                opts.append(c)
        blocks[i][k] = chosen
        if len(opts) > 1:
            blocks[i].setdefault("_alts", {})[k] = {"opts": opts, "why": str(r.get("why", ""))[:80]}
    plan["blocks"] = blocks
    return plan

def ed_polish(plan: dict) -> dict:
    blocks = plan.get("blocks") or []
    wrapped = {f"b{i}": b for i, b in enumerate(blocks)}
    wrapped = polish_copy(wrapped, ed_brief())
    plan["blocks"] = [wrapped[f"b{i}"] for i in range(len(blocks))]
    if not plan.get("blocks") or plan["blocks"][0].get("type") != "hero":
        plan["blocks"] = [{"type": "hero", "variant": "wordmark_photo", "wordmark": st.session_state.get("ed_label", "")}] + plan.get("blocks", [])
    if plan["blocks"][0].get("variant") not in ED_HERO_VARIANTS:
        plan["blocks"][0]["variant"] = "wordmark_photo" if st.session_state.get("ed_photo") else "fullbleed"
    for b in plan["blocks"]:
        if b.get("type") in ED_LAYOUT_BLOCKS and b.get("layout") not in ("a", "b", "c"):
            b["layout"] = "a"
    if plan.get("pack") not in ED_PACKS:
        plan["pack"] = "noir_navy"
    plan = ed_naturalize(plan)
    return ed_arrange(plan)

ED_DESC_KEYS = {"desc", "body", "items", "closing", "sub", "line", "left_result", "right_result", "caption", "box", "lead", "structure"}

def _ed_metaphor_words(plan: dict) -> list:
    """비유어 = 모티프 단어 (「키워드」는 학습 내용어일 수 있어 제외)"""
    kit = plan.get("kit") or {}
    words = re.split(r"[·,/\s]+", str(kit.get("motif", "")))
    return [w for w in words if len(w) >= 2]

def ed_metaphor_report(plan: dict) -> dict:
    """설명·본문에 비유어가 몇 번 쓰였는지 (블록 인덱스 → 횟수)"""
    words = _ed_metaphor_words(plan)
    rep = {}
    for i, b in enumerate(plan.get("blocks") or []):
        if b.get("type") == "hero" or b.get("hidden"):
            continue
        n = 0
        def _scan(v, key=""):
            nonlocal n
            if isinstance(v, str):
                if key in ED_DESC_KEYS:
                    n += sum(v.count(w) for w in words) + len(re.findall(r"처럼|듯이|듯 ", v))
            elif isinstance(v, dict):
                for k, vv in v.items():
                    _scan(vv, k if k in ED_DESC_KEYS else key)
            elif isinstance(v, list):
                for vv in v:
                    _scan(vv, key)
        for k, v in b.items():
            if k not in ("type", "layout", "nav", "hidden") and not str(k).startswith("_"):
                _scan(v, k)
        if n:
            rep[i] = n
    return rep

def ed_naturalize(plan: dict) -> dict:
    """[v13] AI 티 제거: 비유 남발 · 예시 문장 베끼기 · 근거 없는 비율 블록 · 영문 타이틀 중복"""
    blocks = plan.get("blocks") or []
    facts = _user_facts()
    # 1) 근거 없는 비율 블록 제거
    keep = []
    for b in blocks:
        if b.get("type") == "balance" and not b.get("_needs"):
            pcts = [str((b.get(side) or {}).get("pct", "")) for side in ("left", "right")]
            nums = [re.sub(r"\D", "", p) for p in pcts if re.search(r"\d", p)]
            if not nums or not all(n and n in facts for n in nums):
                continue
        keep.append(b)
    blocks = keep
    # 2) 영문 타이틀 중복 → 뒤쪽은 비움(렌더러가 한글만 표시)
    seen = set()
    for b in blocks:
        t = str(b.get("title_en", "")).strip()
        pat = re.sub(r"\s+\S+$", "", t.lower())
        if t and pat in seen:
            b["title_en"] = ""
        elif t:
            seen.add(pat)
    plan["blocks"] = blocks
    # 3) 비유 남발·베낀 문장 → 해당 블록만 평이하게 다시 쓰기
    rep = ed_metaphor_report(plan)
    total = sum(rep.values())
    copied = {i for i, b in enumerate(blocks) if any(p in json.dumps(b, ensure_ascii=False) for p in ED_COPIED_PHRASES)}
    simile = set()
    _mw = _ed_metaphor_words(plan)
    for i, b in enumerate(blocks):
        txt = json.dumps({k: v for k, v in b.items() if k in ED_DESC_KEYS}, ensure_ascii=False)
        if re.search(r"(" + "|".join(map(re.escape, _mw or ["@@"])) + r")[^\"]{0,8}(처럼|같이|듯)", txt) or \
           re.search(r"(처럼|같이)[^\"]{0,12}(" + "|".join(map(re.escape, _mw or ["@@"])) + r")", txt):
            simile.add(i)
    targets = sorted(set([i for i, n in rep.items() if n >= 2] if total > 5 else []) | copied | simile)
    if targets and st.session_state.get("api_key"):
        sub = {f"b{i}": blocks[i] for i in targets}
        prompt = (
            f"{ed_brief()}\n\n아래 블록들의 문구가 AI가 쓴 것처럼 어색합니다. 같은 키·같은 구조로 다시 쓰세요.\n"
            f"- 설명·본문·목록(desc, body, items, line, sub, closing 등)에서 비유어({', '.join(_ed_metaphor_words(plan))})와 '~처럼/~듯이' 직유를 빼고, "
            "실제로 무엇을 배우고 어떻게 공부하는지 평이하게 쓰세요.\n"
            "- 「키워드」와 제목(title)은 유지해도 됩니다.\n"
            f"- 다음 표현은 다른 강좌의 문장이므로 쓰지 마세요: {', '.join(ED_COPIED_PHRASES)}\n\n"
            f"{json.dumps(sub, ensure_ascii=False)}\n\nJSON만 반환:")
        try:
            fixed = safe_json(call_ai(prompt, max_tokens=4000, temperature=0.6))
            for i in targets:
                nb = fixed.get(f"b{i}")
                if isinstance(nb, dict) and nb.get("type", blocks[i]["type"]) == blocks[i]["type"]:
                    nb["type"] = blocks[i]["type"]
                    for k in ("layout", "variant", "nav"):
                        if k in blocks[i]:
                            nb.setdefault(k, blocks[i][k])
                    blocks[i] = nb
        except Exception:
            pass
    plan["blocks"] = blocks
    return plan

ED_ORDER_TAIL = ["video", "lineup", "pass_box", "benefit", "closing"]

def ed_arrange(plan: dict) -> dict:
    """[v13] 순서 보정: 히어로 맨 앞, (영상) → 교재 → 구매 → 혜택은 뒤쪽으로"""
    blocks = plan.get("blocks") or []
    hero = [b for b in blocks if b.get("type") == "hero"][:1]
    body = [b for b in blocks if b.get("type") not in ED_ORDER_TAIL and b.get("type") != "hero"]
    tail = sorted([b for b in blocks if b.get("type") in ED_ORDER_TAIL], key=lambda b: ED_ORDER_TAIL.index(b["type"]))
    plan["blocks"] = hero + body + tail
    return plan

def ed_regen_block(plan: dict, idx: int, request: str) -> dict:
    b = plan["blocks"][idx]
    spec = ED_BLOCK_SPECS.get(b.get("type"), ("", "{}"))[1]
    prompt = (f"{ed_brief()}\n\n[이 페이지의 컨셉 키트]\n{json.dumps(plan.get('kit', {}), ensure_ascii=False)}\n\n"
              f"[현재 블록]\n{json.dumps({k: v for k, v in b.items() if not str(k).startswith('_') and k != 'hidden'}, ensure_ascii=False)}\n\n[요청] {request or '같은 구조로 다른 표현으로 다시 써주세요'}\n\n"
              f"같은 type의 블록 JSON 하나만 반환. 형식:\n{spec}")
    st.session_state["_last_ctx"] = _ed_inputs_text()
    nb = safe_json(call_ai(prompt, max_tokens=2500, temperature=0.9))
    nb["type"] = b.get("type")
    if b.get("type") == "hero" and nb.get("variant") not in ED_HERO_VARIANTS:
        nb["variant"] = b.get("variant", "wordmark_photo")
    nb = polish_copy({"b": nb}, ed_brief())["b"]
    nb = proofread_copy(nb, st.session_state.get("ed_label", ""))
    for k, v in nb.items():          # 검사에서 비워진 칸은 이전 문구 유지
        if v in ("", [], None) and b.get(k) and not str(k).startswith("_"):
            nb[k] = b[k]
    for k in ("_alts", "_needs", "hidden"):
        nb.pop(k, None)
    if b.get("layout") and b.get("type") in ED_LAYOUT_BLOCKS:
        nb.setdefault("layout", b["layout"])
    _nav = b.get("nav") or (re.search(r'"nav":"([^"]+)"', spec) or [None, None])[1]
    if _nav:
        nb.setdefault("nav", _nav)
    if ED_KEY_FIELDS.get(nb.get("type")):     # [v14] 핵심 문구는 후보 3개 중 고르기
        tmp = {"kit": plan.get("kit"), "blocks": list(plan["blocks"])}
        tmp["blocks"][idx] = nb
        nb = ed_copy_workshop(tmp, only_idx=idx)["blocks"][idx]
    return nb

# ══════════════════════════════════════════════════════════════════════
# [v12] 🎨 AI 이미지 생성 — 히어로 배경 · 키 비주얼 · 섹션 텍스처
#   · Gemini(Nano Banana) 또는 OpenAI(GPT Image) API 키가 있으면 빌더 안에서 바로 생성
#   · 키가 없으면 '프롬프트 복사 → Gemini/ChatGPT 앱에서 생성 → 업로드'
#   · 사람 얼굴·글자·로고는 넣지 않음 (강사 사진은 반드시 실제 사진 사용)
# ══════════════════════════════════════════════════════════════════════
IMG_SLOTS = {
    "hero_bg":    {"label": "히어로 배경",        "ar": "16:9", "size": "1536x1024",
                   "help": "히어로 전체 배경. 가운데를 비워 워드마크가 잘 보이게"},
    "key_visual": {"label": "키 비주얼 (오브제)", "ar": "1:1",  "size": "1024x1024",
                   "help": "컨셉을 상징하는 오브제 하나. 히어로·프롤로그·메시지 섹션에 사용"},
    "texture":    {"label": "섹션 텍스처",        "ar": "16:9", "size": "1536x1024",
                   "help": "추상 텍스처. 특징 섹션의 이미지 띠, 배경 등에 사용"},
}
GEMINI_IMG_MODELS = ["gemini-3.1-flash-image", "gemini-3.1-flash-image-preview"]
OPENAI_IMG_MODELS = ["gpt-image-2", "gpt-image-1.5"]
IMG_RULES = ("Absolutely no text, letters, numbers, logos or watermarks. No people, no faces, no hands. "
             "Premium editorial art direction for a Korean education brand landing page, cinematic lighting, high detail.")

def _secret(name: str) -> str:
    try:
        return st.secrets.get(name, "") or ""
    except Exception:
        return ""

def _img_to_datauri(raw: bytes, max_w: int = 1600, keep_png: bool = False) -> str:
    from PIL import Image
    import io
    im = Image.open(io.BytesIO(raw))
    has_alpha = im.mode in ("RGBA", "LA", "P")
    im = im.convert("RGBA" if (keep_png and has_alpha) else "RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    if im.mode == "RGBA":
        im.save(buf, format="PNG", optimize=True); mime = "png"
    else:
        im.save(buf, format="JPEG", quality=86); mime = "jpeg"
    return f"data:image/{mime};base64,{base64.b64encode(buf.getvalue()).decode()}"

def img_generate(provider: str, prompt: str, slot: str) -> str:
    """이미지 1장 생성 → data URI. 실패 시 이유가 담긴 예외."""
    meta = IMG_SLOTS[slot]
    errors = []
    if provider == "gemini":
        key = (st.session_state.get("gemini_key") or _secret("GEMINI_API_KEY")).strip()
        if not key:
            raise ValueError("Gemini API 키가 없습니다. (Google AI Studio → Get API key)")
        for model in GEMINI_IMG_MODELS:
            body = {"contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": meta["ar"]}}}
            for attempt in range(2):
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                  headers={"x-goog-api-key": key, "Content-Type": "application/json"},
                                  json=body, timeout=180)
                if r.status_code == 400 and attempt == 0 and "imageConfig" in body["generationConfig"]:
                    body["generationConfig"].pop("imageConfig")      # 비율 옵션 미지원 모델 → 비율 없이 재시도
                    continue
                if not r.ok:
                    try: msg = r.json().get("error", {}).get("message", r.text[:160])
                    except Exception: msg = r.text[:160]
                    errors.append(f"{model}: HTTP {r.status_code} {msg}")
                    break
                for cand in r.json().get("candidates", []):
                    for part in (cand.get("content") or {}).get("parts", []):
                        inline = part.get("inlineData") or part.get("inline_data")
                        if inline and inline.get("data"):
                            return _img_to_datauri(base64.b64decode(inline["data"]), keep_png=(slot == "key_visual"))
                errors.append(f"{model}: 이미지가 응답에 없음 (안전 필터에 걸렸을 수 있어요)")
                break
    elif provider == "openai":
        key = (st.session_state.get("openai_key") or _secret("OPENAI_API_KEY")).strip()
        if not key:
            raise ValueError("OpenAI API 키가 없습니다. (platform.openai.com → API keys)")
        for model in OPENAI_IMG_MODELS:
            r = requests.post("https://api.openai.com/v1/images/generations",
                              headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                              json={"model": model, "prompt": prompt, "size": meta["size"], "quality": "medium", "n": 1},
                              timeout=240)
            if not r.ok:
                try: msg = r.json().get("error", {}).get("message", r.text[:160])
                except Exception: msg = r.text[:160]
                errors.append(f"{model}: HTTP {r.status_code} {msg}")
                continue
            d = (r.json().get("data") or [{}])[0]
            if d.get("b64_json"):
                return _img_to_datauri(base64.b64decode(d["b64_json"]), keep_png=(slot == "key_visual"))
            if d.get("url"):
                return _img_to_datauri(requests.get(d["url"], timeout=60).content)
            errors.append(f"{model}: 이미지가 응답에 없음")
    else:
        raise ValueError("이미지 생성 방식을 선택해주세요.")
    joined = " / ".join(errors)
    if provider == "gemini" and "free_tier" in joined and "limit: 0" in joined:
        raise Exception("Gemini 이미지 모델은 무료 요금제에서 쓸 수 없어요 (무료 한도 0). "
                        "① Google AI Studio에서 결제(Billing)를 연결한 뒤 새 API 키를 만들거나 "
                        "② 이미지 방식을 '직접 만들기 (프롬프트 복사 → 앱에서 생성 → 업로드)'로 바꿔 Gemini 앱·ChatGPT에서 직접 만들고 업로드하세요.")
    if provider == "openai" and ("billing" in joined.lower() or "insufficient_quota" in joined):
        raise Exception("OpenAI 계정에 결제 수단·잔액이 없어 이미지를 만들 수 없어요. platform.openai.com → Billing 확인, 또는 '직접 만들기 (프롬프트 복사 → 앱에서 생성 → 업로드)'를 쓰세요.")
    raise Exception(" / ".join(errors[-3:]) or "이미지 생성 실패")

def img_prompts_template(plan: dict) -> dict:
    kit = plan.get("kit") or {}
    pk = ED_PACKS.get(plan.get("pack"), ED_PACKS["noir_navy"])
    motif = kit.get("motif") or kit.get("concept_en") or "precision"
    concept = kit.get("concept_en", "")
    tone = f"color palette of deep {pk['dark']} shadows with restrained {pk['accent']} accent light"
    return {
        "hero_bg": (f"Wide cinematic hero background. Abstract visual metaphor of '{motif}' (concept: {concept}). "
                    f"{tone}. Strong depth, subtle haze, the center third kept dark and empty for a large title. {IMG_RULES}"),
        "key_visual": (f"One sculptural object that symbolizes '{motif}', centered, floating, studio product lighting, "
                       f"seamless dark background, {tone}, soft rim light, minimal composition, photoreal 3D render. {IMG_RULES}"),
        "texture": (f"Wide abstract texture inspired by '{motif}': fine lines, soft gradients and light grain, {tone}, "
                    f"no focal subject, even detail across the frame so it can be cropped into strips. {IMG_RULES}"),
    }

def img_prompts_auto(plan: dict) -> dict:
    """컨셉 키트로 영문 이미지 프롬프트 작성 (Groq). 실패하면 템플릿."""
    base = img_prompts_template(plan)
    if not st.session_state.get("api_key"):
        return base
    kit = plan.get("kit") or {}
    pk = ED_PACKS.get(plan.get("pack"), ED_PACKS["noir_navy"])
    prompt = (
        "You are an art director for premium Korean education landing pages (editorial, serif, cinematic).\n"
        f"Course: {st.session_state.get('ed_label','')} / subject: {st.session_state.get('ed_subject','')}\n"
        f"Concept kit: {json.dumps(kit, ensure_ascii=False)}\n"
        f"Palette: dark {pk['dark']}, accent {pk['accent']}, light {pk['alt']}\n"
        "Write three English image-generation prompts (60-90 words each) that express the concept metaphor visually:\n"
        "hero_bg = wide 16:9 cinematic background, center kept empty for a big title;\n"
        "key_visual = one symbolic object, centered, seamless dark background;\n"
        "texture = abstract wide texture that can be cropped into strips.\n"
        f"Every prompt must end with: {IMG_RULES}\n"
        'Return JSON only: {"hero_bg":"...","key_visual":"...","texture":"..."}'
    )
    try:
        d = safe_json(call_ai(prompt, max_tokens=1500, temperature=0.7))
        return {k: (str(d.get(k)).strip() if d.get(k) else base[k]) for k in IMG_SLOTS}
    except Exception:
        return base

def ed_restyle(plan: dict) -> dict:
    """AI 호출 없이 스타일 팩 · 히어로 형태 · 블록 레이아웃을 바꿔보기 (최근 것은 피해서)"""
    plan["theme"] = _ed_pick_theme()
    for b in plan.get("blocks") or []:
        if b.get("type") == "hero":
            b["variant"] = None
    plan["blocks"] = _ed_freshen(plan.get("blocks") or [])
    plan["pack"] = None
    return _ed_fresh_pack(plan)


# ── 화면 ──────────────────────────────────────────────────
_ED_DEFAULTS = {"ed_inst": "", "ed_label": "", "ed_subject": "영어", "ed_target": "고3·N수", "ed_memo": "", "ed_courses": "",
                "ed_books": "", "ed_pass_name": "", "ed_pass_inc": "", "ed_pass_orig": "", "ed_pass_price": "", "ed_pass_disc": "",
                "ed_pass_link": "", "ed_pass_note": "", "ed_benefit": "", "ed_video": "", "ed_concept": "",
                "ed_notice": "", "ed_plan": None, "ed_photo": "", "ed_books_img": [],
                "ed_imgs": {}, "ed_img_prompts": {}, "ed_img_provider": "gemini", "ed_full": True, "ed_tone": "담백 · 정확",
                "ed_career": "", "ed_stats": "", "ed_reviews": "", "ed_open_date": "", "ed_theme_fixed": ""}

def _ed_img_b64(f, max_w=1400) -> str:
    from PIL import Image
    import io
    im = Image.open(f)
    im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    if im.mode == "RGBA":
        im.save(buf, format="PNG", optimize=True); mime = "png"
    else:
        im.save(buf, format="JPEG", quality=85); mime = "jpeg"
    return f"data:image/{mime};base64,{base64.b64encode(buf.getvalue()).decode()}"

def _ed_ctx() -> dict:
    g = st.session_state.get
    return {"assets": {a["id"]: a for a in (g("st_assets") or []) if isinstance(a, dict) and a.get("id")},
            "label": g("ed_label") or "", "photo": g("ed_photo") or "", "books": g("ed_books_img") or [],
            "imgs": dict(g("ed_imgs") or {}),
            "video": g("ed_video") or "", "notice": g("ed_notice") or DEFAULT_NOTICE,
            "pass": {"name": g("ed_pass_name"), "includes": g("ed_pass_inc"), "orig": g("ed_pass_orig"),
                     "price": g("ed_pass_price"), "disc": g("ed_pass_disc"), "link": g("ed_pass_link"), "note": g("ed_pass_note")}}

def _ed_field_editor(b: dict, i: int):
    """블록 안의 문구를 종류에 맞는 입력칸으로 보여줌 (복잡한 목록은 JSON으로)"""
    changed = False
    alts = b.get("_alts") or {}
    for k, v in list(b.items()):
        if k in ("type", "hidden") or str(k).startswith("_"):
            continue
        key = f"edf_{i}_{k}"
        if k in alts and isinstance(v, str):
            opts = [o for o in alts[k].get("opts", []) if o != v]
            if opts:
                KEEP = "(지금 문구 유지)"
                role = ED_KEY_FIELDS.get(b.get("type"), {}).get(k, ED_FIELD_LABELS.get(k, k))
                sel = st.selectbox(f"💡 {role} — 다른 후보 {len(opts)}개 (고르면 바로 바뀜)", [KEEP] + opts, key=f"edalt_{i}_{k}",
                                   help=("디렉터 선택 이유: " + alts[k].get("why", "")) if alts[k].get("why") else None)
                if sel != KEEP:
                    b[k] = sel
                    st.session_state.pop(key, None)
                    st.session_state.pop(f"edalt_{i}_{k}", None)
                    st.rerun()
        if k == "layout" and b.get("type") in ED_LAYOUT_BLOCKS:
            labels = ED_LAYOUT_BLOCKS[b["type"]].split(" / ")
            opts = ["a", "b", "c"][:len(labels)]
            nv = st.radio("레이아웃", opts, index=opts.index(v) if v in opts else 0, horizontal=True,
                          format_func=lambda o: labels[opts.index(o)], key=key)
        elif k == "variant" and b.get("type") == "hero":
            opts = list(ED_HERO_VARIANTS)
            nv = st.selectbox("히어로 레이아웃", opts, index=opts.index(v) if v in opts else 0,
                              format_func=lambda o: ED_HERO_VARIANTS[o], key=key)
        elif isinstance(v, str):
            lab = ED_FIELD_LABELS.get(k, k)
            nv = (st.text_area(lab, v, key=key, height=80) if len(v) > 40 else st.text_input(lab, v, key=key))
        elif isinstance(v, list) and all(isinstance(t, str) for t in v):
            nv = [t for t in st.text_area(f"{ED_FIELD_LABELS.get(k, k)} (한 줄에 하나)", "\n".join(v), key=key, height=90).splitlines() if t.strip()]
        else:
            raw = st.text_area(f"{ED_FIELD_LABELS.get(k, k)} (고급 · JSON 형식)", json.dumps(v, ensure_ascii=False, indent=1), key=key, height=140)
            try:
                nv = json.loads(raw)
            except Exception:
                st.caption("⚠️ JSON 형식이 맞지 않아 이전 값을 유지합니다.")
                nv = v
        if nv != v:
            b[k] = nv
            changed = True
    return changed


def ed_copy_md(plan: dict, x: dict) -> str:
    """섹션별 문구 원고 (디자이너·검수용)"""
    kit = plan.get("kit") or {}
    lines = [f"# {x.get('label','')} — PR 페이지 문구 원고", "",
             f"- 컨셉: {kit.get('concept_en','')} / {kit.get('verb','')} / 모티프: {kit.get('motif','')}",
             f"- 키워드: {' '.join(str(k) for k in (kit.get('keywords') or []))}",
             f"- 대구: {kit.get('antithesis','')}",
             f"- 스타일 팩: {ED_PACKS.get(plan.get('pack'), {}).get('name','')}", ""]
    def _flat(v, indent=""):
        if isinstance(v, str):
            return [f"{indent}{v}"] if v.strip() else []
        if isinstance(v, dict):
            out = []
            for k2, v2 in v.items():
                sub = _flat(v2, indent + "  ")
                if sub:
                    out.append(f"{indent}- {k2}:"); out += sub
            return out
        if isinstance(v, list):
            out = []
            for it in v:
                out += _flat(it, indent + "  ")
            return out
        return []
    shown = [b for b in (plan.get("blocks") or []) if not b.get("hidden") and not _ed_is_empty(b)]
    for i, b in enumerate(shown):
        lines.append(f"## {i + 1:02d}. {ED_BLOCK_SPECS.get(b.get('type'), (b.get('type'),))[0]}")
        for k, v in b.items():
            if k in ("type", "variant", "layout", "nav", "hidden") or str(k).startswith("_"):
                continue
            body = _flat(v, "  ")
            if body:
                lines.append(f"- **{k}**"); lines += body
        lines.append("")
    p = x.get("pass") or {}
    if p.get("name"):
        lines += ["## 구매 정보 (MD 입력값)", f"- 상품명: {p.get('name')}", f"- 구성: {(p.get('includes') or '').replace(chr(10), ', ')}",
                  f"- 정가/판매가/할인: {p.get('orig','')} / {p.get('price','')} / {p.get('disc','')}", ""]
    lines += ["## 유의사항"] + [f"- {t}" for t in (x.get("notice") or "").splitlines() if t.strip()]
    return "\n".join(lines)

def ed_package_zip(plan: dict, x: dict) -> bytes:
    import io, zipfile
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("01_시안_미리보기.html", ed_build_html(plan, x, export=True, img_mode="path"))
        z.writestr("02_CMS_삽입용_코드.txt", ed_build_html(plan, x, export=True, img_mode="placeholder", fragment=True))
        z.writestr("03_문구_원고.md", ed_copy_md(plan, x))
        for uri, name, desc in _ed_img_registry(x):
            m = re.match(r"data:image/(\w+);base64,(.+)", uri or "", re.S)
            if m:
                z.writestr(f"images/{name}.{'png' if m.group(1) == 'png' else 'jpg'}", base64.b64decode(m.group(2)))
        z.writestr("00_읽어주세요.txt",
                   "[실무 적용 순서]\n"
                   "1. 01_시안_미리보기.html 을 크롬으로 열어 MD 검수 (images 폴더와 같은 위치에 있어야 이미지가 보입니다)\n"
                   "2. 03_문구_원고.md 의 가격·날짜·수치를 최종 확인\n"
                   "3. 퍼블리싱: 02_CMS_삽입용_코드.txt 를 에디터 HTML(소스) 모드에 붙여넣고,\n"
                   "   [이미지 교체 목록] 주석에 적힌 자리표시 이미지(placehold.co)를 실제 CDN 이미지 주소로 바꿉니다.\n"
                   "   - CSS는 #dm-promo-wrap 안에서만 작동하므로 사이트 상단 메뉴·푸터에 영향을 주지 않습니다.\n"
                   "   - 에디터가 <style>·<link> 태그를 지우는 경우, 퍼블리셔에게 이 파일을 그대로 전달해 주세요.\n"
                   "4. images 폴더의 AI 이미지는 '방향 시안'입니다. 최종 사용 전 디자이너 보정 및 사내 검수\n"
                   "   - 강사 사진은 반드시 실제 촬영본 사용 (AI로 인물 생성 금지)\n"
                   "5. 관리자 '강좌 특징' 영역은 빌더의 📝 강좌 특징 HTML 모드로 별도 제작\n")
    return buf.getvalue()


def ed_review_items(plan: dict, x: dict) -> list:
    """[v16] 내보내기 전 검수 필요 항목: (등급, 내용)"""
    out = []
    p = x.get("pass") or {}
    shown = [b for b in plan.get("blocks") or [] if not b.get("hidden")]
    types = [b.get("type") for b in shown]
    if "pass_box" in types:
        if not (p.get("name") or p.get("price")):
            out.append(("⚠️", "구매 박스가 켜져 있지만 상품명·가격이 비어 있어요 → ② 구매·혜택 입력 (SB 모드가 아니면 자동으로 숨겨짐)"))
        if p.get("link") and not _ed_safe_url(p.get("link")):
            out.append(("⚠️", "구매 링크가 https:// 로 시작하지 않아 버튼에 넣지 않았어요"))
        elif not p.get("link"):
            out.append(("ℹ️", "구매 링크 미입력 → 버튼이 '구매 링크 입력 필요'로 표시돼요"))
        if p.get("price") and not p.get("orig"):
            out.append(("ℹ️", "정가가 비어 있어 할인 전 가격이 표시되지 않아요"))
    if "video" in types and not re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", x.get("video") or ""):
        out.append(("ℹ️", "OT 영상 링크가 없어요 → 실제 시안에선 영상 섹션이 숨겨지고, SB 모드에선 '영상 영역'으로 표시돼요"))
    if not x.get("photo"):
        out.append(("ℹ️", "강사 사진이 없어요 → 사이드바에 실제 사진(누끼 PNG)을 올리면 히어로·메시지 섹션에 들어가요"))
    if not (x.get("imgs") or {}).get("hero_bg"):
        out.append(("ℹ️", "히어로 배경 이미지가 없어요 → 🎨 AI 이미지에서 만들거나 업로드"))
    for i_, hit in ed_subject_report(plan):
        out.append(("⚠️", f"{i_ + 1:02d}번 섹션에 다른 과목 용어({', '.join(hit)})가 있어요 → '이 블록만 다시 쓰기'"))
    if "letter" in types:
        out.append(("⚠️", "강사 편지는 강사 본인의 말로 읽히는 글이에요 → 공개 전 강사 확인 필요"))
    blob = json.dumps(shown, ensure_ascii=False)
    if "입력]" in blob:
        out.append(("⚠️", "[○○ 입력] 자리표시가 남아 있는 섹션이 있어요"))
    for i, t, err in _ED_RENDER_ERRORS:
        out.append(("❌", f"{i + 1:02d}번 섹션({ED_BLOCK_SPECS.get(t, (t,))[0].split(' (')[0]}) 표시 오류: {err} → ④ 문구 편집에서 그 블록의 목록 칸(JSON) 형식을 확인하거나 '이 블록만 다시 쓰기'"))
    return out

def _ed_clear_widgets(*prefixes):
    """블록 순서·내용이 바뀌면 입력칸 위젯 상태를 지워 새 값이 보이게"""
    prefixes = prefixes or ("edf_", "edalt_", "edrq")
    for k in [k for k in st.session_state.keys() if str(k).startswith(prefixes)]:
        del st.session_state[k]

def render_editorial_mode():
    for k, v in _ED_DEFAULTS.items():
        if k not in st.session_state:
            st.session_state[k] = v
    S = st.session_state

    with st.sidebar:
        st.markdown('<div class="sec-hdr">🔑 Groq API</div>', unsafe_allow_html=True)
        if not S.api_key:
            _k = st.text_input("API Key", type="password", placeholder="gsk_...", key="ed_api_in")
            if _k:
                S.api_key = _k
        else:
            st.caption("✓ API 키 연결됨")
        st.markdown('<div class="sec-hdr">🖼 이미지</div>', unsafe_allow_html=True)
        ph = st.file_uploader("강사 사진 (누끼 PNG 권장)", type=["png", "jpg", "jpeg", "webp"], key="ed_photo_up")
        if ph is not None and S.get("_ed_ph_sig") != ph.name + str(ph.size):      # 새로 올렸을 때만 교체 (불러온 사진 유지)
            S.ed_photo = _ed_img_b64(ph); S["_ed_ph_sig"] = ph.name + str(ph.size)
        bks = st.file_uploader("교재·키비주얼 이미지 (여러 장)", type=["png", "jpg", "jpeg", "webp"],
                               accept_multiple_files=True, key="ed_books_up")
        _bsig = "|".join(f.name + str(f.size) for f in (bks or []))
        if bks and S.get("_ed_bk_sig") != _bsig:
            S.ed_books_img = [_ed_img_b64(f, 900) for f in bks]; S["_ed_bk_sig"] = _bsig
        if S.ed_photo or S.ed_books_img:
            st.caption(f"현재: 강사 사진 {'있음' if S.ed_photo else '없음'} · 교재 이미지 {len(S.ed_books_img or [])}장")
            if st.button("사진·교재 이미지 비우기", key="ed_img_clear"):
                S.ed_photo, S.ed_books_img = "", []
                st.rerun()
        st.markdown('<div class="sec-hdr">🎬 OT 영상</div>', unsafe_allow_html=True)
        S.ed_video = st.text_input("유튜브 링크", S.ed_video, placeholder="https://youtu.be/...", label_visibility="collapsed")
        st.markdown('<div class="sec-hdr">💾 저장 / 불러오기</div>', unsafe_allow_html=True)
        save = {k: S[k] for k in _ED_DEFAULTS}          # [v16] 강사 사진·교재 이미지까지 저장
        st.download_button("작업 파일 저장 (.json)", json.dumps(save, ensure_ascii=False, indent=1).encode("utf-8"),
                           file_name=f"시안형_{S.ed_label or '작업'}.json", mime="application/json", use_container_width=True)
        up = st.file_uploader("작업 파일 불러오기", type=["json"], key="ed_proj_up", label_visibility="collapsed")
        if up is not None and S.get("_ed_loaded") != up.name + str(up.size):
            try:
                for k, v in json.loads(up.getvalue().decode("utf-8")).items():
                    if k in _ED_DEFAULTS:
                        S[k] = v
                S["_ed_loaded"] = up.name + str(up.size)
                st.rerun()
            except Exception as e:
                st.error(f"불러오기 실패: {e}")

    st.markdown("### ✨ 시안형 PR 페이지")
    st.caption("강좌 정보만 넣으면 실제 대성마이맥 강좌 페이지 문법(키비주얼 히어로 → 철학·특징 → 커리큘럼 → 후기 → 구매 박스)으로 시안을 만듭니다. "
               "강사 누끼 사진을 올리면 히어로에 바로 들어가요.")
    L, R = st.columns([1, 1.6], gap="large")

    with L:
        with st.expander("① 강좌 정보", expanded=S.ed_plan is None):
            c1, c2 = st.columns(2)
            S.ed_inst = c1.text_input("강사명", S.ed_inst)
            S.ed_label = c2.text_input("강좌명 (워드마크)", S.ed_label, placeholder="예: Deviser, CONTACT")
            c3, c4 = st.columns(2)
            S.ed_subject = c3.text_input("과목", S.ed_subject)
            S.ed_target = c4.text_input("대상", S.ed_target)
            S["ed_tone"] = st.selectbox("카피 톤", list(ED_TONES), index=list(ED_TONES).index(S.get("ed_tone")) if S.get("ed_tone") in ED_TONES else 0,
                                        help="같은 강좌도 톤에 따라 제목·문장 스타일이 달라집니다. 바꾼 뒤 '구성 다시 짜기'를 누르세요.")
            S.ed_concept = st.text_input("컨셉 단어 (선택)", S.ed_concept,
                                         placeholder="비우면 AI가 강좌명에서 뽑음 · 예: 설계, 접점, 밸런스")
            S.ed_memo = st.text_area("기획 메모 · 원고", S.ed_memo, height=130,
                                     placeholder="강좌의 기획 의도, 차별점, 하고 싶은 말을 자유롭게. 비율·회차 같은 숫자는 여기 적은 것만 페이지에 들어갑니다.")
            S.ed_courses = st.text_area("강좌 라인업 (선택, 한 줄에 하나)", S.ed_courses, height=70,
                                        placeholder="The GUIDANCE (이론)\nCONTACT Blue (N제)\nBLITZ (실모)")
            S.ed_books = st.text_area("교재 정보 (선택)", S.ed_books, height=70,
                                      placeholder="통합과학1: 01 과학의 기초, 02 물질과 규칙성 …")
            st.caption("아래 칸은 입력한 그대로만 페이지에 들어가요. 비워 두면 해당 섹션이 숨겨집니다.")
            S.ed_career = st.text_area("강사 이력 (선택, 한 줄에 하나)", S.ed_career, height=80,
                                       placeholder="연세대 영어영문 학사·석사\n전 자사고 정교사\nEBSi 수능 영어 강사")
            S.ed_stats = st.text_area("숫자 실적 (선택, 한 줄에 '숫자 | 단위 | 설명')", S.ed_stats, height=80,
                                      placeholder="98 | % | 강의 만족도 (2027 수강생 설문)\n1 | 위 | 강남대성 영어 수강생 수")
            S.ed_reviews = st.text_area("실제 수강후기 (선택, 한 줄에 '강좌 | 이름 | 후기')", S.ed_reviews, height=90,
                                        placeholder="[2027] SURFING STARTER | 김*연 | 지문 끝까지 읽어 본 게 처음이었어요. …")
            S.ed_open_date = st.text_input("오픈일 (선택 — 티저 히어로에 표시)", S.ed_open_date, placeholder="예: 12.07 (월) OPEN")
        with st.expander("② 구매 · 혜택 (입력값 그대로 표시)", expanded=False):
            S.ed_pass_name = st.text_input("상품명", S.ed_pass_name, placeholder="예: 홍준용 Deviser 교재패스 (총 7권)")
            S.ed_pass_inc = st.text_area("구성 (한 줄에 하나)", S.ed_pass_inc, height=80)
            c5, c6, c7 = st.columns(3)
            S.ed_pass_orig = c5.text_input("정가", S.ed_pass_orig, placeholder="169,000원")
            S.ed_pass_price = c6.text_input("판매가", S.ed_pass_price, placeholder="152,100원")
            S.ed_pass_disc = c7.text_input("할인 표시", S.ed_pass_disc, placeholder="10%")
            S.ed_pass_link = st.text_input("구매 링크", S.ed_pass_link)
            S.ed_pass_note = st.text_input("구매 안내 문구", S.ed_pass_note, placeholder="※ 교재패스 구매 후 교재 신청까지 완료해야 배송됩니다.")
            S.ed_benefit = st.text_area("혜택·이벤트 (기간·대상·내용)", S.ed_benefit, height=70)
            S.ed_notice = st.text_area("유의사항 (한 줄에 하나)", S.ed_notice or DEFAULT_NOTICE, height=90)

        S.ed_full = st.checkbox("모든 섹션을 먼저 펼쳐 놓고, 순서·표시는 내가 고르기", value=S.ed_full, key="ed_full_ck",
                                help="켜면 블록 라이브러리의 섹션을 전부 작성해 둡니다. 아래 '③ 순서 · 표시'에서 ▲▼로 순서를 바꾸고 👁로 뺄 섹션을 숨기세요. "
                                     "끄면 AI가 6~9개를 골라 구성합니다.")
        b1, b2 = st.columns(2)
        gen = b1.button("✨ 페이지 만들기" if S.ed_plan is None else "🔀 구성 다시 짜기", type="primary", use_container_width=True)
        restyle = b2.button("🎨 스타일만 바꾸기", use_container_width=True, disabled=S.ed_plan is None)
        if gen:
            if not S.ed_label.strip():
                st.warning("강좌명을 입력해주세요.")
            elif not S.api_key:
                st.warning("사이드바에 API 키를 입력해주세요.")
            else:
                avoid = ""
                if S.ed_plan:
                    avoid = "이전 구성: " + " → ".join(b.get("type", "") for b in S.ed_plan.get("blocks", [])) + \
                            f" / 이전 컨셉: {S.ed_plan.get('kit', {}).get('verb', '')}"
                with st.spinner("컨셉을 정하고 섹션을 쓰는 중... 핵심 문구는 후보 3개씩 써서 고릅니다 (1~2분)"):
                    try:
                        S.ed_plan = ed_generate_full(avoid) if S.ed_full else ed_generate_plan(avoid)
                        _ed_clear_widgets()
                        st.rerun()
                    except Exception as e:
                        st.error(f"생성 실패: {e}")
        if restyle and S.ed_plan:
            S.ed_plan = ed_restyle(S.ed_plan)
            _ed_clear_widgets("edf_")
            st.rerun()

        plan = S.ed_plan
        if plan:
            _model_quality_note()
            kit = plan.get("kit") or {}
            st.markdown(f"**컨셉 키트** · {kit.get('concept_en','')} / {kit.get('verb','')} / "
                        f"{' '.join(str(k) for k in (kit.get('keywords') or []))}")
            if kit.get("antithesis"):
                st.caption(f"대구: {kit['antithesis']}")
            th_keys = [""] + list(ED_THEMES)
            newth = st.selectbox("디자인 테마 — ◆ 마이맥 런칭형(추천) · ★ 에디토리얼 · 그 외 예전 테마", th_keys,
                                 index=th_keys.index(plan.get("theme") or "") if (plan.get("theme") or "") in th_keys else 0,
                                 format_func=lambda k: ED_THEMES[k]["name"] if k else "테마 없음 (스타일 팩 자유 선택)",
                                 help="실제 PR 페이지처럼 한 페이지를 하나의 분위기로 통일합니다. '스타일만 바꾸기'를 누르면 다른 테마로 바뀌어요.")
            if newth != (plan.get("theme") or ""):
                plan["theme"] = newth or None
                if newth:
                    plan["pack"] = ED_THEMES[newth]["pack"]
                    S["_ed_theme_cur"] = newth
                    for _b in plan["blocks"]:
                        if _b.get("type") == "hero":
                            _b["variant"] = None
                    plan["blocks"] = _ed_freshen(plan["blocks"])
                _ed_clear_widgets("edf_")
                st.rerun()
            _adv = st.expander("세부 스타일 (고급 — 보통은 건드리지 않아도 돼요)", expanded=False)
            pk_keys = list(ED_PACKS)
            newpk = _adv.selectbox("스타일 팩", pk_keys, index=pk_keys.index(plan.get("pack", "noir_navy")),
                                 format_func=lambda k: ED_PACKS[k]["name"])
            if newpk != plan.get("pack"):
                plan["pack"] = newpk
                st.rerun()
            _hopts = ["팩 기본", "고딕 (Pretendard)", "명조 (Noto Serif KR)"]
            _hcur = {"sans": 1, "serif": 2}.get(plan.get("head"), 0)
            _hsel = _adv.radio("한글 제목 서체", _hopts, index=_hcur, horizontal=True, key="ed_head_rd",
                             help="본문·버튼은 항상 Pretendard입니다. 명조는 큰 제목에만 들어가요.")
            _hval = {1: "sans", 2: "serif"}.get(_hopts.index(_hsel))
            if _hval != plan.get("head"):
                plan["head"] = _hval
                st.rerun()
            deco = _adv.checkbox("섹션 장식 (아웃라인 영문 · 컨셉 모티프 그래픽)", value=plan.get("deco", False), key="ed_deco_ck")
            if deco != plan.get("deco", False):
                plan["deco"] = deco
                st.rerun()
            _mrep = ed_metaphor_report(plan)
            if sum(_mrep.values()) > 5:
                st.warning(f"설명 문구에 비유가 {sum(_mrep.values())}번 쓰였어요. AI 티가 날 수 있으니 해당 블록을 '이 블록만 다시 쓰기'로 평이하게 바꿔보세요.")
            # ── [v12] AI 이미지 ─────────────────────────────
            with st.expander("🎨 AI 이미지 — 히어로 배경 · 키 비주얼 · 텍스처", expanded=not S.ed_imgs):
                st.caption("컨셉에 맞는 이미지를 만들어 히어로·섹션에 자동으로 넣습니다. 사람 얼굴·글자·로고는 넣지 않아요 (강사 사진은 실제 사진을 사이드바에 올려주세요).")
                prov_opts = {"gemini": "Gemini (Nano Banana)", "openai": "OpenAI (GPT Image)", "manual": "직접 만들기 (프롬프트 복사 → 앱에서 생성 → 업로드)"}
                S.ed_img_provider = st.radio("생성 방식", list(prov_opts), index=list(prov_opts).index(S.ed_img_provider),
                                             format_func=lambda k: prov_opts[k], key="ed_prov")
                if S.ed_img_provider == "gemini" and not _secret("GEMINI_API_KEY"):
                    S["gemini_key"] = st.text_input("Gemini API 키", S.get("gemini_key", ""), type="password",
                                                    help="Google AI Studio(aistudio.google.com) → Get API key")
                if S.ed_img_provider == "openai" and not _secret("OPENAI_API_KEY"):
                    S["openai_key"] = st.text_input("OpenAI API 키", S.get("openai_key", ""), type="password",
                                                    help="platform.openai.com → API keys (결제 등록 필요)")
                if st.button("✍️ 컨셉으로 이미지 프롬프트 자동 작성", use_container_width=True):
                    with st.spinner("아트 디렉션 프롬프트 작성 중..."):
                        S.ed_img_prompts = img_prompts_auto(plan)
                        for k in IMG_SLOTS:
                            S.pop(f"ed_ip_{k}", None)
                        st.rerun()
                if not S.ed_img_prompts:
                    S.ed_img_prompts = img_prompts_template(plan)
                gen_all = (S.ed_img_provider != "manual") and st.button("⚡ 3장 한 번에 생성", type="primary", use_container_width=True)
                for slot, meta in IMG_SLOTS.items():
                    st.markdown(f"**{meta['label']}** · {meta['ar']}  \n<small>{meta['help']}</small>", unsafe_allow_html=True)
                    S.ed_img_prompts[slot] = st.text_area("프롬프트", S.ed_img_prompts.get(slot, ""), height=90,
                                                          key=f"ed_ip_{slot}", label_visibility="collapsed")
                    c_a, c_b = st.columns([1, 1])
                    if S.ed_img_provider != "manual":
                        do = c_a.button("생성", key=f"ed_gen_{slot}", use_container_width=True)
                    else:
                        do = False
                        c_a.caption("위 프롬프트를 복사해 Gemini·ChatGPT 앱에 붙여넣고, 만든 이미지를 오른쪽에 올리세요.")
                    upf = c_b.file_uploader("업로드", type=["png", "jpg", "jpeg", "webp"], key=f"ed_up_{slot}",
                                            label_visibility="collapsed")
                    if upf is not None and S.get(f"_ed_up_sig_{slot}") != upf.name + str(upf.size):
                        S.ed_imgs[slot] = _img_to_datauri(upf.getvalue(), keep_png=(slot == "key_visual"))
                        S[f"_ed_up_sig_{slot}"] = upf.name + str(upf.size)
                    if do or gen_all:
                        with st.spinner(f"{meta['label']} 생성 중... (20~60초)"):
                            try:
                                S.ed_imgs[slot] = img_generate(S.ed_img_provider, S.ed_img_prompts[slot], slot)
                            except Exception as e:
                                st.error(f"{meta['label']} 실패: {e}")
                    if S.ed_imgs.get(slot):
                        st.image(S.ed_imgs[slot], use_container_width=True)
                        if st.button("이 이미지 빼기", key=f"ed_rm_{slot}"):
                            S.ed_imgs.pop(slot, None)
                            st.rerun()
                    st.markdown("---")

            # ── [v14] ③ 순서 · 표시 — 한눈에 보고 ▲▼👁 로 고르기 ─────────
            st.markdown("**③ 순서 · 표시** — ▲▼ 순서 바꾸기 · 👁 페이지에 넣기/빼기 · 🗑 목록에서 삭제")
            st.caption("숨긴 섹션도 문구는 남아 있어서 언제든 다시 켤 수 있어요. 미리보기에는 켜진 섹션만 나옵니다.")
            nb_ = len(plan["blocks"])
            for i, b in enumerate(list(plan["blocks"])):
                label = ED_BLOCK_SPECS.get(b.get("type"), (b.get("type"),))[0]
                hid = bool(b.get("hidden"))
                empty = _ed_is_empty(b) and b.get("type") not in ("hero", "pass_box", "video") and b.get("type") not in ED_DATA_BLOCKS
                note = f" · ⚠️ {b['_needs']} 필요" if b.get("_needs") and empty else (" · 문구 없음" if empty else "")
                r0, r1, r2, r3, r4 = st.columns([5.2, .8, .8, .9, .8])
                r0.markdown(f"<div style='padding-top:6px;font-size:14px;{'color:#9aa3ad;text-decoration:line-through' if hid else ''}'>"
                            f"<b>{i + 1:02d}</b>&nbsp; {_ehtml.escape(label.split(' (')[0])}<span style='color:#c27a00;font-size:12px'>{_ehtml.escape(note)}</span></div>",
                            unsafe_allow_html=True)
                if r1.button("▲", key=f"edup{i}", disabled=i <= 1, use_container_width=True):
                    plan["blocks"][i - 1], plan["blocks"][i] = plan["blocks"][i], plan["blocks"][i - 1]
                    _ed_clear_widgets(); st.rerun()
                if r2.button("▼", key=f"eddn{i}", disabled=i == 0 or i >= nb_ - 1, use_container_width=True):
                    plan["blocks"][i + 1], plan["blocks"][i] = plan["blocks"][i], plan["blocks"][i + 1]
                    _ed_clear_widgets(); st.rerun()
                if r3.button("🙈" if not hid else "👁", key=f"edhide{i}", disabled=i == 0, use_container_width=True,
                             help="페이지에서 빼기" if not hid else "페이지에 넣기"):
                    b["hidden"] = not hid
                    st.rerun()
                if r4.button("🗑", key=f"eddel{i}", disabled=i == 0, use_container_width=True, help="목록에서 삭제"):
                    plan["blocks"].pop(i)
                    _ed_clear_widgets(); st.rerun()
            w1, w2 = st.columns(2)
            if w1.button("💡 핵심 문구 다시 고르기 (후보 3개씩)", use_container_width=True,
                         help="켜진 섹션의 히어로·제목·선언 문구를 각각 3가지 각도로 다시 써서 가장 좋은 것으로 바꿉니다."):
                with st.spinner("문구마다 후보 3개를 쓰고 고르는 중..."):
                    S.ed_plan = ed_copy_workshop(plan)
                    _ed_clear_widgets(); st.rerun()
            if w2.button("👁 숨긴 섹션 모두 켜기", use_container_width=True):
                for b in plan["blocks"]:
                    if not (_ed_is_empty(b) and b.get("type") not in ("hero", "pass_box", "video")):
                        b["hidden"] = False
                st.rerun()

            st.markdown("**④ 문구 편집** — 💡 후보 바꾸기 · 직접 수정 · 이 블록만 다시 쓰기")
            _needs_now = ed_block_needs()
            waiting = [(i, b) for i, b in enumerate(plan["blocks"]) if b.get("_needs") and _ed_is_empty(b)]
            for i, b in enumerate(list(plan["blocks"])):
                if b.get("_needs") and _ed_is_empty(b):
                    continue          # 아래 '정보가 필요한 섹션'에 모아서 보여줌
                label = ED_BLOCK_SPECS.get(b.get("type"), (b.get("type"),))[0]
                with st.expander(f"{i + 1:02d}. {label}{'  (숨김)' if b.get('hidden') else ''}", expanded=False):
                    if _ed_field_editor(b, i):
                        pass
                    rq = st.text_input("이 블록 다시 쓰기 요청 (선택)", key=f"edrq{i}", placeholder="예: 더 짧게 / 키워드를 '각도'로")
                    if st.button("✍️ 이 블록만 다시 쓰기", key=f"edrg{i}", use_container_width=True):
                        with st.spinner("다시 쓰는 중... (후보 3개 중 고르기 포함)"):
                            try:
                                plan["blocks"][i] = ed_regen_block(plan, i, rq or ("이 블록을 새로 작성" if _ed_is_empty(b) else ""))
                                _ed_clear_widgets(f"edf_{i}_", f"edalt_{i}_")
                                st.rerun()
                            except Exception as e:
                                st.error(f"실패: {e}")
            if waiting:
                with st.expander(f"⚠️ 정보가 더 있어야 쓸 수 있는 섹션 {len(waiting)}개 — 이 강좌에 해당 없으면 그냥 두세요", expanded=False):
                    st.caption("내용을 지어내지 않도록, 필요한 정보가 입력될 때까지 비워 둔 섹션이에요. 숨김 상태라 페이지에는 나오지 않습니다. "
                               "정보를 적은 뒤 '✍️ 채우기'를 누르면 문구가 써지고 페이지에 켜져요.")
                    for i, b in waiting:
                        label = ED_BLOCK_SPECS.get(b.get("type"), (b.get("type"),))[0].split(" (")[0]
                        miss = _needs_now.get(b.get("type"), "")
                        cA, cB = st.columns([3, 1])
                        cA.markdown(f"**{i + 1:02d}. {label}**  \n<small>{'✅ 정보 입력됨 — 채우기를 누르세요' if not miss else ED_NEEDS_HELP.get(b.get('type'), b['_needs'])}</small>",
                                    unsafe_allow_html=True)
                        if cB.button("✍️ 채우기", key=f"edfill{i}", use_container_width=True, disabled=bool(miss),
                                     help="필요한 정보를 먼저 입력해야 눌러져요" if miss else None):
                            with st.spinner("작성 중..."):
                                try:
                                    plan["blocks"][i] = ed_regen_block(plan, i, "이 블록을 새로 작성")
                                    _ed_clear_widgets(f"edf_{i}_", f"edalt_{i}_")
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"실패: {e}")
            add_opts = [t for t in ED_BLOCK_SPECS if t != "hero"]
            a1, a2 = st.columns([2, 1])
            add_t = a1.selectbox("블록 추가", add_opts, format_func=lambda t: ED_BLOCK_SPECS[t][0], label_visibility="collapsed")
            if a2.button("➕ 추가", use_container_width=True):
                with st.spinner("새 블록 작성 중..."):
                    try:
                        plan["blocks"].append({"type": add_t})
                        plan["blocks"][-1] = ed_regen_block(plan, len(plan["blocks"]) - 1, "이 블록을 새로 작성")
                    except Exception as e:
                        plan["blocks"].pop()
                        st.error(f"실패: {e}")
                    st.rerun()

    with R:
        if not S.ed_plan:
            st.info("왼쪽에 강좌 정보를 넣고 '✨ 페이지 만들기'를 누르면 여기에 시안이 나타납니다.\n\n"
                    "· 강사 사진(누끼)과 교재 이미지를 사이드바에 올리면 히어로·교재 섹션에 들어갑니다.\n"
                    "· 가격·혜택·비율 같은 숫자는 입력한 값만 쓰입니다.")
            return
        t1, t2 = st.columns(2)
        _sb = t1.toggle("🧩 SB 모드 (섹션 번호표 · 빈 자리 표시)", value=bool(S.ed_plan.get("sb")), key="ed_sb_tg",
                        help="스토리보드 그릴 때 켜세요. 섹션마다 S01·S02 번호와 레이아웃 이름이 붙고, 영상·구매 정보가 없어도 자리가 표시됩니다.")
        _fx = t2.toggle("✨ 스크롤 효과", value=S.ed_plan.get("fx", True), key="ed_fx_tg",
                        help="스크롤하면 섹션이 떠오르는 효과, 진행 바, 카드 호버, 흐르는 키워드 띠")
        if _sb != bool(S.ed_plan.get("sb")) or _fx != S.ed_plan.get("fx", True):
            S.ed_plan["sb"], S.ed_plan["fx"] = _sb, _fx
            st.rerun()
        html_out = ed_build_html(S.ed_plan, _ed_ctx())
        _rv = ed_review_items(S.ed_plan, _ed_ctx())
        if _rv:
            with st.expander(f"🔎 검수 필요 항목 {len(_rv)}개", expanded=any(g in ("❌", "⚠️") for g, _ in _rv)):
                for g, t in _rv:
                    st.markdown(f"{g} {t}")
        d1, d2, d3, d4 = st.columns([1.15, 1.25, 1.2, .9])
        _ctx = _ed_ctx()
        d1.download_button("📋 CMS 삽입용 코드", ed_build_html(S.ed_plan, _ctx, export=True, img_mode="placeholder", fragment=True).encode("utf-8"),
                           file_name=f"{S.ed_label or 'PR'}_CMS삽입용.txt", mime="text/plain", type="primary", use_container_width=True,
                           help="<html>·<body> 없이 본문 코드만. CSS는 #dm-promo-wrap 안에서만 작동하고, 이미지는 자리표시(placehold.co) + 교체 주석으로 들어가 용량이 가볍습니다.")
        d2.download_button("📦 실무 전달 패키지", ed_package_zip(S.ed_plan, _ctx),
                           file_name=f"{S.ed_label or 'PR'}_전달패키지.zip", mime="application/zip", use_container_width=True,
                           help="미리보기 HTML(images 폴더 경로) + CMS 코드 + 이미지 원본 + 문구 원고 + 퍼블리싱 안내")
        d3.download_button("⬇️ 미리보기 HTML", ed_build_html(S.ed_plan, _ctx, export=True).encode("utf-8"),
                           file_name=f"{S.ed_label or 'PR'}_미리보기.html", mime="text/html", use_container_width=True,
                           help="이미지까지 파일 하나에 들어 있어 용량이 큽니다. 카톡·메일로 시안 공유할 때만 쓰세요.")
        vw = d4.radio("화면", ["PC", "모바일"], horizontal=True, label_visibility="collapsed", key="ed_vw")
        if hasattr(st, "iframe"):
            st.iframe(html_out, height=1100, width=390 if vw == "모바일" else "stretch")
        else:
            import streamlit.components.v1 as components
            components.html(html_out, height=1100, width=390 if vw == "모바일" else None, scrolling=True)



# ══════════════════════════════════════════════════════════════════════
# [v24] 🛠 PR 페이지 빌더 Studio — 단계별 작업 화면
#   STEP 01 프로젝트 설정 → 02 이미지·자료 → 03 페이지 구조 → 04 디자인·문구 → 05 검수 → 06 출력
#   · 화면: 상단 고정 바(프로젝트·저장 상태·실행 취소/다시 실행·화면 크기·SB·HTML)
#           좌측(작업 단계·섹션 목록) / 가운데(실시간 미리보기) / 우측(선택한 단계·섹션 편집)
#   · 엔진은 기존 ✨ 시안형(ed_*) 함수를 그대로 사용 — AI 문구·이미지·HTML·SB·패키지 기능 유지
# ══════════════════════════════════════════════════════════════════════
import copy as _copy
import hashlib as _hashlib
import os as _os
from pathlib import Path as _Path
import streamlit.components.v1 as _components
try:
    from streamlit_sortables import sort_items as _sort_items      # requirements.txt: streamlit-sortables
except Exception:
    _sort_items = None

ST_STEPS = ["01 강좌 정보 · 한 번에 만들기", "02 이미지 · 자료", "03 페이지 구조", "04 디자인 · 문구", "05 검수", "06 출력"]
ST_TABS = ["히어로", "테마", "섹션 편집"]

# 섹션 라이브러리: 키 → (이름, 블록 type, 설명)
ST_LIBRARY = {
    "hero": ("메인 히어로", "hero", "강사·강좌 정체성이 한눈에 보이는 첫 화면"),
    "prologue": ("핵심 컨셉 · 강좌 선언", "prologue", "왜 이 강좌인가 — 컨셉과 출발점"),
    "message": ("핵심 메시지", "statement", "섹션 사이 큰 한 문장"),
    "problem": ("학생의 고민 · 문제 제기", "cascade", "학생이 실제로 겪는 고민 → 강좌의 해결"),
    "solution": ("강좌의 해결 방법", "points", "어떻게 가르치는가 — 포인트 3개"),
    "philosophy": ("강사 강의 철학", "quote", "강사만의 학습 방법·철학"),
    "features": ("강좌 핵심 특징", "three_col", "무엇이 다른가 — 특징 3개"),
    "curriculum": ("커리큘럼 · 강좌별 상세", "course_stages", "강좌 라인업을 단계별 표로"),
    "roadmap": ("학습 로드맵", "flow", "단계별 학습 흐름"),
    "lineup": ("강좌 라인업", "index_tiles", "강좌 목록 타일 (3개 이상)"),
    "video": ("OT 영상", "video", "유튜브 OT 영상"),
    "books": ("교재 소개", "lineup", "교재 표지·구성"),
    "book_detail": ("교재 구성", "combo", "교재 A + B 구성"),
    "reviews": ("수강 후기", "reviews", "입력한 실제 후기만"),
    "career": ("강사 이력 · 성과", "credentials", "입력한 이력만"),
    "stats": ("숫자 실적", "stats", "출처가 있는 숫자만"),
    "target": ("수강 대상", "target", "이런 학생에게 추천"),
    "purchase": ("구매 · 혜택", "pass_box", "상품·가격·구매 버튼"),
    "benefit": ("이벤트 · 혜택 안내", "benefit", "기간·대상·혜택 표"),
    "faq": ("FAQ", "faq", "입력한 질문·답"),
    "letter": ("강사 메시지 (편지)", "letter", "강사 확인 필요"),
    "marquee": ("키워드 띠", "marquee", "흐르는 키워드"),
    "cta": ("수강신청 CTA", "closing", "마지막 선언 + 버튼"),
    "notice": ("유의사항", "notice", "입력한 유의사항 그대로"),
}
ST_TYPE_NAME = {}
for _k, (_n, _t, _d) in ST_LIBRARY.items():
    ST_TYPE_NAME.setdefault(_t, _n)
ST_TYPE_NAME.update({"manifesto": "강사 메시지 (선언)", "orbit": "강점 배지", "balance": "비율 밸런스", "feature_stat": "구성 수치",
                     "quick_nav": "바로가기 카드", "statement": "핵심 메시지"})

ST_PURPOSES = {
    "신규 커리큘럼": ("연간 커리큘럼을 처음 공개하는 페이지",
                  ["hero", "prologue", "problem", "solution", "philosophy", "roadmap", "curriculum", "video", "books", "reviews", "purchase", "cta", "notice"]),
    "신규 강좌 런칭": ("새 강좌 하나를 알리는 페이지",
                   ["hero", "message", "problem", "solution", "features", "roadmap", "career", "video", "target", "reviews", "purchase", "cta", "notice"]),
    "교재 및 교재패스 판매": ("교재·교재패스 판매 페이지",
                       ["hero", "message", "books", "book_detail", "features", "target", "reviews", "purchase", "benefit", "faq", "cta", "notice"]),
    "이벤트 및 프로모션": ("기간 한정 이벤트·할인 페이지",
                     ["hero", "message", "benefit", "purchase", "target", "faq", "cta", "notice"]),
    "강사 브랜딩": ("강사의 철학과 신뢰를 보여주는 페이지",
               ["hero", "prologue", "philosophy", "career", "stats", "lineup", "video", "reviews", "letter", "cta", "notice"]),
    "자유 기획": ("필요한 섹션만 골라 만드는 페이지", ["hero", "message", "features", "cta", "notice"]),
}
ST_PURPOSE_HERO = {"신규 커리큘럼": "kv_split", "신규 강좌 런칭": "kv_photo", "교재 및 교재패스 판매": "kv_book",
                   "이벤트 및 프로모션": "kv_type", "강사 브랜딩": "kv_photo", "자유 기획": "kv_logo"}
ST_PURPOSE_NEED = {   # 목적별 필수 섹션(라이브러리 키)
    "신규 커리큘럼": ["hero", "curriculum", "cta"], "신규 강좌 런칭": ["hero", "solution", "cta"],
    "교재 및 교재패스 판매": ["hero", "books", "purchase"], "이벤트 및 프로모션": ["hero", "benefit", "cta"],
    "강사 브랜딩": ["hero", "career", "cta"], "자유 기획": ["hero"],
}

ST_ASSET_KINDS = {
    "person": ("강사 누끼", "메인 히어로 · 강사 이력 · 마지막 CTA", True),
    "bg": ("KV · 배경 이미지", "완성된 KV(일러스트·캐릭터 포함)도 그대로 — 'KV 이미지형' 히어로 · 마지막 CTA 배경", False),
    "book": ("교재 표지", "교재 소개 · 구매 박스 · 교재 중심 히어로", True),
    "book_detail": ("교재 상세", "교재 구성 · 교재 소개 섹션 아래 이미지", False),
    "lecture": ("수업 이미지", "강좌 핵심 특징 · 커리큘럼 · 강의 철학 섹션 아래 이미지", False),
    "etc": ("기타 이미지", "원하는 섹션 아래 이미지 띠", False),
}
ST_ASSET_FOR_TYPE = {"hero": ("person", "bg", "book"), "credentials": ("person",), "closing": ("person", "bg"),
                     "lineup": ("book", "book_detail"), "pass_box": ("book",), "combo": ("book_detail", "book", "etc")}

ED_FIELD_LABELS.update({"worry": "학생의 고민", "fix": "해결 방법", "tag": "해결 라벨", "keyword": "키워드", "desc": "설명",
                        "name": "이름", "small": "작은 설명", "q": "질문", "a": "답", "chapter": "챕터 라벨", "tiles": "타일"})

ST_TEXT_KEYS = ["st_name", "st_purpose", "target_year", "ed_inst", "ed_label", "ed_subject", "ed_target", "ed_concept", "ed_intent",
                "ed_memo", "ed_courses", "ed_books", "ed_pass_name", "ed_pass_inc", "ed_pass_orig", "ed_pass_price", "ed_pass_disc",
                "ed_pass_link", "ed_pass_note", "ed_benefit", "ed_video", "ed_notice", "ed_tone", "ed_career", "ed_stats",
                "ed_reviews", "ed_open_date", "ed_faq"]
ST_DEFAULTS = {"st_name": "", "st_purpose": "신규 강좌 런칭", "ed_intent": "", "ed_faq": "", "st_assets": [], "st_versions": [],
               "st_step": ST_STEPS[0], "st_tab": ST_TABS[0], "st_sel": 0, "st_device": "PC", "st_left": True, "st_right": True,
               "_st_rev": 0, "_st_fv": {}, "_st_hist": [], "_st_hi": -1, "_st_pool": {}, "_st_saved_at": "", "_st_save_err": "",
               "st_pid": "", "_st_compare": False}

def _st_dir() -> _Path:
    for cand in (_os.environ.get("PR_PROJECT_DIR"), str(_Path(__file__).resolve().parent / "pr_projects") if "__file__" in globals() else None,
                 "/tmp/pr_projects"):
        if not cand:
            continue
        try:
            d = _Path(cand); d.mkdir(parents=True, exist_ok=True)
            (d / ".w").write_text("ok"); return d
        except Exception:
            continue
    return _Path("/tmp")

def _st_now() -> str:
    return _dt.datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S")

def st_init():
    S = st.session_state
    for k, v in _ED_DEFAULTS.items():
        S.setdefault(k, _copy.deepcopy(v))
    for k, v in ST_DEFAULTS.items():
        S.setdefault(k, _copy.deepcopy(v))
    S.setdefault("target_year", default_target_year())
    if not S.get("api_key") and _secret("GROQ_API_KEY"):
        S["api_key"] = _secret("GROQ_API_KEY")
    if not S.st_pid:
        S.st_pid = _hashlib.sha1(_st_now().encode() + str(random.random()).encode()).hexdigest()[:10]
    # 예전 시안형 작업(ed_photo·ed_books_img·ed_imgs)을 자료함으로 옮기기
    if not S.get("_st_migrated"):
        S["_st_migrated"] = True
        _st_migrate_images()

def _st_migrate_images():
    S = st.session_state
    have = {a["data"] for a in S.st_assets}
    if S.get("ed_photo") and S.ed_photo not in have:
        S.st_assets.append(_st_asset_from_uri(S.ed_photo, "기존 강사 사진", "person"))
    for k, u in enumerate(S.get("ed_books_img") or []):
        if u and u not in have:
            S.st_assets.append(_st_asset_from_uri(u, f"기존 교재 이미지 {k + 1}", "book"))
    hb = (S.get("ed_imgs") or {}).get("hero_bg")
    if hb and hb not in have:
        S.st_assets.append(_st_asset_from_uri(hb, "기존 히어로 배경", "bg"))

# ── 자료함 ────────────────────────────────────────────────
def _st_img_dims(uri: str):
    try:
        from PIL import Image
        import io
        raw = base64.b64decode(uri.split(",", 1)[1])
        im = Image.open(io.BytesIO(raw))
        return im.width, im.height, len(raw) // 1024
    except Exception:
        return 0, 0, 0

def _st_asset_from_uri(uri: str, name: str, kind: str) -> dict:
    w, h, kb = _st_img_dims(uri)
    return {"id": _hashlib.sha1(uri[-4000:].encode()).hexdigest()[:10], "kind": kind, "name": name, "w": w, "h": h, "kb": kb,
            "data": uri, "main": False, "at": _st_now()}

def st_asset_add(raw: bytes, name: str, kind: str) -> dict:
    max_w = 1800 if kind == "bg" else 1400
    uri = _img_to_datauri(raw, max_w=max_w, keep_png=kind in ("person", "book", "etc"))
    a = _st_asset_from_uri(uri, name, kind)
    S = st.session_state
    if not any(x_["id"] == a["id"] for x_ in S.st_assets):
        if kind in ("person", "bg") and not any(x_["kind"] == kind for x_ in S.st_assets):
            a["main"] = True
        S.st_assets.append(a)
    return a

def st_sync_assets():
    """자료함 → 페이지 엔진 입력(강사 사진·교재 이미지·히어로 배경)"""
    S = st.session_state
    A = S.st_assets
    for a in A:
        S._st_pool[a["id"]] = a
    def main_of(kind):
        lst = [a for a in A if a["kind"] == kind]
        return (next((a for a in lst if a.get("main")), None) or (lst[0] if lst else None))
    p = main_of("person")
    S.ed_photo = p["data"] if p else ""
    S.ed_books_img = [a["data"] for a in A if a["kind"] == "book"]
    bg = main_of("bg")
    imgs = dict(S.get("ed_imgs") or {})
    if bg:
        imgs["hero_bg"] = bg["data"]
    else:
        imgs.pop("hero_bg", None)
    S.ed_imgs = imgs

def st_asset_usage(plan) -> dict:
    """자료 id → 이 페이지에서 쓰이는 섹션 이름 목록"""
    S = st.session_state
    use = {}
    if not plan:
        return use
    A = S.st_assets
    person = next((a for a in A if a["kind"] == "person" and a.get("main")), None) or next((a for a in A if a["kind"] == "person"), None)
    bg = next((a for a in A if a["kind"] == "bg" and a.get("main")), None) or next((a for a in A if a["kind"] == "bg"), None)
    books = [a for a in A if a["kind"] == "book"]
    def add(a, where):
        if a:
            use.setdefault(a["id"], [])
            if where not in use[a["id"]]:
                use[a["id"]].append(where)
    for i, b in enumerate(plan.get("blocks") or []):
        if b.get("hidden"):
            continue
        t, nm = b.get("type"), st_block_name(b)
        if b.get("_img"):
            add(next((a for a in A if a["id"] == b["_img"]), None), nm)
            continue
        if t == "hero":
            v = b.get("variant")
            if v in ("kv_photo", "kv_split", "kv_duo", "kv_stack") or (v == "kv_immersive" and not bg):
                add(person, nm)
            if v in ("kv_book", "kv_duo") or (v == "kv_split" and not person):
                for a in books[:3]:
                    add(a, nm)
            add(bg, nm)
        elif t in ("credentials", "closing"):
            add(person, nm)
            if t == "closing":
                add(bg, nm)
        elif t == "lineup":
            for a in books[:5]:
                add(a, nm)
        elif t == "pass_box":
            for a in books[:4]:
                add(a, nm)
    return use

# ── 블록 이름 · 기본 틀 ────────────────────────────────────
def st_block_name(b: dict) -> str:
    if b.get("_lib") in ST_LIBRARY:
        return ST_LIBRARY[b["_lib"]][0]
    return ST_TYPE_NAME.get(b.get("type")) or ED_BLOCK_SPECS.get(b.get("type"), (b.get("type", "섹션"),))[0].split(" (")[0]

def _st_lines(key: str) -> list:
    return [t.strip() for t in str(st.session_state.get(key) or "").splitlines() if t.strip()]

def st_block_template(lib: str) -> dict:
    """빈 섹션 틀 — [ ] 안 문구는 자리표시 (검수에서 걸러짐 · AI 채우기나 직접 입력으로 교체)"""
    S = st.session_state
    name, t, _ = ST_LIBRARY[lib]
    b = {"type": t, "_lib": lib, "_draft": True, "nav": name.split(" ·")[0].split(" (")[0]}
    P = lambda s: f"[{s}]"
    if t == "hero":
        b = {"type": "hero", "_lib": lib, "_draft": True, "variant": ST_PURPOSE_HERO.get(S.st_purpose, "kv_split"),
             "wordmark": S.ed_label, "kicker": "", "slogan": P("슬로건 앞 구절") + " / " + P("슬로건 뒤 구절"),
             "en_line": "", "sub": S.get("ed_intent") or P("히어로 한 줄 설명")}
    elif t == "statement":
        b.update(line=P("핵심 메시지 한 문장"), sub=P("받쳐 주는 한 줄"))
        b.pop("nav", None)
    elif t == "prologue":
        b.update(script="Prologue", title=P("강좌의 출발점을 말하는 제목"), sub=P("부제 한 줄"),
                 body=[S.get("ed_intent") or P("왜 이 강좌인가 — 문단 1"), P("문단 2")], closing=P("마무리 한 줄"))
    elif t == "cascade":
        b.update(pre="Q&A", title=P("학생의 고민 섹션 제목"), pairs=[{"worry": P(f"학생의 고민 {k}"), "tag": P("해결"), "fix": P("강좌가 해결하는 방법")} for k in (1, 2, 3)])
    elif t == "points":
        b.update(title_en=S.ed_label, title_ko=P("해결 방법 섹션 제목"),
                 points=[{"label": f"Point {k:02d}", "keyword": P("키워드"), "line": P("포인트 한 줄"), "desc": P("설명 1~2문장")} for k in (1, 2, 3)])
    elif t == "quote":
        b.update(chapter="Method", title=P("강의 철학을 말하는 제목"), lead=P("첫 문장"), body=[P("강사의 학습 철학")], closing=P("마무리 한 줄"))
    elif t == "three_col":
        b.update(title_en="Features", title_ko=P("핵심 특징 섹션 제목"),
                 items=[{"no": f"{k:02d}", "small": P("학생의 질문"), "title": P(f"특징 {k}"), "desc": P("설명")} for k in (1, 2, 3)])
    elif t == "course_stages":
        cs = _st_lines("ed_courses") or [P("강좌명 1"), P("강좌명 2")]
        b.update(title="MAIN 커리큘럼", stages=[{"no": f"{k + 1:02d}", "label": (re.search(r"\(([^)]+)\)", c) or [None, f"STEP {k + 1}"])[1],
                                              "items": [{"name": re.sub(r"\s*\([^)]*\)", "", c), "title": P("강좌 한 줄 정의"), "desc": P("설명")}]}
                                             for k, c in enumerate(cs)])
    elif t == "flow":
        b.update(title=P("학습 흐름 제목"), steps=[{"label": P(f"단계 {k}"), "desc": P("이 단계에서 하는 일")} for k in (1, 2, 3)], result=P("도착점 한 줄"))
    elif t == "index_tiles":
        b.update(eyebrow="Line-up", title=P("라인업 제목"), sub="", tiles=_st_lines("ed_courses") or [P("강좌명")])
    elif t == "video":
        b.update(label="Orientation", title=P("OT 영상 제목"))
    elif t == "lineup":
        bks = _st_lines("ed_books")
        b.update(title_en="Textbook", title_ko=P("교재 소개 제목"),
                 books=[{"name": re.split(r"[:：]", x_)[0].strip(), "items": [t_.strip() for t_ in re.split(r"[,，]", (re.split(r"[:：]", x_, 1) + [""])[1]) if t_.strip()]}
                        for x_ in bks] or [{"name": P("교재명"), "items": [P("구성")]}], structure=[])
    elif t == "combo":
        b.update(title=P("교재 구성 제목"), left={"tag": P("교재 A"), "items": [P("구성")]}, right={"tag": P("교재 B"), "items": [P("구성")]},
                 left_result="", right_result="")
    elif t in ("reviews", "credentials", "stats", "faq"):
        b.update(title={"reviews": "수많은 선택에는 이유가 있습니다", "credentials": (S.ed_inst + " 선생님") if S.ed_inst else "강사 소개",
                        "stats": "숫자로 보는 강좌", "faq": "자주 묻는 질문"}[t])
    elif t == "target":
        b.update(title="이런 학생에게 추천합니다", sub="", checks=[{"title": P(f"학생의 상황 {k}"), "desc": P("이 강좌가 해주는 일")} for k in (1, 2, 3, 4)])
    elif t == "pass_box":
        b.update(title=S.ed_pass_name or P("구매 섹션 제목"))
    elif t == "benefit":
        rows = [[(re.split(r"[:：]", r_, 1) + [""])[0].strip(), (re.split(r"[:：]", r_, 1) + [""])[1].strip() or r_] for r_ in _st_lines("ed_benefit")]
        b.update(title=P("혜택 섹션 제목"), rows=rows or [[P("항목"), P("내용")]])
    elif t == "letter":
        b.update(title=P("편지 제목"), body=[P("강사가 학생에게 하는 말")], last=P("마지막 한 줄"))
    elif t == "marquee":
        b.update(words=[w for w in [S.ed_label, S.get("ed_concept"), S.ed_subject] if w] or ["KEYWORD"])
        b.pop("nav", None)
    elif t == "closing":
        b.update(en="", title=P("마지막 선언"), sub=S.ed_label)
        b.pop("nav", None)
    elif t == "notice":
        b = {"type": "notice", "_lib": lib}
    return b

def st_skeleton(purpose: str) -> dict:
    blocks = [st_block_template(k) for k in ST_PURPOSES[purpose][1]]
    return {"kit": {"concept_en": st.session_state.get("ed_concept", ""), "keywords": []}, "theme": "mm_ocean", "pack": "mm_ocean",
            "blocks": blocks, "fx": True, "studio": True}

def st_apply_purpose(plan: dict, purpose: str) -> dict:
    """목적 추천 구성으로 다시 짜기 — 같은 type의 기존 섹션(문구)은 그대로 살림"""
    old = {}
    for b in plan.get("blocks") or []:
        old.setdefault(b.get("_lib") or b.get("type"), b)
    new = []
    for k in ST_PURPOSES[purpose][1]:
        t = ST_LIBRARY[k][1]
        keep = old.pop(k, None) or next((old.pop(kk) for kk, bb in list(old.items()) if bb.get("type") == t), None)
        nb = keep if keep else st_block_template(k)
        nb["_lib"] = k
        nb["hidden"] = False
        new.append(nb)
    plan["blocks"] = new
    return plan

_ST_PH_WORDS = "문구|제목|설명|고민|키워드|해결|포인트|구절|문장|단계|특징|항목|내용|강좌명|교재|입력|부제|문단|라벨|상황|한 줄|마무리|질문|도착점|선언|철학|편지|하는 말|첫 문장"
ST_PH_RE = re.compile(r"\[(?!\[)[^\]\[]{0,30}(?:" + _ST_PH_WORDS + r")[^\]\[]{0,30}\](?!\])|○○|OOO|TBD|lorem|\(예시\)", re.I)

def _st_is_placeholder(v) -> bool:
    return isinstance(v, str) and bool(ST_PH_RE.search(v))

# ── 실행 취소 · 자동 저장 ─────────────────────────────────
def _st_snapshot() -> dict:
    S = st.session_state
    return {"plan": S.get("ed_plan"), "inputs": {k: S.get(k) for k in ST_TEXT_KEYS},
            "assets": [{"id": a["id"], "kind": a["kind"], "name": a["name"], "main": bool(a.get("main"))} for a in S.st_assets]}

def _st_sig(snap: dict) -> str:
    return json.dumps(snap, sort_keys=True, ensure_ascii=False, default=str)

def _st_restore(sig: str):
    S = st.session_state
    d = json.loads(sig)
    S.ed_plan = d.get("plan")
    for k, v in (d.get("inputs") or {}).items():
        S[k] = v
    restored = []
    for ref in d.get("assets") or []:
        a = S._st_pool.get(ref["id"])
        if a:
            a = dict(a); a.update(kind=ref["kind"], name=ref["name"], main=ref["main"]); restored.append(a)
    S.st_assets = restored
    S._st_rev += 1

def st_commit():
    """매 실행 끝에 상태가 바뀌었으면 기록(실행 취소용) + 자동 저장"""
    S = st.session_state
    sig = _st_sig(_st_snapshot())
    h, i = S._st_hist, S._st_hi
    if h and 0 <= i < len(h) and h[i] == sig:
        return
    first = not h
    h = h[:i + 1] + [sig]
    if len(h) > 60:
        h = h[-60:]
    S._st_hist, S._st_hi = h, len(h) - 1
    if not first and (S.get("ed_label") or S.get("ed_plan")):
        st_save_project()

def st_undo():
    S = st.session_state
    if S._st_hi > 0:
        S._st_hi -= 1
        _st_restore(S._st_hist[S._st_hi])

def st_redo():
    S = st.session_state
    if S._st_hi < len(S._st_hist) - 1:
        S._st_hi += 1
        _st_restore(S._st_hist[S._st_hi])

def st_project_dict() -> dict:
    S = st.session_state
    return {"format": "mimac-pr-builder", "version": 24, "pid": S.st_pid, "name": S.st_name or S.ed_label or "제목 없는 프로젝트",
            "saved_at": _st_now(), "inputs": {k: S.get(k) for k in ST_TEXT_KEYS}, "plan": S.get("ed_plan"),
            "assets": S.st_assets, "versions": S.st_versions,
            "extra": {"ed_imgs": {k: v for k, v in (S.get("ed_imgs") or {}).items() if k != "hero_bg"}, "ed_img_prompts": S.get("ed_img_prompts") or {}}}

def st_save_project() -> bool:
    S = st.session_state
    try:
        p = _st_dir() / f"{S.st_pid}.json"
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(st_project_dict(), ensure_ascii=False), encoding="utf-8")
        tmp.replace(p)
        S._st_saved_at, S._st_save_err = _dt.datetime.now(KST).strftime("%H:%M:%S"), ""
        return True
    except Exception as e:
        S._st_save_err = str(e)[:80]
        return False

def st_list_projects() -> list:
    out = []
    for f in sorted(_st_dir().glob("*.json"), key=lambda f_: f_.stat().st_mtime, reverse=True)[:40]:
        try:
            with open(f, encoding="utf-8") as fh:
                head = fh.read(600)
            name = (re.search(r'"name":\s*"([^"]*)"', head) or [None, f.stem])[1]
            at = (re.search(r'"saved_at":\s*"([^"]*)"', head) or [None, ""])[1]
            out.append((f.stem, name, at, f.stat().st_size // 1024))
        except Exception:
            continue
    return out

def st_load_project(d: dict):
    """새 형식(.json 프로젝트) 또는 예전 시안형 작업 파일 불러오기"""
    S = st.session_state
    old_rev = int(S.get("_st_rev") or 0)
    data_keys = set(ST_TEXT_KEYS) | set(_ED_DEFAULTS) | set(ST_DEFAULTS) | {"_st_migrated", "_ed_theme_cur"}
    for k in list(S.keys()):                 # 데이터만 지우고, 이미 화면에 있는 위젯 상태(API 키·요금제 등)는 건드리지 않음
        if k in data_keys or (str(k).startswith("_st_") and k != "_st_loaded_sig"):
            del S[k]
    if d.get("format") == "mimac-pr-builder":
        for k, v in (d.get("inputs") or {}).items():
            S[k] = v
        S["ed_plan"] = d.get("plan")
        S["st_assets"] = [a for a in d.get("assets") or [] if isinstance(a, dict) and a.get("data")]
        S["st_versions"] = d.get("versions") or []
        S["st_pid"] = d.get("pid") or ""
        ex = d.get("extra") or {}
        S["ed_imgs"] = dict(ex.get("ed_imgs") or {})
        S["ed_img_prompts"] = ex.get("ed_img_prompts") or {}
        S["_st_migrated"] = True
    else:                                   # 예전 ✨ 시안형 작업 파일
        for k, v in d.items():
            if k in _ED_DEFAULTS:
                S[k] = v
        S["st_name"] = d.get("ed_label") or ""
        S["_st_migrated"] = False
    st_init()
    st_sync_assets()
    S._st_hist, S._st_hi = [], -1
    S._st_rev = old_rev + 1                  # 입력칸 위젯을 새로 만들어 불러온 값이 보이게

def st_new_project():
    S = st.session_state
    if S.get("ed_label") or S.get("ed_plan"):
        st_save_project()
    st_load_project({"format": "mimac-pr-builder", "inputs": {}, "plan": None, "assets": [], "versions": []})
    S.st_pid = ""
    st_init()

def st_save_version(name: str):
    S = st.session_state
    snap = _st_snapshot()
    S.st_versions = (S.st_versions + [{"name": name or f"버전 {len(S.st_versions) + 1}", "at": _st_now(), **snap}])[-20:]
    st_save_project()

def st_restore_version(k: int):
    S = st.session_state
    v = S.st_versions[k]
    _st_restore(_st_sig({"plan": v.get("plan"), "inputs": v.get("inputs"), "assets": v.get("assets") or []}))

# ── AI ────────────────────────────────────────────────────
def st_has_ai() -> bool:
    return bool(str(st.session_state.get("api_key") or "").strip())

def st_ai_fill(plan: dict, only_draft: bool = True) -> dict:
    """현재 섹션 구성 그대로 AI가 문구를 채움 (잠근 문구·사용자가 고른 히어로/테마/이미지는 유지)"""
    S = st.session_state
    needs = ed_block_needs()
    _ed_pick_techniques()
    targets = []
    for b in plan["blocks"]:
        t = b.get("type")
        if t in ED_AUTO_BLOCKS or t not in ED_BLOCK_SPECS or needs.get(t) or t in ("faq",):
            continue
        if only_draft and not (b.get("_draft") or _ed_is_empty(b)):
            continue
        if t not in targets:
            targets.append(t)
    if not targets:
        return plan
    n1 = 4 if _groq_free() else 7
    chunks = [targets[k:k + n1] for k in range(0, len(targets), n1)]
    cat = lambda ts: "\n".join(f"- {t}: {ED_BLOCK_SPECS[t][0]}\n  {ED_BLOCK_SPECS[t][1]}" for t in ts if t in ED_BLOCK_SPECS)
    rules = ("[작성 규칙]\n- 각 섹션은 서로 다른 역할. 같은 문장·표현을 반복하지 않는다.\n"
             "- 섹션 제목은 실제 대성마이맥 페이지처럼 자연스러운 문장으로(핵심어 하나만 [[ ]]), 설명은 평이하게.\n"
             f"- 페이지 목적: {S.get('st_purpose')} — 이 목적에 맞게 쓴다.\n"
             "- 이력·수치·후기·가격·날짜는 [강좌 정보]에 있는 것만. 없으면 쓰지 않는다.\n")
    S["_last_ctx"] = _ed_inputs_text()
    kit = plan.get("kit") or {}
    got = {}
    for n, g in enumerate(chunks):
        done = [{k: b.get(k) for k in ("type", "title", "title_ko", "kicker", "line", "closing") if b.get(k)} for b in got.values()]
        p = (f"{ed_brief()}\n\n" + (f"[이 페이지의 컨셉 키트]\n{json.dumps(kit, ensure_ascii=False)}\n" if kit.get("verb") else "")
             + (f"[이미 쓴 섹션 — 겹치지 않게]\n{json.dumps(done, ensure_ascii=False)}\n" if done else "")
             + f"\n[작성할 블록 — 아래 type을 이 순서대로 하나씩, 빠짐없이]\n{cat(g)}\n\n{rules}"
             + (ST_THEME_PROMPT if n == 0 and plan.get("_want_theme") else "")
             + ('\nJSON 하나만 반환:\n{' + ('"theme":"테마 키",' if n == 0 and plan.get("_want_theme") else "")
                + '"kit":{"concept_en":"컨셉 영단어","verb":"컨셉 동사","motif":"시각 모티프","keywords":["「키워드」1","2","3"],"antithesis":"대구 한 줄"},"blocks":['
                if n == 0 and not kit.get("verb") else '\nJSON 하나만 반환:\n{"blocks":[') + ", ".join(g) + ']}')
        try:
            res = safe_json(call_ai(p, max_tokens=6500, temperature=0.85))
        except Exception as e:
            if n == 0:
                raise
            continue
        if res.get("kit") and not kit.get("verb"):
            kit = res["kit"]
        if res.get("theme") in MM_THEMES:
            plan["_ai_theme"] = res["theme"]
        for nb in res.get("blocks") or []:
            if isinstance(nb, dict) and nb.get("type") in targets:
                got.setdefault(nb["type"], nb)
    plan["kit"] = kit
    for i, b in enumerate(plan["blocks"]):
        nb = got.get(b.get("type"))
        if not nb or (only_draft and not (b.get("_draft") or _ed_is_empty(b))):
            continue
        merged = dict(nb)
        merged["type"] = b["type"]
        for k in ("_lib", "_img", "_style", "_kw", "_locks", "hidden", "nav", "layout", "mm_layout", "_lay_manual", "text_pos", "focus", "with_photo"):
            if k in b:
                merged[k] = b[k]
        if b["type"] == "hero":
            merged["variant"] = b.get("variant")
            merged["wordmark"] = S.ed_label
        for k in b.get("_locks") or []:
            if k in b:
                merged[k] = b[k]
        plan["blocks"][i] = merged
    for n_, b in enumerate(plan["blocks"]):
        b["_oid"] = n_                         # 사용자가 정한 섹션 순서 유지 (다듬기 단계가 순서를 바꾸지 않게)
    plan = _ed_cleanup(plan)
    plan = ed_polish(plan)
    plan = _ed_fix_subject(plan)
    plan["blocks"].sort(key=lambda b: b.get("_oid", 999))
    locked = {i: {k: b.get(k) for k in (b.get("_locks") or [])} for i, b in enumerate(plan["blocks"])}
    plan = ed_copy_workshop(plan)
    plan["blocks"] = proofread_copy(plan["blocks"], S.get("ed_label", ""))
    plan = _ed_cleanup(plan)
    plan["blocks"].sort(key=lambda b: b.get("_oid", 999))
    for i, kv in locked.items():
        plan["blocks"][i].update(kv)
    for b in plan["blocks"]:
        b.pop("_oid", None)
    _ed_remember_copy(plan)
    return plan

ST_THEME_PROMPT = ("\n[디자인 테마 — 아래 6개 중 이 강좌의 컨셉·과목·목적에 가장 맞는 하나의 키를 theme에 적는다]\n"
                   "- mm_midnight: 퍼플 밤하늘, 프리미엄·진지함 / - mm_ember: 차콜+레드, 강렬함·임팩트 / - mm_dusk: 노을 그라데이션, 감성·따뜻함\n"
                   "- mm_ocean: 딥 블루, 신뢰·체계 / - mm_forest: 포레스트+골드, 클래식·고급 / - mm_bright: 화이트+블루, 깔끔·입문·밝음\n")
ST_THEME_BY_PURPOSE = {"신규 커리큘럼": "mm_midnight", "신규 강좌 런칭": "mm_ember", "교재 및 교재패스 판매": "mm_ocean",
                       "이벤트 및 프로모션": "mm_dusk", "강사 브랜딩": "mm_forest", "자유 기획": "mm_bright"}

def st_auto_sections(purpose: str):
    """목적 추천 구성 → 자료가 없는 섹션은 빼고, 자료가 있는 섹션은 더한다. (섹션 키 목록, 뺀 섹션 이름 목록)"""
    S = st.session_state
    g = lambda k: str(S.get(k) or "").strip()
    courses = [t for t in g("ed_courses").splitlines() if t.strip()]
    has = {
        "reviews": bool(g("ed_reviews")), "stats": bool(g("ed_stats")), "career": bool(g("ed_career")),
        "faq": "|" in g("ed_faq"), "video": bool(re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", g("ed_video"))),
        "purchase": bool(g("ed_pass_name") or g("ed_pass_price")), "benefit": bool(g("ed_benefit")),
        "books": bool(g("ed_books") or S.get("ed_books_img")), "book_detail": bool(g("ed_books")),
        "curriculum": bool(courses), "lineup": len(courses) >= 3, "letter": False,
    }
    libs, skipped = [], []
    for k in ST_PURPOSES[purpose][1]:
        if k in has and not has[k]:
            if k == "curriculum" and "roadmap" not in ST_PURPOSES[purpose][1]:
                libs.append("roadmap")
            skipped.append(ST_LIBRARY[k][0])
            continue
        libs.append(k)
    def ins(k, before):
        if k in libs or not has.get(k):
            return
        pos = next((libs.index(b) for b in before if b in libs), len(libs))
        libs.insert(pos, k)
    ins("career", ["features", "solution", "roadmap", "video", "target", "reviews", "purchase", "cta"])
    ins("stats", ["video", "target", "reviews", "purchase", "cta"])
    ins("video", ["target", "books", "reviews", "purchase", "cta"])
    ins("reviews", ["purchase", "benefit", "faq", "cta"])
    ins("purchase", ["benefit", "faq", "cta"])
    ins("benefit", ["faq", "cta"])
    ins("faq", ["cta"])
    for need in ("hero", "cta", "notice"):
        if need not in libs:
            libs.insert(0, need) if need == "hero" else libs.append(need)
    if libs.index("notice") < libs.index("cta"):
        libs.remove("notice"); libs.append("notice")
    return libs, skipped

def st_build_full(progress=None) -> dict:
    """'한 번에 전체 페이지 만들기' — 목적 분석 → 섹션 선정·순서 → 테마 → 히어로 → 섹션별 레이아웃 → 문구 → 다듬기"""
    S = st.session_state
    say = progress or (lambda t: None)
    say("목적을 분석하고 섹션을 고르는 중")
    libs, skipped = st_auto_sections(S.st_purpose)
    old = {b.get("_lib"): b for b in ((S.get("ed_plan") or {}).get("blocks") or []) if b.get("_lib")}
    plan = {"kit": {"concept_en": S.get("ed_concept", ""), "keywords": []}, "fx": True, "studio": True, "_purpose": S.st_purpose,
            "blocks": [st_block_template(k) for k in libs], "_want_theme": True}
    prev_theme = (S.get("ed_plan") or {}).get("theme")
    plan["theme"] = plan["pack"] = ST_THEME_BY_PURPOSE.get(S.st_purpose, "mm_ocean")
    say("이미지에 맞는 히어로와 섹션별 레이아웃을 고르는 중")
    x = _ed_ctx()
    hb = plan["blocks"][0]
    hb["variant"] = st_hero_reco(x)[0]
    plan["_hero_manual"] = False
    mm_assign_layouts(plan["blocks"], seed=random.randint(0, 99999))
    for b in plan["blocks"]:                       # 잠근 문구는 그대로 옮겨 오기
        ob = old.get(b.get("_lib"))
        if ob and ob.get("_locks"):
            b["_locks"] = list(ob["_locks"])
            for k in ob["_locks"]:
                if k in ob:
                    b[k] = ob[k]
    if st_has_ai():
        say("섹션 문구를 쓰는 중 (1~2분)")
        plan = st_ai_fill(plan, only_draft=False)
        if plan.get("_ai_theme") in MM_THEMES:
            plan["theme"] = plan["pack"] = plan["_ai_theme"]
    plan.pop("_want_theme", None)
    if plan.get("theme") == prev_theme and not plan.get("_ai_theme"):
        pool = [t for t in MM_THEMES if t != prev_theme]
        plan["theme"] = plan["pack"] = random.choice(pool)
    for b in plan["blocks"]:
        if b.get("type") in ("faq", "reviews", "credentials", "stats", "notice", "marquee"):
            b.pop("_draft", None)                  # 입력 자료가 그대로 들어가는 섹션은 '작성 전'이 아님
    say("레이아웃 반복과 가독성을 점검하는 중")
    mm_assign_layouts(plan["blocks"], only_missing=True)
    plan["_skipped"] = skipped
    plan["_built_at"] = _st_now()
    plan["_asset_sig"] = "".join("1" if c else "0" for c in ((x.get("imgs") or {}).get("hero_bg"), x.get("photo"), x.get("books")))
    return plan

def st_regen_section(plan: dict, i: int, request: str = "") -> dict:
    old = plan["blocks"][i]
    nb = ed_regen_block(plan, i, request or ("이 블록을 새로 작성" if (old.get("_draft") or _ed_is_empty(old)) else ""))
    for k in ("_lib", "_img", "_style", "_kw", "_locks", "hidden", "nav", "mm_layout", "_lay_manual", "text_pos", "focus", "with_photo"):
        if k in old:
            nb[k] = old[k]
    if old.get("type") == "hero":
        nb["variant"], nb["wordmark"] = old.get("variant"), st.session_state.ed_label
    for k in old.get("_locks") or []:
        if k in old:
            nb[k] = old[k]
    nb.pop("_draft", None)
    return nb

def st_field_cands(plan: dict, i: int, k: str) -> list:
    """문구 한 칸의 후보 3개 (같은 섹션 맥락 · 페이지의 다른 핵심 문구와 겹치지 않게)"""
    b = plan["blocks"][i]
    role = ED_KEY_FIELDS.get(b.get("type"), {}).get(k) or ED_FIELD_LABELS.get(k, k)
    others = [bb.get(kk) for bb in plan["blocks"] for kk in ("title", "title_ko", "line", "kicker", "slogan", "closing")
              if isinstance(bb.get(kk), str) and bb is not b][:20]
    ctx_txt = " / ".join(str(v) for kk, v in b.items() if isinstance(v, str) and not kk.startswith("_") and kk not in ("type", "variant", k))[:220]
    st.session_state["_last_ctx"] = _ed_inputs_text()
    p = (f"{ed_brief()}\n\n[섹션] {st_block_name(b)} / [칸] {role}\n[현재 문구] {b.get(k, '')}\n[같은 섹션의 다른 문구] {ctx_txt}\n"
         f"[페이지의 다른 핵심 문구 — 겹치지 않게] {json.dumps(others, ensure_ascii=False)}\n\n"
         "이 칸에 들어갈 문구 후보 3개를 서로 다른 각도로 쓰세요.\n"
         "A: 학생의 실제 고민에서 출발 / B: 강좌가 실제로 하는 일을 구체적으로 / C: 짧고 리듬감 있게\n"
         "- 길이는 현재 문구와 비슷하게. 사실·숫자는 강좌 정보에 있는 것만. 핵심어 하나는 [[ ]]로 감싸도 된다.\n"
         'JSON만 반환: {"cands":["A","B","C"]}')
    res = safe_json(call_ai(p, max_tokens=900, temperature=0.9))
    out = []
    for c in res.get("cands") or []:
        c = proofread_copy(strip_hanja(str(c)).strip(), st.session_state.get("ed_label", ""))
        if isinstance(c, str) and c and _ed_cand_ok(c, str(b.get(k) or "x" * 30)) and c not in out and c != b.get(k):
            out.append(c)
    return out[:3]

# ── 검수 ──────────────────────────────────────────────────
ST_LEGACY_THEME_MAP = {"gold_night": "mm_forest", "mono_editorial": "mm_bright", "neon_dusk": "mm_midnight", "bright_studio": "mm_bright",
                       "nx_swiss": "mm_bright", "nx_horizon": "mm_midnight", "nx_paper": "mm_forest", "nx_bento": "mm_bright"}

def st_hero_reco(x: dict) -> list:
    """가진 이미지에 맞는 히어로 순서 (앞쪽일수록 추천)"""
    S = st.session_state
    bg = bool((x.get("imgs") or {}).get("hero_bg"))
    ph = str(x.get("photo") or "")
    cut = ph.startswith("data:image/png")
    bk = bool(x.get("books"))
    book_page = str(S.get("st_purpose") or "").startswith("교재")
    order = []
    if bg:
        order.append("kv_image")
    if bk and book_page:
        order.append("kv_book")
    if ph and bk:
        order.append("kv_duo")
    if ph:
        order += ["kv_photo", "kv_split"] if cut else ["kv_split", "kv_stack"]
    if bk:
        order.append("kv_book")
    order += ["kv_logo", "kv_type", "kv_stack", "kv_split", "kv_photo", "kv_duo", "kv_immersive"]
    out = []
    for v in order:
        if v not in out:
            out.append(v)
    return out

def st_hero_usable(v: str, x: dict) -> bool:
    have = {"photo": bool(x.get("photo")), "book": bool(x.get("books")), "bg": bool((x.get("imgs") or {}).get("hero_bg"))}
    if v == "kv_immersive":
        have["bg"] = have["bg"] or have["photo"]
    return all(have[r] for r in MM_HERO_NEEDS.get(v, set()))

def st_normalize_plan(plan: dict, x: dict) -> bool:
    """예전 테마(시안형·NX) 작업을 마이맥 테마로 바꾸고, 이미지가 바뀌면 히어로를 다시 추천. 바뀌었으면 True"""
    changed = False
    if plan.get("theme") not in MM_THEMES or plan.get("pack") != plan.get("theme"):
        t = ST_LEGACY_THEME_MAP.get(plan.get("theme"), "mm_ocean")
        plan["theme"] = plan["pack"] = t
        plan["_converted"] = True
        changed = True
    hb = next((b for b in plan.get("blocks") or [] if b.get("type") == "hero"), None)
    if hb is not None:
        sig = "".join("1" if c else "0" for c in ((x.get("imgs") or {}).get("hero_bg"), x.get("photo"), x.get("books")))
        if hb.get("variant") not in MM_HERO_ORDER or (sig != plan.get("_asset_sig") and not plan.get("_hero_manual")):
            nv = st_hero_reco(x)[0]
            if hb.get("variant") != nv:
                hb["variant"] = nv
                changed = True
        if plan.get("_asset_sig") != sig:
            plan["_asset_sig"] = sig
    if any(b.get("type") in MM_LAYOUTS and b.get("mm_layout") not in MM_LAYOUT_NAME.get(b.get("type"), {}) for b in plan.get("blocks") or []):
        mm_assign_layouts(plan["blocks"], seed=len(plan["blocks"]), only_missing=True)
        changed = True
    return changed

def _st_contrast(a: str, b: str = "#FFFFFF") -> float:
    la, lb = _hex_luminance(a), _hex_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + .05) / (lo + .05)

def st_check(plan: dict, x: dict) -> list:
    """출력 전 자동 검수 → [{lvl, idx, msg, step, tab}]  lvl: ❌ 오류 · ⚠️ 확인 · ℹ️ 참고"""
    S = st.session_state
    out = []
    def add(lvl, idx, msg, step=3, tab=2):
        out.append({"lvl": lvl, "idx": idx, "msg": msg, "step": step, "tab": tab})
    if not plan:
        return [{"lvl": "❌", "idx": None, "msg": "페이지가 아직 없어요 — STEP 01에서 강좌명을 입력하세요", "step": 0, "tab": 0}]
    blocks = plan.get("blocks") or []
    vis = [(i, b) for i, b in enumerate(blocks) if not b.get("hidden")]
    libs = {b.get("_lib") or next((k for k, v in ST_LIBRARY.items() if v[1] == b.get("type")), "") for _, b in vis}
    for need in ST_PURPOSE_NEED.get(S.st_purpose, []):
        if need not in libs:
            add("⚠️", None, f"'{S.st_purpose}' 페이지에 필요한 섹션 '{ST_LIBRARY[need][0]}'이 없거나 숨겨져 있어요", 2, 0)
    for k_, lab in (("ed_inst", "강사명"), ("ed_label", "강좌명"), ("ed_subject", "과목")):
        if not str(S.get(k_) or "").strip():
            add("❌", None, f"필수 정보 '{lab}'이 비어 있어요", 0, 0)
    S["_last_ctx"] = _ed_inputs_text()
    for i, b in vis:
        t, nm = b.get("type"), st_block_name(b)
        if t in ED_DATA_BLOCKS and t not in ("faq",):
            pass
        for k, role in ED_KEY_FIELDS.get(t, {}).items():
            if k in b and isinstance(b.get(k), str) and not b[k].strip() and k not in ("en_line", "script", "pre", "kicker", "en", "sub"):
                add("⚠️", i, f"{nm} · '{role}' 문구가 비어 있어요")
        blob = json.dumps({kk: vv for kk, vv in b.items() if not str(kk).startswith("_") and kk not in ("type", "variant", "layout")}, ensure_ascii=False)
        phs = sorted(set(m.group(0) for m in ST_PH_RE.finditer(blob)))
        if phs:
            add("❌", i, f"{nm} · 자리표시 문구 {len(phs)}개 남음 ({', '.join(phs[:3])}{' …' if len(phs) > 3 else ''})")
        iss = lint_copy({kk: vv for kk, vv in b.items() if not str(kk).startswith("_")})
        for msgs in iss.values():
            for m_ in msgs:
                if "수치" in m_ or "일수" in m_:
                    add("⚠️", i, f"{nm} · 입력 정보에 없는 숫자 — {m_}")
        for k in ("title", "title_ko", "line", "slogan", "kicker"):
            v = re.sub(r"\[\[|\]\]", "", str(b.get(k) or ""))
            if len(v) > 44:
                add("ℹ️", i, f"{nm} · 제목이 {len(v)}자로 길어 PC에서도 3줄 이상 될 수 있어요")
            for tok in v.split():
                if len(tok) > 15:
                    add("⚠️", i, f"{nm} · 띄어쓰기 없는 긴 단어 '{tok[:16]}…' — 모바일에서 화면 밖으로 넘칠 수 있어요")
        if t == "hero":
            v = b.get("variant")
            need = MM_HERO_NEEDS.get(v, set())
            if "photo" in need and not x.get("photo"):
                add("⚠️", i, f"히어로 '{MM_HERO_LABELS.get(v, v)}'에 강사 누끼가 필요해요 — 없으면 다른 형태로 대신 표시돼요", 1, 0)
            if "book" in need and not x.get("books"):
                add("⚠️", i, f"히어로 '{MM_HERO_LABELS.get(v, v)}'에 교재 표지가 필요해요", 1, 0)
            if "bg" in need and not ((x.get("imgs") or {}).get("hero_bg") or x.get("photo")):
                add("⚠️", i, "이미지 몰입형 히어로에 배경 이미지가 필요해요", 1, 0)
            wm = str(S.ed_label or "")
            if len(wm) > 18 and v in ("kv_photo", "kv_split", "kv_logo"):
                add("ℹ️", i, f"강좌명이 {len(wm)}자로 길어 워드마크가 작아져요 — '중앙 워드마크'보다 '대형 타이포형'이 잘 맞아요", 3, 0)
            for part in str(b.get("slogan") or "").split("/"):
                if len(part.strip()) > 16:
                    add("ℹ️", i, f"슬로건 '{part.strip()[:12]}…'이 길어 모바일에서 3줄로 꺾여요 (한 구절 16자 이하 권장)")
        if t in ("lineup",) and not x.get("books"):
            add("ℹ️", i, f"{nm} · 교재 표지 이미지가 없어요 — STEP 02에서 올리면 표지가 함께 보여요", 1, 0)
        if t == "video":
            if not S.get("ed_video"):
                add("⚠️", i, "OT 영상 섹션이 켜져 있지만 영상 링크가 없어요 (실제 페이지에서는 숨겨짐)", 1, 0)
        if t == "pass_box":
            if not S.get("ed_pass_name"):
                add("❌", i, "구매 박스 · 상품명이 비어 있어요", 0, 0)
            if not S.get("ed_pass_price"):
                add("⚠️", i, "구매 박스 · 판매가가 비어 있어요", 0, 0)
            if not S.get("ed_pass_link"):
                add("⚠️", i, "구매 박스 · 구매 링크가 없어 버튼이 비활성으로 표시돼요", 0, 0)
            try:
                o_, p_ = int(re.sub(r"\D", "", S.get("ed_pass_orig") or "") or 0), int(re.sub(r"\D", "", S.get("ed_pass_price") or "") or 0)
                if o_ and p_ and p_ > o_:
                    add("❌", i, "구매 박스 · 판매가가 정가보다 높아요", 0, 0)
            except Exception:
                pass
        if t == "faq" and "|" not in str(S.get("ed_faq") or ""):
            add("⚠️", i, "FAQ 섹션이 켜져 있지만 질문·답이 없어요 ('질문 | 답' 형식)", 0, 0)
        if t == "reviews" and not S.get("ed_reviews"):
            add("⚠️", i, "수강 후기 섹션이 켜져 있지만 실제 후기가 없어요 (후기는 지어내지 않아요)", 1, 0)
        if t == "credentials" and not S.get("ed_career"):
            add("⚠️", i, "강사 이력 섹션이 켜져 있지만 이력이 없어요", 0, 0)
        if t == "stats" and not S.get("ed_stats"):
            add("⚠️", i, "숫자 실적 섹션이 켜져 있지만 숫자가 없어요", 0, 0)
        if t == "letter":
            add("⚠️", i, "강사 편지는 강사 본인의 말로 읽혀요 — 공개 전 강사 확인 필요")
    if S.get("ed_video") and not re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", S.ed_video):
        add("❌", None, "OT 영상 링크 형식이 올바르지 않아요 (유튜브 주소만 지원)", 1, 0)
    if S.get("ed_pass_link") and not _ed_safe_url(S.ed_pass_link):
        add("❌", None, "구매 링크가 https:// 로 시작하지 않아 버튼에 넣지 않았어요", 0, 0)
    for a in S.st_assets:
        w, h = a.get("w") or 0, a.get("h") or 0
        if not (w and h):
            continue
        if a["kind"] == "person":
            if w > h * 1.15:
                add("⚠️", None, f"자료 '{a['name']}' · 가로형 사진이에요 ({w}×{h}) — 세로형 누끼 PNG가 히어로에 잘 맞아요", 1, 0)
            if not a["data"].startswith("data:image/png"):
                add("ℹ️", None, f"자료 '{a['name']}' · 배경이 있는 사진(JPG)이면 히어로에서 사각형 테두리가 보일 수 있어요 — 누끼 PNG 권장", 1, 0)
        if a["kind"] == "bg" and h > w:
            add("⚠️", None, f"자료 '{a['name']}' · 세로형 배경이에요 — 16:9 가로 이미지 권장", 1, 0)
        if a["kind"] == "book" and not (0.55 <= w / h <= 0.9):
            add("ℹ️", None, f"자료 '{a['name']}' · 표지 비율이 일반 교재(3:4)와 달라요 ({w}×{h})", 1, 0)
        if w < 500:
            add("ℹ️", None, f"자료 '{a['name']}' · 해상도가 낮아요 ({w}px) — 히어로에는 1000px 이상 권장", 1, 0)
    th = plan.get("theme")
    if th in MM_THEMES:
        acc2 = plan.get("brand") or MM_THEMES[th]["tk"]["acc2"]
        if re.fullmatch(r"#[0-9A-Fa-f]{6}", acc2) and _st_contrast(acc2) < 3:
            add("⚠️", None, f"포인트 색({acc2}) 위 흰 글자 명도 대비가 {_st_contrast(acc2):.1f}:1로 낮아요 (3:1 이상 권장)", 3, 1)
    if th in MM_THEMES:
        _css, crep = mm_safe_tokens(th, plan.get("brand", ""))
        for role, before, after, ch in crep:
            need = 3.0 if role.startswith("히어로 기본") else 4.5
            if after < need:
                add("❌", None, f"가독성: {role} 대비 {after}:1 — 기준 {need}:1 미달 (테마·브랜드 컬러를 바꿔 주세요)", 3, 1)
            elif ch:
                add("ℹ️", None, f"가독성 자동 보정: {role} {before}:1 → {after}:1", 3, 1)
        prev_shape = None
        for i, b in vis:
            shp = MM_LAYOUT_SHAPE.get(b.get("type"), {}).get(b.get("mm_layout"))
            if shp and shp == prev_shape:
                add("ℹ️", i, f"{st_block_name(b)} · 바로 앞 섹션과 같은 모양의 레이아웃이에요 — 섹션 편집에서 레이아웃을 바꿔 보세요")
            prev_shape = shp or b.get("type")
        hb = next((b for _, b in vis if b.get("type") == "hero"), None)
        if hb and (x.get("imgs") or {}).get("hero_bg"):
            add("ℹ️", 0, "이미지 위 문구: 어두운 오버레이·글자 그림자를 적용했어요. 실제 대비는 미리보기 왼쪽 아래 배지에서 확인돼요", 3, 0)
    for i, t, err in _ED_RENDER_ERRORS:
        add("❌", i, f"{i + 1:02d}번 섹션 표시 오류: {err}")
    for i_, hit in ed_subject_report(plan):
        add("⚠️", i_, f"다른 과목 용어({', '.join(hit)})가 있어요 → '이 섹션 다시 생성'")
    order = {"❌": 0, "⚠️": 1, "ℹ️": 2}
    return sorted(out, key=lambda r: (order.get(r["lvl"], 3), r["idx"] if r["idx"] is not None else -1))

# ── 미리보기 ──────────────────────────────────────────────
def _st_preview_html(html: str, sel: int = None) -> str:
    inj = ""
    if sel is not None:
        inj = (f"<style>#ed-b{sel}{{outline:3px solid #2E6BFF;outline-offset:-3px;position:relative}}</style>"
               f"<script>window.addEventListener('load',function(){{var e=document.getElementById('ed-b{sel}');if(e)e.scrollIntoView({{block:'start'}})}});</script>")
    return html.replace("</body>", inj + "</body>") if "</body>" in html else html + inj

def st_show_preview(html: str, device: str, height: int = 880):
    """실제 화면 폭(PC 1440 · 태블릿 820 · 모바일 390)으로 렌더링한 뒤, 가운데 영역에 맞게 축소해서 보여줌"""
    w = {"PC": 1440, "태블릿": 820, "모바일": 390}.get(device, 1440)
    rad = 26 if w < 500 else 12 if w < 1000 else 6
    outer = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#E9ECF1;overflow:hidden}'
             f'#wrap{{position:relative;width:100%;height:{height}px;overflow:hidden}}'
             f'#f{{position:absolute;top:10px;width:{w}px;border:0;border-radius:{rad}px;background:#fff;box-shadow:0 10px 36px rgba(0,0,0,.16);transform-origin:0 0}}'
             '</style></head><body><div id="wrap">'
             f'<iframe id="f" srcdoc="{_ehtml.escape(html, quote=True)}"></iframe></div>'
             f'<script>function fit(){{var W={w},H={height}-20,cw=document.getElementById("wrap").clientWidth-20,s=Math.min(1,cw/W),f=document.getElementById("f");'
             'f.style.transform="scale("+s+")";f.style.height=(H/s)+"px";f.style.left=((cw+20-W*s)/2)+"px"}fit();addEventListener("resize",fit);</script></body></html>')
    _st_iframe(outer, height)

def st_hero_compare_html(plan: dict, x: dict) -> str:
    """히어로 8종을 실제 렌더링으로 한 번에 비교 (같은 사진·문구)"""
    hero = next((b for b in plan["blocks"] if b.get("type") == "hero"), {"type": "hero"})
    blocks = [dict(hero, variant=v, hidden=False) for v in MM_HERO_ORDER if st_hero_usable(v, x)]
    p2 = dict(plan, blocks=blocks, sb=False, fx=False)
    if p2.get("theme") not in MM_THEMES:
        p2["theme"] = p2["pack"] = "mm_ocean"
    h = ed_build_html(p2, x)
    ph = x.get("photo") or ""
    if ph and len(ph) > 200:                # 같은 사진이 8번 들어가지 않게 한 번만 싣고 스크립트로 채움
        h = h.replace(ph, "about:blank#ph")
        h = h.replace("</body>", "<script>var P=" + json.dumps(ph) + ";document.querySelectorAll('img').forEach(function(i){if(i.getAttribute('src')=='about:blank#ph')i.src=P});"
                      "document.querySelectorAll('[style*=\"about:blank#ph\"]').forEach(function(e){e.style.backgroundImage='url('+P+')'});</script></body>")
    labels = "".join(f"#dm-promo-wrap>div:nth-of-type({k + 2})::before{{content:'{MM_HERO_LABELS[b['variant']]}'}}" for k, b in enumerate(blocks))
    css = ("<style>#dm-promo-wrap{display:grid!important;grid-template-columns:1fr 1fr;gap:14px;padding:14px;background:#E9ECF1}"
           "#dm-promo-wrap>.ed-prog,#dm-promo-wrap>nav,.mm-tabs,.ed-notice,.ed-mcta,.mm-float{display:none!important}"
           "#dm-promo-wrap>div{zoom:.4;border-radius:30px;overflow:hidden;position:relative;background:#fff}"
           "#dm-promo-wrap>div::before{position:absolute;z-index:50;left:28px;top:24px;background:#111;color:#fff;font:700 34px Pretendard,sans-serif;padding:12px 26px;border-radius:99px}"
           + labels + "</style>")
    return h.replace("</head>", css + "</head>")

def st_hero_svg(v: str, tk: dict) -> str:
    """히어로 형태 썸네일 (실제 배치를 단순화한 그림)"""
    k1, k3, acc, hl = tk["k1"], tk["k3"], tk["acc"], tk["hl"]
    bg = f'<defs><linearGradient id="g{v}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{k1}"/><stop offset="1" stop-color="{k3}"/></linearGradient></defs><rect width="200" height="120" rx="10" fill="url(#g{v})"/>'
    person = lambda x_, s=1.0: (f'<circle cx="{x_}" cy="{52 - 8 * (s - 1)}" r="{11 * s:.0f}" fill="#d9c3b0"/><rect x="{x_ - 22 * s:.0f}" y="{64 - 6 * (s - 1):.0f}" width="{44 * s:.0f}" '
                                f'height="{60 * s:.0f}" rx="{18 * s:.0f}" fill="#454b5a"/>')
    book = lambda x_, y_, w=24, r=0: f'<rect x="{x_}" y="{y_}" width="{w}" height="{w * 1.35:.0f}" rx="2" fill="#2b4f9e" stroke="#fff" stroke-width="1" transform="rotate({r} {x_ + w / 2} {y_ + w * .67})"/>'
    line = lambda x_, y_, w, h=4, c="#fff", o=.85: f'<rect x="{x_}" y="{y_}" width="{w}" height="{h}" rx="2" fill="{c}" opacity="{o}"/>'
    btn = lambda x_, y_: f'<rect x="{x_}" y="{y_}" width="22" height="7" rx="3.5" fill="none" stroke="#fff" stroke-width=".8"/><rect x="{x_ + 25}" y="{y_}" width="22" height="7" rx="3.5" fill="{acc}"/>'
    body = {
        "kv_image": '<rect width="200" height="120" rx="10" fill="#6d86a8" opacity=".5"/><circle cx="132" cy="58" r="26" fill="#f2c94c" opacity=".9"/><path d="M96 92 Q132 70 176 88 L176 120 L96 120 Z" fill="#dfe8f3" opacity=".7"/>'
                    + f'<rect width="110" height="120" rx="10" fill="url(#gkx)"/><defs><linearGradient id="gkx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{k1}"/><stop offset="1" stop-color="{k1}" stop-opacity="0"/></linearGradient></defs>'
                    + line(14, 30, 64, 11) + line(14, 48, 52, 5, hl, .9) + line(14, 60, 44, 3) + btn(14, 76),
        "kv_photo": line(64, 12, 72, 2, "#fff", .6) + line(18, 48, 52, 12, "#fff", .95) + line(132, 48, 50, 12, "#fff", .95) + person(100, 1.25) + line(26, 66, 40, 3, acc, .9) + btn(20, 78),
        "kv_split": f'<rect x="16" y="20" width="62" height="40" fill="none" stroke="{acc}" stroke-width="2.5"/>' + line(22, 28, 44, 8) + line(22, 42, 34, 8) + line(16, 68, 50, 4) + line(16, 76, 40, 4) + btn(16, 90) + person(150, 1.25),
        "kv_logo": f'<rect x="66" y="16" width="68" height="46" fill="none" stroke="{acc}" stroke-width="2.5"/>' + line(74, 26, 50, 8) + line(78, 40, 42, 8) + line(76, 72, 48, 4) + line(84, 80, 32, 4) + btn(76, 94),
        "kv_book": line(64, 12, 72, 9) + book(70, 38, 26, -9) + book(104, 38, 26, 9) + book(86, 32, 30) + f'<ellipse cx="100" cy="86" rx="40" ry="4" fill="{acc}" opacity=".6"/>' + line(70, 96, 60, 4) + btn(76, 106),
        "kv_type": line(70, 18, 60, 3, "#fff", .6) + line(30, 36, 140, 14, "#fff", .95) + line(36, 56, 128, 14, hl, .95) + line(76, 82, 48, 3, "#fff", .7) + btn(76, 94) + f'<rect x="0" y="108" width="200" height="1" fill="{acc}"/>',
        "kv_duo": line(16, 24, 56, 10) + line(16, 38, 44, 10) + line(16, 58, 50, 4) + btn(16, 74) + person(130, 1.3) + book(158, 58, 26, 7),
        "kv_stack": line(56, 20, 88, 12) + line(76, 38, 48, 3, acc, .9) + f'<rect x="0" y="62" width="200" height="58" fill="#fff"/>' + line(14, 74, 70, 6, "#222", .9) + line(14, 86, 56, 3, "#888", .9)
                    + "".join(f'<rect x="118" y="{72 + 12 * j}" width="66" height="9" rx="3" fill="#eef2fb"/>' for j in range(3)) + f'<rect x="14" y="98" width="24" height="8" rx="4" fill="{acc}"/>',
        "kv_immersive": '<rect width="200" height="120" rx="10" fill="#5a6b7d" opacity=".55"/><rect width="200" height="120" rx="10" fill="url(#gim)"/>'
                        + f'<defs><linearGradient id="gim" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{k1}"/><stop offset="1" stop-color="{k1}" stop-opacity="0"/></linearGradient></defs>'
                        + line(14, 66, 100, 10) + line(14, 80, 80, 10, hl, .9) + btn(14, 98) + '<circle cx="80" cy="102" r="6" fill="none" stroke="#fff"/><path d="M78 99 L78 105 L83 102 Z" fill="#fff"/>',
    }.get(v, "")
    return f'<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;border-radius:10px">{bg}{body}</svg>'

def st_theme_card(k: str, cur: bool) -> str:
    tk = MM_THEMES[k]["tk"]
    nm = MM_THEMES[k]["name"]
    head, sub = (nm.split(" — ") + [""])[:2]
    return (f'<div style="border-radius:14px;overflow:hidden;border:{"3px solid #2E6BFF" if cur else "1px solid #E3E6EC"};margin-bottom:6px">'
            f'<div style="height:78px;background:linear-gradient(180deg,{tk["k1"]},{tk["k2"]} 60%,{tk["k3"]});position:relative;padding:12px 14px">'
            f'<div style="font:900 17px Pretendard,sans-serif;color:{tk["hon"]};letter-spacing:-.03em">KV TITLE</div>'
            f'<div style="font:600 11px Pretendard,sans-serif;color:{tk["acc"]};margin-top:2px">accent · {tk["acc"]}</div>'
            f'<span style="position:absolute;right:12px;bottom:12px;background:{tk["acc2"]};color:#fff;font:700 10px Pretendard;padding:4px 10px;border-radius:99px">구매하기</span></div>'
            f'<div style="display:flex;height:10px"><i style="flex:1;background:{tk["dk"]}"></i><i style="flex:1;background:{tk["tint"]}"></i><i style="flex:1;background:#fff"></i><i style="flex:1;background:{tk["hl"]}"></i></div>'
            f'<div style="padding:8px 12px;background:#fff"><b style="font-size:13px">{_ehtml.escape(head)}</b><br><span style="font-size:11.5px;color:#6b7280">{_ehtml.escape(sub)}</span></div></div>')

# ── 위젯 도우미: 단계를 오가도 값이 지워지지 않게 '상태 키'와 '위젯 키'를 분리 ──
def _wk(name: str) -> str:
    return f"stw_{st.session_state._st_rev}_{name}"

def st_text(label, key, area=False, height=90, **kw):
    S = st.session_state
    v = S.get(key) if S.get(key) is not None else ""
    nv = (st.text_area(label, str(v), key=_wk(key), height=height, **kw) if area else st.text_input(label, str(v), key=_wk(key), **kw))
    if nv != v:
        S[key] = nv
    return nv

def _st_goto(step: int = None, tab: int = None, sel: int = None):
    S = st.session_state
    if step is not None:
        S.st_step = ST_STEPS[step]
    if tab is not None:
        S.st_tab = ST_TABS[tab]
    if sel is not None:
        S.st_sel = sel
    S._st_rev += 1

# ── 화면 조각 ─────────────────────────────────────────────
def _st_topbar(plan, x, html_export_fn, sb_fn):
    S = st.session_state
    c = st.columns([2.0, 1.25, .5, .5, 1.7, .95, 1.2, 1.05], vertical_alignment="center")
    with c[0]:
        st_text("프로젝트명", "st_name", label_visibility="collapsed", placeholder="프로젝트명 (예: 2028 PUSH-UP 교재 판매)")
    if S._st_save_err:
        c[1].markdown("<span class='savest err'>자동 저장 실패 · 파일로 저장하세요</span>", unsafe_allow_html=True)
    else:
        c[1].markdown(f"<span class='savest'>{'저장됨 ' + S._st_saved_at if S._st_saved_at else '저장 전'}</span>", unsafe_allow_html=True)
    if c[2].button(" ", help="실행 취소", use_container_width=True, disabled=S._st_hi <= 0, key="st_undo_b", icon=":material/undo:"):
        st_undo(); st.rerun()
    if c[3].button(" ", help="다시 실행", use_container_width=True, disabled=S._st_hi >= len(S._st_hist) - 1, key="st_redo_b", icon=":material/redo:"):
        st_redo(); st.rerun()
    dv = c[4].segmented_control("화면", ["PC", "태블릿", "모바일"], default=S.st_device, key=_wk("device"), label_visibility="collapsed") if hasattr(st, "segmented_control") \
        else c[4].radio("화면", ["PC", "태블릿", "모바일"], index=["PC", "태블릿", "모바일"].index(S.st_device), horizontal=True, key=_wk("device"), label_visibility="collapsed")
    if dv and dv != S.st_device:
        S.st_device = dv
    fn = re.sub(r"[\\/:*?\"<>|]", "_", S.st_name or S.ed_label or "PR")
    if plan:
        c[5].download_button("SB 출력", sb_fn(), file_name=f"{fn}_SB.html", mime="text/html", use_container_width=True, key="st_top_sb",
                             help="섹션 번호(S01…)와 레이아웃 이름이 붙은 스토리보드용 HTML")
        c[6].download_button("HTML 내보내기", html_export_fn(), file_name=f"{fn}_미리보기.html", mime="text/html", use_container_width=True,
                             type="primary", key="st_top_html")
    else:
        c[5].button("SB 출력", disabled=True, use_container_width=True, key="st_top_sb_d")
        c[6].button("HTML 내보내기", disabled=True, use_container_width=True, key="st_top_html_d")
    with c[7].popover("프로젝트", use_container_width=True, icon=":material/folder_open:"):
        _st_project_menu()

def _st_project_menu():
    S = st.session_state
    st.markdown("**프로젝트**")
    if st.button("새 프로젝트", use_container_width=True, key="st_newp"):
        st_new_project(); st.rerun()
    st.download_button("프로젝트 파일로 저장 (.json · 이미지 포함)", json.dumps(st_project_dict(), ensure_ascii=False).encode("utf-8"),
                       file_name=f"{S.st_name or S.ed_label or '프로젝트'}.json", mime="application/json", use_container_width=True, key="st_dlp")
    up = st.file_uploader("프로젝트 파일 불러오기 (예전 시안형 .json도 가능)", type=["json"], key=_wk("projup"))
    if up is not None and S.get("_st_loaded_sig") != up.name + str(up.size):
        try:
            d = json.loads(up.getvalue().decode("utf-8"))
            S["_st_loaded_sig"] = up.name + str(up.size)
            st_load_project(d); S["_st_loaded_sig"] = up.name + str(up.size)
        except Exception as e:
            st.error(f"불러오기 실패: {e}")
        else:
            st.rerun()
    lst = st_list_projects()
    if lst:
        st.markdown("**이 서버에 자동 저장된 프로젝트**")
        st.caption("앱이 재시작·재배포되면 지워질 수 있어요. 오래 보관할 작업은 위 '프로젝트 파일 저장'으로 내려받으세요.")
        for pid, name, at, kb in lst[:12]:
            cA, cB = st.columns([3, 1])
            cA.markdown(f"<div style='font-size:13px'><b>{_ehtml.escape(name)}</b><br><span style='color:#888'>{at} · {kb}KB{' · 지금 작업 중' if pid == S.st_pid else ''}</span></div>", unsafe_allow_html=True)
            if cB.button("열기", key=f"st_open_{pid}", disabled=pid == S.st_pid, use_container_width=True):
                try:
                    st_save_project()
                    st_load_project(json.loads((_st_dir() / f"{pid}.json").read_text(encoding="utf-8")))
                except Exception as e:
                    st.error(f"열기 실패: {e}")
                else:
                    st.rerun()
    st.markdown("**버전**")
    vn = st.text_input("버전 이름", key=_wk("vname"), placeholder="예: 1차 시안 (팀장 검토 전)", label_visibility="collapsed")
    if st.button("지금 상태를 버전으로 저장", use_container_width=True, key="st_savever"):
        st_save_version(vn); st.toast("버전을 저장했어요"); st.rerun()
    for k in range(len(S.st_versions) - 1, -1, -1):
        v = S.st_versions[k]
        cA, cB = st.columns([3, 1])
        cA.markdown(f"<div style='font-size:13px'>{_ehtml.escape(v['name'])}<br><span style='color:#888'>{v['at']}</span></div>", unsafe_allow_html=True)
        if cB.button("복원", key=f"st_rv_{k}", use_container_width=True):
            st_restore_version(k); st.rerun()

def st_step_done(plan) -> list:
    S = st.session_state
    req = all(str(S.get(k) or "").strip() for k in ("ed_inst", "ed_label", "ed_subject"))
    blob = json.dumps((plan or {}).get("blocks") or [], ensure_ascii=False)
    return [req, bool(S.st_assets), bool(plan), bool(plan) and not ST_PH_RE.search(blob), bool(plan) and S.get("_st_err_n", 1) == 0, False]

def _st_left(plan):
    S = st.session_state
    cur = ST_STEPS.index(S.st_step) if S.st_step in ST_STEPS else 0
    done = st_step_done(plan)
    st.markdown("<div class='navhd'>작업 단계</div>", unsafe_allow_html=True)
    for n, nm in enumerate(ST_STEPS):
        if n == 1:
            st.markdown("<div class='navhd' style='margin-top:10px'>세부 편집 (필요할 때만)</div>", unsafe_allow_html=True)
        no, title = nm.split(" ", 1)
        mark = "  ✓" if done[n] and n != cur else ""
        if st.button(f"{no}   {title}{mark}", key=f"st_nav_{n}", use_container_width=True, type="primary" if n == cur else "secondary",
                     disabled=(n > 0 and not plan)):
            _st_goto(step=n); st.rerun()
    if not plan:
        return
    st.markdown("<div class='navhd' style='margin-top:18px'>섹션</div>", unsafe_allow_html=True)
    for i, b in enumerate(plan["blocks"]):
        hid = bool(b.get("hidden"))
        nm = st_block_name(b)
        draft = any(_st_is_placeholder(v) for v in b.values()) or b.get("_draft")
        c1, c2 = st.columns([4.2, 1])
        lab = f"{i + 1:02d}  {nm}" + ("  · 작성 전" if draft and not hid else "")
        if c1.button(lab, key=f"st_selb_{i}", use_container_width=True, type="primary" if i == S.st_sel else "secondary",
                     help="숨김 상태" if hid else None):
            _st_goto(step=3, tab=0 if b.get("type") == "hero" else 2, sel=i); st.rerun()
        if b.get("type") != "hero":
            if c2.button(" ", key=f"st_hid_{i}", use_container_width=True, help="페이지에 넣기" if hid else "페이지에서 빼기",
                         icon=":material/visibility_off:" if hid else ":material/visibility:"):
                b["hidden"] = not hid; st.rerun()
    _st_sorter(plan, compact=True)

def _st_iframe(html: str, height: int):
    if hasattr(st, "iframe"):
        st.iframe(html, height=height)
    else:
        _components.html(html, height=height, scrolling=True)

def _st_sorter(plan, compact=False):
    """드래그로 순서 바꾸기 (히어로는 맨 위 고정)"""
    S = st.session_state
    blocks = plan["blocks"]
    rest = list(range(1, len(blocks)))
    labels = [f"{i + 1:02d}  {st_block_name(blocks[i])}{'  (숨김)' if blocks[i].get('hidden') else ''}" for i in rest]
    if _sort_items is not None:
        with st.expander("순서 바꾸기 (드래그)", expanded=not compact):
            sig = _hashlib.md5("|".join(labels).encode()).hexdigest()[:8]
            new = _sort_items(labels, direction="vertical", key=f"st_sort_{'L' if compact else 'M'}_{sig}_{S._st_rev}",
                              custom_style=".sortable-item{font-size:13px;padding:6px 10px;margin:3px 0;border-radius:8px;background:#fff;border:1px solid #e3e6ec;color:#111}"
                                           ".sortable-component{background:transparent;border:0;padding:0}")
            if new and new != labels:
                idx = [int(l.split()[0]) - 1 for l in new]
                sel_b = blocks[S.st_sel] if 0 <= S.st_sel < len(blocks) else None
                plan["blocks"] = [blocks[0]] + [blocks[i] for i in idx]
                if sel_b is not None:
                    S.st_sel = plan["blocks"].index(sel_b)
                S._st_rev += 1
                st.rerun()
    else:
        with st.expander("순서 바꾸기", expanded=not compact):
            st.caption("드래그 기능은 requirements.txt에 streamlit-sortables를 추가하면 켜져요. 지금은 선택한 섹션을 위·아래로 옮깁니다.")
            i = S.st_sel
            cA, cB = st.columns(2)
            if cA.button("▲ 위로", key=f"st_mvup_{compact}", use_container_width=True, disabled=i <= 1):
                blocks[i - 1], blocks[i] = blocks[i], blocks[i - 1]; S.st_sel -= 1; st.rerun()
            if cB.button("▼ 아래로", key=f"st_mvdn_{compact}", use_container_width=True, disabled=i == 0 or i >= len(blocks) - 1):
                blocks[i + 1], blocks[i] = blocks[i], blocks[i + 1]; S.st_sel += 1; st.rerun()

ST_GUIDE_MD = """
1. **입력** — 강사명·과목·강좌명·목적·대상·기획 의도, 원고와 이미지(선택)
2. **한 번에 만들기** — 섹션 선정·순서, 테마, 히어로, 섹션별 레이아웃, 문구까지 자동으로. 자료가 없는 후기·실적·가격 섹션은 만들지 않아요.
3. **고치기** — 왼쪽 섹션 목록에서 고칠 곳만 눌러 수정하고, 확정한 문구는 잠가요. 레이아웃·히어로·테마도 바꿀 수 있어요.
4. **검수** — 오류가 0개가 될 때까지 *수정*을 눌러 고쳐요. 미리보기 왼쪽 아래 배지는 글자마다 실제 배경 대비를 검사한 결과예요.
5. **출력** — *SB 시트*는 기획 SB 초안, *CMS 코드*는 퍼블리셔 전달용, *미리보기 HTML*은 카톡·메일 공유용이에요.
"""

def _st_head(eyebrow: str, title: str, desc: str = ""):
    st.markdown(f"<div class='stphd'><div class='stp-eb'>{eyebrow}</div><div class='stp-t'>{title}</div>" + (f"<div class='stp-d'>{desc}</div>" if desc else "") + "</div>", unsafe_allow_html=True)

def _st_quick_assets():
    """STEP 01 안에서 바로 올리는 강사 사진 · 교재 표지 · KV"""
    S = st.session_state
    cols = st.columns(3)
    for col, (kind, lab, multi) in zip(cols, (("person", "강사 사진 (누끼 PNG 권장)", False), ("book", "교재 표지", True), ("bg", "KV · 배경 이미지", False))):
        with col:
            have = [a_ for a_ in S.st_assets if a_["kind"] == kind]
            up = st.file_uploader(lab, type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=multi, key=_wk(f"q_{kind}"))
            files = (up or []) if multi else ([up] if up else [])
            if files:
                sig = kind + "|".join(f.name + str(f.size) for f in files)
                if S.get(f"_st_q_{kind}") != sig:
                    S[f"_st_q_{kind}"] = sig
                    for f in files:
                        na = st_asset_add(f.getvalue(), f.name, kind)
                        if kind in ("person", "bg"):
                            for o in S.st_assets:
                                if o["kind"] == kind:
                                    o["main"] = o["id"] == na["id"]
                    st_sync_assets(); S._st_rev += 1; st.rerun()
            if have:
                st.image([a_["data"] for a_ in have[:3]], width=70)
                st.caption(f"{len(have)}개 · 자세한 관리는 STEP 02")

def _st_step1(plan):
    S = st.session_state
    built = bool(plan and plan.get("_built_at"))
    _st_head("STEP 01", "강좌 정보 입력", "필수 정보와 원고·이미지만 넣으면 AI가 섹션 구성부터 문구·디자인·레이아웃까지 한 번에 만들어요.")
    if built:
        sk = plan.get("_skipped") or []
        n_on = sum(1 for b in plan["blocks"] if not b.get("hidden"))
        st.markdown(f"<div class='donecard'><b>페이지를 만들었어요</b><span>{plan['_built_at'][5:16]} · 섹션 {n_on}개 · {MM_THEMES.get(plan.get('theme'), {}).get('name', '')}"
                    f" · 히어로: {MM_HERO_LABELS.get(next((b.get('variant') for b in plan['blocks'] if b.get('type') == 'hero'), ''), '')}</span>"
                    + (f"<span>자료가 없어 뺀 섹션: {', '.join(sk)} — 자료를 넣고 다시 만들거나 STEP 03에서 추가</span>" if sk else "")
                    + ("<span class='warn'>아직 [자리표시] 문구가 남아 있어요" + (" — API 키가 없어 문구를 쓰지 못했어요. 왼쪽 위 ≫ › 설정에서 키를 넣고 다시 누르면 문구까지 써요." if not st_has_ai() else ". 검수에서 확인하세요.") + "</span>"
                       if ST_PH_RE.search(json.dumps(plan.get("blocks"), ensure_ascii=False)) else "")
                    + "</div>", unsafe_allow_html=True)
        cA, cB = st.columns(2)
        if cA.button("검수 결과 보기", key="st_go5", use_container_width=True):
            _st_goto(step=4); st.rerun()
        if cB.button("섹션 직접 고치기", key="st_go4", use_container_width=True):
            _st_goto(step=3, tab=2, sel=1 if len(plan["blocks"]) > 1 else 0); st.rerun()
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        st_text("강사명 *", "ed_inst", placeholder="예: 고연승")
    with c2:
        st_text("과목 *", "ed_subject", placeholder="예: 영어")
    with c3:
        yrs = [default_target_year() + d for d in (-1, 0, 1, 2)]
        cur = S.get("target_year") or default_target_year()
        y = st.selectbox("학년도 *", yrs, index=yrs.index(cur) if cur in yrs else 1, key=_wk("year"), format_func=lambda v: f"{v}학년도")
        if y != S.get("target_year"):
            S.target_year = y
    c4, c5 = st.columns(2)
    with c4:
        st_text("강좌명 (워드마크) *", "ed_label", placeholder="예: PUSH-UP 3000")
    with c5:
        st_text("수강 대상 *", "ed_target", placeholder="예: 고3·N수 / 영어 3~5등급")
    pp = list(ST_PURPOSES)
    pur = st.segmented_control("페이지 목적 *", pp, default=S.st_purpose if S.st_purpose in pp else pp[1], key=_wk("purpose"))
    if pur and pur != S.st_purpose:
        S.st_purpose = pur
    st_text("핵심 기획 의도 *", "ed_intent", area=True, height=76, placeholder="이 페이지로 학생에게 전하고 싶은 한두 문장. 히어로 설명과 프롤로그의 출발점이 돼요.")
    st_text("강좌 특징 · 원고", "ed_memo", area=True, height=130, placeholder="차별점, 수업 방식, 교재 구성, 강사가 하고 싶은 말을 자유롭게. 많이 넣을수록 문구가 정확해져요.\n회차·비율·가격 같은 숫자는 여기 적은 것만 페이지에 들어가요.")
    st.markdown("<div class='subhd'>이미지 (선택)</div>", unsafe_allow_html=True)
    _st_quick_assets()
    with st.expander("자료가 있으면 섹션이 추가돼요 — 후기 · 이력 · 실적 · FAQ · 라인업 · 영상", expanded=False):
        st_text("실제 수강후기 ('강좌 | 이름 | 후기' 한 줄씩 · 원문 그대로)", "ed_reviews", area=True, height=80)
        st_text("강사 이력 (한 줄에 하나)", "ed_career", area=True, height=70)
        st_text("숫자 실적 ('숫자 | 단위 | 설명 (출처)')", "ed_stats", area=True, height=60, placeholder="98 | % | 강의 만족도 (2027 수강생 설문)")
        st_text("자주 묻는 질문 ('질문 | 답' 한 줄씩)", "ed_faq", area=True, height=60)
        st_text("강좌 라인업 (한 줄에 하나, 괄호에 단계)", "ed_courses", area=True, height=70, placeholder="KEY STEP (기초)\nSURFING (실전)")
        st_text("교재 정보 ('교재명: 구성, 구성')", "ed_books", area=True, height=60)
        st_text("OT 영상 링크 (유튜브)", "ed_video")
        st_text("핵심 컨셉 (선택)", "ed_concept", placeholder="예: 기본기, 밀도, 속도")
        tones = list(ED_TONES)
        tn = st.selectbox("카피 톤", tones, index=tones.index(S.ed_tone) if S.ed_tone in tones else 0, key=_wk("tone"))
        if tn != S.ed_tone:
            S.ed_tone = tn
    with st.expander("구매 · 혜택 (입력하면 구매 박스가 들어가요)", expanded=False):
        st_text("상품명", "ed_pass_name", placeholder="예: PUSH-UP 3000 교재패스 (총 2권)")
        st_text("구성 (한 줄에 하나)", "ed_pass_inc", area=True, height=60)
        c5, c6, c7 = st.columns(3)
        with c5:
            st_text("정가", "ed_pass_orig", placeholder="169,000원")
        with c6:
            st_text("판매가", "ed_pass_price", placeholder="152,100원")
        with c7:
            st_text("할인 표시", "ed_pass_disc", placeholder="10%")
        st_text("구매 링크 (https://)", "ed_pass_link")
        st_text("구매 안내 문구", "ed_pass_note")
        st_text("혜택 · 이벤트 ('항목: 내용' 한 줄씩)", "ed_benefit", area=True, height=60)
        st_text("유의사항 (한 줄에 하나)", "ed_notice", area=True, height=70)
    ok = all(str(S.get(k) or "").strip() for k in ("ed_inst", "ed_label", "ed_subject"))
    lab = "✨ 한 번에 전체 페이지 다시 만들기" if plan else "✨ 한 번에 전체 페이지 만들기"
    if st.button(lab, type="primary", use_container_width=True, disabled=not ok, key="st_build"):
        with st.status("페이지를 만드는 중…", expanded=True) as stt:
            try:
                S.ed_plan = st_build_full(lambda t: stt.write(t))
                S.st_sel, S._st_compare = 0, False
                stt.update(label="완성했어요", state="complete")
                S._st_rev += 1
                st.rerun()
            except Exception as e:
                stt.update(label="만들지 못했어요", state="error")
                st.error(f"생성 실패: {e}")
    if not ok:
        st.caption("강사명 · 과목 · 강좌명을 넣으면 눌러져요.")
    elif plan:
        st.caption("다시 만들면 구성·문구·디자인을 새로 짜요. 잠근 문구는 그대로 유지돼요.")
    with st.expander("처음 쓰신다면 — 실무 적용 순서", expanded=False):
        st.markdown(ST_GUIDE_MD)

def _st_step2(plan):
    S = st.session_state
    _st_head("STEP 02", "이미지 · 자료", "끌어다 놓으면 올라가요. 강사 사진·교재 표지는 원본 그대로 쓰고, 이미지 위에 글자를 만들지 않아요.")
    kinds = list(ST_ASSET_KINDS)
    kd = st.radio("올릴 자료 종류", kinds, horizontal=True, format_func=lambda k: ST_ASSET_KINDS[k][0], key=_wk("akind"))
    st.caption(f"쓰이는 곳: {ST_ASSET_KINDS[kd][1]}" + (" · 배경을 지운 누끼 PNG 권장" if kd == "person" else " · 16:9 가로 이미지 권장" if kd == "bg" else ""))
    ups = st.file_uploader("이미지 끌어다 놓기", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True, key=_wk(f"aup_{kd}"))
    if ups:
        sig = "|".join(f.name + str(f.size) for f in ups) + kd
        if S.get("_st_up_sig") != sig:
            S["_st_up_sig"] = sig
            for f in ups:
                try:
                    st_asset_add(f.getvalue(), f.name, kd)
                except Exception as e:
                    st.error(f"{f.name}: {e}")
            st_sync_assets(); S._st_rev += 1
            st.rerun()
    use = st_asset_usage(plan)
    if not S.st_assets:
        st.info("아직 자료가 없어요. 이미지가 없어도 '중앙 워드마크 강조형'·'대형 타이포형' 히어로로 페이지를 만들 수 있어요.")
    for kind in kinds:
        lst = [a for a in S.st_assets if a["kind"] == kind]
        if not lst:
            continue
        st.markdown(f"**{ST_ASSET_KINDS[kind][0]}** · {len(lst)}개")
        cols = st.columns(3)
        for n, a in enumerate(lst):
            with cols[n % 3]:
                st.image(a["data"], use_container_width=True)
                u = use.get(a["id"])
                st.markdown(f"<div style='font-size:11.5px;line-height:1.4'><b>{_ehtml.escape(a['name'][:22])}</b><br>{a['w']}×{a['h']} · {a['kb']}KB"
                            + (f"<br><span style='color:#16a34a'>● 사용 중: {_ehtml.escape(', '.join(u))}</span>" if u else "<br><span style='color:#9aa3ad'>○ 미사용</span>")
                            + ("<br><span style='color:#2E6BFF'>★ 대표 이미지</span>" if a.get("main") and kind in ("person", "bg") else "") + "</div>", unsafe_allow_html=True)
                b1, b2 = st.columns(2)
                if kind in ("person", "bg") and not a.get("main"):
                    if b1.button("★", key=f"st_am_{a['id']}", help="대표로 지정 (히어로에 쓰임)", use_container_width=True):
                        for o in S.st_assets:
                            if o["kind"] == kind:
                                o["main"] = o["id"] == a["id"]
                        st_sync_assets(); st.rerun()
                if b2.button("🗑", key=f"st_ad_{a['id']}", help="삭제 (실행 취소로 되돌릴 수 있어요)", use_container_width=True):
                    S.st_assets = [o for o in S.st_assets if o["id"] != a["id"]]
                    for bb in (plan or {}).get("blocks") or []:
                        if bb.get("_img") == a["id"]:
                            bb.pop("_img", None)
                    st_sync_assets(); st.rerun()
                rp = st.file_uploader("교체", type=["png", "jpg", "jpeg", "webp"], key=_wk(f"arp_{a['id']}"), label_visibility="collapsed")
                if rp is not None:
                    na = st_asset_add(rp.getvalue(), rp.name, kind)
                    if na["id"] != a["id"]:
                        S.st_assets = [o for o in S.st_assets if o["id"] != na["id"]]
                        na["main"] = a.get("main")
                        S.st_assets = [na if o["id"] == a["id"] else o for o in S.st_assets]
                    for bb in (plan or {}).get("blocks") or []:
                        if bb.get("_img") == a["id"]:
                            bb["_img"] = na["id"]
                    st_sync_assets(); S._st_rev += 1; st.rerun()
    st.markdown("---")
    st.markdown("**영상 · 후기 자료**")
    st_text("OT 영상 링크 (유튜브)", "ed_video", placeholder="https://youtu.be/...")
    st_text("실제 수강후기 ('강좌 | 이름 | 후기' 한 줄씩 · 원문 그대로 표시)", "ed_reviews", area=True, height=90)
    with st.expander("AI로 배경 이미지 만들기 (사람·글자 없는 배경만)", expanded=False):
        prov = {"gemini": "Gemini", "openai": "OpenAI", "manual": "프롬프트만 복사"}
        S.ed_img_provider = st.radio("생성 방식", list(prov), index=list(prov).index(S.ed_img_provider) if S.ed_img_provider in prov else 0,
                                     horizontal=True, format_func=lambda k: prov[k], key=_wk("prov"))
        if not S.ed_img_prompts and plan:
            S.ed_img_prompts = img_prompts_template(plan)
        S.ed_img_prompts["hero_bg"] = st.text_area("히어로 배경 프롬프트", (S.ed_img_prompts or {}).get("hero_bg", ""), height=90, key=_wk("ip_bg"))
        if plan and st_has_ai() and st.button("컨셉으로 프롬프트 자동 작성", key="st_ipauto"):
            with st.spinner("작성 중..."):
                S.ed_img_prompts = img_prompts_auto(plan); S._st_rev += 1; st.rerun()
        if S.ed_img_provider != "manual" and st.button("배경 생성해서 자료함에 추가", key="st_igen", type="primary"):
            with st.spinner("생성 중... (20~60초)"):
                try:
                    uri = img_generate(S.ed_img_provider, S.ed_img_prompts["hero_bg"], "hero_bg")
                    a = _st_asset_from_uri(uri, "AI 히어로 배경", "bg")
                    if not any(o["kind"] == "bg" for o in S.st_assets):
                        a["main"] = True
                    S.st_assets.append(a); st_sync_assets(); st.rerun()
                except Exception as e:
                    st.error(f"생성 실패: {e}")
        st.caption("API 키는 왼쪽 사이드바 ⚙️ 설정에서 넣어요. 키가 없으면 프롬프트를 복사해 Gemini·ChatGPT 앱에서 만든 뒤 위에서 '히어로 배경'으로 올리세요.")
    if plan and st.button("다음 단계: 페이지 구조", use_container_width=True, key="st_n2"):
        _st_goto(step=2); st.rerun()

def _st_section_actions(plan, i, where="s3"):
    S = st.session_state
    b = plan["blocks"][i]
    is_hero = b.get("type") == "hero"
    r1, r2 = st.columns(2), st.columns(2)
    c = [r1[0], r1[1], r2[0], r2[1]]
    if c[0].button("숨기기" if not b.get("hidden") else "다시 표시", key=f"{where}_h_{i}", use_container_width=True, disabled=is_hero):
        b["hidden"] = not b.get("hidden"); st.rerun()
    if c[1].button("복제", key=f"{where}_c_{i}", use_container_width=True, disabled=is_hero):
        nb = _copy.deepcopy(b); nb.pop("_alts", None)
        plan["blocks"].insert(i + 1, nb); S.st_sel = i + 1; S._st_rev += 1; st.rerun()
    if c[2].button("삭제", key=f"{where}_d_{i}", use_container_width=True, disabled=is_hero):
        plan["blocks"].pop(i); S.st_sel = max(0, min(i, len(plan["blocks"]) - 1)); S._st_rev += 1; st.rerun()
    if c[3].button("이 섹션 다시 생성", key=f"{where}_r_{i}", use_container_width=True, disabled=not st_has_ai() or b.get("type") in ED_AUTO_BLOCKS,
                   help="이 섹션만 AI로 다시 씁니다 (🔒 잠근 문구는 유지)" if st_has_ai() else "⚙️ 설정에서 API 키를 넣으면 사용할 수 있어요"):
        with st.spinner("이 섹션을 다시 쓰는 중..."):
            try:
                plan["blocks"][i] = st_regen_section(plan, i, S.get(f"st_rq_{i}", "")); S._st_rev += 1; st.rerun()
            except Exception as e:
                st.error(f"실패: {e}")

def _st_step3(plan):
    S = st.session_state
    _st_head("STEP 03", "페이지 구조", f"{S.st_purpose} 추천 구성에서 섹션을 더하고 빼고, 순서를 바꾸세요.")
    c1, c2 = st.columns(2)
    if c1.button("AI로 빈 섹션 채우기", type="primary", use_container_width=True, disabled=not st_has_ai(), key="st_fill",
                 help="[ ] 자리표시가 있는 섹션만 씁니다" if st_has_ai() else "⚙️ 설정에서 Groq API 키를 넣으면 사용할 수 있어요"):
        with st.spinner("목적과 기획 정보에 맞춰 섹션 문구를 쓰는 중... (1~2분)"):
            try:
                S.ed_plan = st_ai_fill(plan, only_draft=True); S._st_rev += 1; st.rerun()
            except Exception as e:
                st.error(f"생성 실패: {e}")
    if c2.button("전체 다시 쓰기", use_container_width=True, disabled=not st_has_ai(), key="st_fill_all",
                 help="모든 섹션을 다시 씁니다. 🔒 잠근 문구·고른 히어로·테마·이미지는 그대로예요."):
        with st.spinner("전체 문구를 다시 쓰는 중... (1~3분)"):
            try:
                S.ed_plan = st_ai_fill(plan, only_draft=False); S._st_rev += 1; st.rerun()
            except Exception as e:
                st.error(f"생성 실패: {e}")
    if not st_has_ai():
        st.caption("API 키가 없어도 섹션 구성·직접 입력·미리보기·출력은 모두 쓸 수 있어요.")
    if st.button("섹션 레이아웃 자동으로 다시 배치", use_container_width=True, key="st_relay",
                 help="직접 고른 레이아웃은 그대로 두고, 나머지를 반복되지 않게 다시 골라요"):
        mm_assign_layouts(plan["blocks"], seed=random.randint(0, 99999)); S._st_rev += 1; st.rerun()
    if st.button(f"목적 추천 구성으로 다시 짜기 ({S.st_purpose})", use_container_width=True, key="st_repurp"):
        S.ed_plan = st_apply_purpose(plan, S.st_purpose); S.ed_plan["_purpose"] = S.st_purpose; S._st_rev += 1; st.rerun()
    st.markdown("**섹션 추가**")
    libk = [k for k in ST_LIBRARY if k != "hero"]
    needs = ed_block_needs()
    cA, cB = st.columns([2.4, 1])
    with cA:
        sel = st.selectbox("섹션 라이브러리", libk, key=_wk("lib"), label_visibility="collapsed",
                           format_func=lambda k: f"{ST_LIBRARY[k][0]} — {ST_LIBRARY[k][2]}")
    miss = needs.get(ST_LIBRARY[sel][1], "")
    if cB.button("추가", use_container_width=True, key="st_add"):
        nb = st_block_template(sel)
        pos = next((n for n, b in enumerate(plan["blocks"]) if b.get("type") in ("closing", "notice")), len(plan["blocks"]))
        plan["blocks"].insert(pos, nb); S.st_sel = pos; S._st_rev += 1; st.rerun()
    if miss:
        st.caption(f"ℹ️ 이 섹션은 '{miss}' 정보가 있어야 내용이 채워져요. {ED_NEEDS_HELP.get(ST_LIBRARY[sel][1], '')}")
    st.markdown("**섹션 순서**")
    _st_sorter(plan)
    if 0 <= S.st_sel < len(plan["blocks"]):
        b = plan["blocks"][S.st_sel]
        st.markdown(f"**선택한 섹션 · {S.st_sel + 1:02d} {st_block_name(b)}**")
        _st_section_actions(plan, S.st_sel, "s3")
        if st.button("이 섹션 편집하기", use_container_width=True, key="st_goedit"):
            _st_goto(step=3, tab=0 if b.get("type") == "hero" else 2); st.rerun()

def _st_hero_tab(plan, x):
    S = st.session_state
    hero_i = next((n for n, b in enumerate(plan["blocks"]) if b.get("type") == "hero"), None)
    if hero_i is None:
        st.warning("히어로 섹션이 없어요."); return
    hb = plan["blocks"][hero_i]
    tk = MM_THEMES[plan.get("theme") if plan.get("theme") in MM_THEMES else "mm_ocean"]["tk"]
    reco = st_hero_reco(x)
    usable = [v for v in reco if st_hero_usable(v, x)]
    locked = [v for v in MM_HERO_ORDER if v not in usable]
    st.caption("올린 이미지에 맞는 형태부터 보여줘요. 고르면 바로 반영되고, 이미지를 바꿔도 직접 고른 형태는 유지돼요.")
    cols = st.columns(2)
    for n, v in enumerate(usable + locked):
        ok = v in usable
        with cols[n % 2]:
            cur = hb.get("variant") == v
            badge = "추천" if ok and v in usable[:2] else ""
            st.markdown(f"<div class='hcard{' on' if cur else ''}{' off' if not ok else ''}'>{st_hero_svg(v, tk)}"
                        f"<div class='hcard-t'><b>{MM_HERO_LABELS[v]}</b>{f'<span>{badge}</span>' if badge else ''}</div>"
                        f"<p>{MM_HERO_DESC[v]}</p>"
                        + ("" if ok else "<p class='need'>필요: " + ", ".join({"photo": "강사 누끼", "book": "교재 표지", "bg": "KV·배경 이미지"}[r] for r in MM_HERO_NEEDS[v]) + "</p>")
                        + "</div>", unsafe_allow_html=True)
            if st.button("적용됨" if cur else "적용", key=f"st_hero_{v}", use_container_width=True, type="primary" if cur else "secondary", disabled=cur or not ok):
                hb["variant"] = v; plan["_hero_manual"] = True; S.st_sel = hero_i; st.rerun()
    if st.button("실제 모습으로 비교하기", key="st_cmp", use_container_width=True, icon=":material/compare:"):
        S._st_compare = True; st.rerun()
    v = hb.get("variant")
    if v in ("kv_image", "kv_immersive"):
        st.markdown("<div class='subhd'>KV 배치</div>", unsafe_allow_html=True)
        if v == "kv_image":
            pos_opts = {"left": "왼쪽", "center": "가운데", "right": "오른쪽", "bottom": "아래"}
            pv = st.segmented_control("문구 위치", list(pos_opts), default=hb.get("text_pos") or "left", format_func=lambda o: pos_opts[o], key=_wk("kv_pos"))
            if pv and pv != (hb.get("text_pos") or "left"):
                hb["text_pos"] = pv; st.rerun()
            st.caption("KV의 주인공(캐릭터·사물)과 겹치지 않는 쪽을 고르세요. 모바일에서는 이미지 아래로 문구가 내려가요.")
        fo = {"left": "왼쪽", "center": "가운데", "right": "오른쪽"}
        fv = st.segmented_control("이미지 초점", list(fo), default=hb.get("focus") or "center", format_func=lambda o: fo[o], key=_wk("kv_focus"))
        if fv and fv != (hb.get("focus") or "center"):
            hb["focus"] = fv; st.rerun()
        if v == "kv_image" and x.get("photo"):
            wp = st.toggle("강사 사진도 함께 넣기", value=bool(hb.get("with_photo")), key=_wk("kv_wph"),
                           help="KV에 이미 인물·캐릭터가 크게 있으면 끄는 걸 권해요")
            if wp != bool(hb.get("with_photo")):
                hb["with_photo"] = wp; st.rerun()
    st.markdown("<div class='subhd'>히어로 문구</div>", unsafe_allow_html=True)
    _st_block_editor(plan, hero_i)

def _st_theme_tab(plan):
    S = st.session_state
    st.caption("하나의 테마가 색·서체·버튼·카드·섹션 스타일을 페이지 전체에 통일해서 적용해요.")
    cols = st.columns(2)
    for n, k in enumerate(MM_THEMES):
        with cols[n % 2]:
            cur = plan.get("theme") == k
            st.markdown(st_theme_card(k, cur), unsafe_allow_html=True)
            if st.button("✓ 선택됨" if cur else "선택", key=f"st_th_{k}", use_container_width=True, disabled=cur, type="primary" if cur else "secondary"):
                hv = next((b.get("variant") for b in plan["blocks"] if b.get("type") == "hero"), None)
                plan["theme"] = plan["pack"] = k
                S["_ed_theme_cur"] = k
                for b in plan["blocks"]:
                    if b.get("type") == "hero" and hv not in MM_THEMES[k]["heroes"]:
                        b["variant"] = ST_PURPOSE_HERO.get(S.st_purpose, "kv_split")
                st.rerun()
    st.markdown("<div class='subhd'>브랜드 컬러</div>", unsafe_allow_html=True)
    on = st.checkbox("포인트 색을 브랜드 컬러로 바꾸기 (버튼·강조·빛 번짐)", value=bool(plan.get("brand")), key=_wk("brand_on"))
    if on:
        col = st.color_picker("브랜드 컬러", plan.get("brand") or "#2E5BFF", key=_wk("brand"))
        if col != plan.get("brand"):
            plan["brand"] = col; st.rerun()
        if _st_contrast(col) < 3:
            st.caption(f"⚠️ 이 색 위의 흰 글자 대비가 {_st_contrast(col):.1f}:1로 낮아요. 버튼에는 더 진한 톤이 자동으로 쓰여요.")
    elif plan.get("brand"):
        plan.pop("brand", None); st.rerun()
    with st.expander("고급 설정", expanded=False):
        fx = st.toggle("스크롤 효과 (떠오르기 · 숫자 카운트)", value=plan.get("fx", True), key=_wk("fx"))
        if fx != plan.get("fx", True):
            plan["fx"] = fx; st.rerun()
        _hopts = ["테마 기본", "고딕 (Pretendard)", "명조 (Noto Serif KR)"]
        hs = st.radio("한글 제목 서체", _hopts, index={"sans": 1, "serif": 2}.get(plan.get("head"), 0), horizontal=True, key=_wk("head"))
        hv = {1: "sans", 2: "serif"}.get(_hopts.index(hs))
        if hv != plan.get("head"):
            plan["head"] = hv; st.rerun()

def _st_list_editor(b, i, k, items):
    """목록(dict 여러 개) 칸을 항목별 입력칸으로"""
    S = st.session_state
    fv = S._st_fv.get(f"{i}_{k}", 0)
    keys = []
    for it in items:
        for kk, vv in it.items():
            if isinstance(vv, str) and kk not in keys:
                keys.append(kk)
    changed = False
    for j, it in enumerate(items):
        st.markdown(f"<div style='font-size:12px;color:#6b7280;margin-top:6px'>{ED_FIELD_LABELS.get(k, k)} {j + 1}</div>", unsafe_allow_html=True)
        for kk in keys:
            v = it.get(kk, "")
            if not isinstance(v, str):
                continue
            nv = st.text_input(ED_FIELD_LABELS.get(kk, kk), v, key=_wk(f"li_{i}_{k}_{j}_{kk}_{fv}"))
            if nv != v:
                it[kk] = nv; changed = True
        for kk, vv in it.items():
            if isinstance(vv, list) and all(isinstance(t, str) for t in vv):
                nv = [t for t in st.text_area(f"{ED_FIELD_LABELS.get(kk, kk)} (한 줄에 하나)", "\n".join(vv), key=_wk(f"li_{i}_{k}_{j}_{kk}_{fv}"), height=70).splitlines() if t.strip()]
                if nv != vv:
                    it[kk] = nv; changed = True
        if st.button("－ 이 항목 빼기", key=_wk(f"lirm_{i}_{k}_{j}_{fv}")):
            items.pop(j); S._st_fv[f"{i}_{k}"] = fv + 1; st.rerun()
    if st.button(f"＋ {ED_FIELD_LABELS.get(k, k)} 항목 추가", key=_wk(f"liadd_{i}_{k}_{fv}")):
        items.append({kk: "" for kk in keys} or {"title": ""}); S._st_fv[f"{i}_{k}"] = fv + 1; st.rerun()
    return changed

def _st_block_editor(plan, i):
    S = st.session_state
    b = plan["blocks"][i]
    t = b.get("type")
    locks = b.setdefault("_locks", [])
    if t in ("notice",):
        st.caption("유의사항은 STEP 01 › 구매 · 혜택의 '유의사항' 칸 내용이 그대로 들어가요.")
        return
    if t in ("reviews", "credentials", "stats", "faq"):
        src = {"reviews": "STEP 02 › 실제 수강후기", "credentials": "STEP 01 › 강사 이력", "stats": "STEP 01 › 숫자 실적", "faq": "STEP 01 › 자주 묻는 질문"}[t]
        st.caption(f"이 섹션의 내용은 {src} 칸의 입력값이 그대로 들어가요 (지어내지 않음). 아래에서는 제목만 바꿀 수 있어요.")
    alts = b.get("_alts") or {}
    skip = {"type", "hidden", "variant", "layout", "wordmark", "mm_layout", "text_pos", "focus", "with_photo"}
    _pri = ["kicker", "slogan", "en_line", "sub", "title", "title_ko", "title_en", "line", "lead", "body", "pre", "script", "closing", "result"]
    keys_ = [kk for kk in list(b.keys()) if kk not in skip and not str(kk).startswith("_")]
    keys_.sort(key=lambda kk: (_pri.index(kk) if kk in _pri else 50 if kk != "nav" else 99))
    for k in keys_:
        v = b.get(k)
        fv = S._st_fv.get(f"{i}_{k}", 0)
        lab = ED_KEY_FIELDS.get(t, {}).get(k) or ED_FIELD_LABELS.get(k, k)
        if isinstance(v, str):
            nv = (st.text_area(lab, v, key=_wk(f"f_{i}_{k}_{fv}"), height=80) if len(v) > 38 or k in ("body",)
                  else st.text_input(lab, v, key=_wk(f"f_{i}_{k}_{fv}")))
            h2, h3, _h4 = st.columns([1.1, 1.5, 1.4], vertical_alignment="center")
            lk = h2.toggle("잠금", value=k in locks, key=_wk(f"lk_{i}_{k}_{fv}"), help="잠그면 AI 다시 쓰기에서 이 문구를 바꾸지 않아요")
            if lk != (k in locks):
                (locks.append(k) if lk else locks.remove(k)); st.rerun()
            if k != "nav" and h3.button("AI 후보 3개", key=_wk(f"cd_{i}_{k}_{fv}"), use_container_width=True, disabled=not st_has_ai(),
                                        help=None if st_has_ai() else "⚙️ 설정에서 API 키를 넣으면 사용할 수 있어요"):
                with st.spinner("후보를 쓰는 중..."):
                    try:
                        cs = st_field_cands(plan, i, k)
                        b.setdefault("_alts", {})[k] = {"opts": [v] + cs, "why": ""}
                        st.rerun()
                    except Exception as e:
                        st.error(f"실패: {e}")
            if nv != v:
                b[k] = nv; b.pop("_draft", None)
            opts = (alts.get(k) or {}).get("opts") or []
            if len(opts) > 1:
                pick = st.radio(f"후보 비교 — {lab}", opts, index=opts.index(b[k]) if b[k] in opts else 0, key=_wk(f"pk_{i}_{k}_{fv}"),
                                help="고르면 바로 미리보기에 반영돼요")
                if pick != b[k]:
                    b[k] = pick; b.pop("_draft", None); S._st_fv[f"{i}_{k}"] = fv + 1; st.rerun()
        elif isinstance(v, list) and all(isinstance(x_, str) for x_ in v):
            nv = [x_ for x_ in st.text_area(f"{lab} (한 줄에 하나)", "\n".join(v), key=_wk(f"f_{i}_{k}_{fv}"), height=90).splitlines() if x_.strip()]
            if nv != v:
                b[k] = nv; b.pop("_draft", None)
        elif isinstance(v, list) and v and all(isinstance(x_, dict) for x_ in v) and \
                all(isinstance(vv, (str, list)) and (isinstance(vv, str) or all(isinstance(z, str) for z in vv)) for it in v for vv in it.values()):
            with st.expander(f"{lab} ({len(v)}개)", expanded=True):
                if _st_list_editor(b, i, k, v):
                    b.pop("_draft", None)
        else:
            raw = st.text_area(f"{lab} (고급 · JSON)", json.dumps(v, ensure_ascii=False, indent=1), key=_wk(f"f_{i}_{k}_{fv}"), height=140)
            try:
                nv = json.loads(raw)
                if nv != v:
                    b[k] = nv
            except Exception:
                st.caption("⚠️ JSON 형식이 맞지 않아 이전 값을 유지합니다.")
    st.text_input("다시 생성 요청 (선택)", key=f"st_rq_{i}", placeholder="예: 더 짧게 / 학생 고민에서 시작해서")

def _st_design_box(plan, i):
    S = st.session_state
    b = plan["blocks"][i]
    s_ = b.setdefault("_style", {})
    st.markdown("**섹션 디자인**")
    c1, c2, c3 = st.columns(3)
    tones = {"": "자동", "light": "밝게", "tint": "연한 색", "dark": "어둡게"}
    tv = c1.selectbox("배경 톤", list(tones), index=list(tones).index(s_.get("tone", "")) if s_.get("tone", "") in tones else 0,
                      format_func=lambda o: tones[o], key=_wk(f"tone_{i}"), disabled=b.get("type") == "hero")
    sizes = {"": "보통", "s": "작게", "l": "크게"}
    sv = c2.selectbox("제목 크기", list(sizes), index=list(sizes).index(s_.get("size", "")) if s_.get("size", "") in sizes else 0,
                      format_func=lambda o: sizes[o], key=_wk(f"size_{i}"))
    aligns = {"": "가운데", "left": "왼쪽"}
    av = c3.selectbox("정렬", list(aligns), index=list(aligns).index(s_.get("align", "")) if s_.get("align", "") in aligns else 0,
                      format_func=lambda o: aligns[o], key=_wk(f"align_{i}"), disabled=b.get("type") == "hero")
    for kk, vv in (("tone", tv), ("size", sv), ("align", av)):
        if vv != s_.get(kk, ""):
            if vv:
                s_[kk] = vv
            else:
                s_.pop(kk, None)
    if b.get("type") in MM_LAYOUTS and plan.get("theme") in MM_THEMES:
        lopts = [k for k, _, _ in MM_LAYOUTS[b["type"]]]
        curl = b.get("mm_layout") if b.get("mm_layout") in lopts else lopts[0]
        lv = st.selectbox("레이아웃", lopts, index=lopts.index(curl), format_func=lambda o: MM_LAYOUT_NAME[b["type"]][o] + (" — 자동 선택" if (o == curl and not b.get("_lay_manual")) else ""),
                          key=_wk(f"mlay_{i}"))
        if lv != curl:
            b["mm_layout"], b["_lay_manual"] = lv, True; st.rerun()
    kw = st.text_input("강조 키워드 (쉼표로 여러 개 · 제목에서 포인트 색으로)", b.get("_kw", ""), key=_wk(f"kw_{i}"))
    if kw != b.get("_kw", ""):
        b["_kw"] = kw
    if plan.get("theme") not in MM_THEMES and b.get("type") in ED_LAYOUT_BLOCKS:
        labels = ED_LAYOUT_BLOCKS[b["type"]].split(" / ")
        opts = ["a", "b", "c"][:len(labels)]
        lv = st.radio("레이아웃", opts, index=opts.index(b.get("layout")) if b.get("layout") in opts else 0, horizontal=True,
                      format_func=lambda o: labels[opts.index(o)], key=_wk(f"lay_{i}"))
        if lv != b.get("layout"):
            b["layout"] = lv
    kinds = ST_ASSET_FOR_TYPE.get(b.get("type")) or tuple(ST_ASSET_KINDS)
    pool = [a for a in S.st_assets if a["kind"] in kinds]
    if pool or b.get("_img"):
        ids = [""] + [a["id"] for a in pool]
        names = {a["id"]: f"{ST_ASSET_KINDS[a['kind']][0]} · {a['name'][:24]}" for a in pool}
        cur = b.get("_img", "") if b.get("_img", "") in ids else ""
        iv = st.selectbox("섹션 이미지", ids, index=ids.index(cur), key=_wk(f"img_{i}"),
                          format_func=lambda o: names.get(o, "기본 (자료함 대표 이미지 · 없으면 이미지 없음)"))
        if iv != cur:
            if iv:
                b["_img"] = iv
            else:
                b.pop("_img", None)
            st.rerun()
        if iv:
            st.image(next(a["data"] for a in pool if a["id"] == iv), width=160)

def _st_step4(plan, x):
    S = st.session_state
    _st_head("STEP 04", "디자인 · 문구")
    cur = ST_TABS.index(S.st_tab) if S.st_tab in ST_TABS else 0
    tab = st.segmented_control("편집 메뉴", ST_TABS, default=ST_TABS[cur], key=_wk("tab"), label_visibility="collapsed") or ST_TABS[cur]
    if tab != S.st_tab:
        S.st_tab = tab; st.rerun()
    if tab == ST_TABS[0]:
        _st_hero_tab(plan, x)
    elif tab == ST_TABS[1]:
        _st_theme_tab(plan)
    else:
        i = S.st_sel if 0 <= S.st_sel < len(plan["blocks"]) else 0
        names = [f"{n + 1:02d} {st_block_name(b)}{' (숨김)' if b.get('hidden') else ''}" for n, b in enumerate(plan["blocks"])]
        ni = st.selectbox("편집할 섹션", list(range(len(names))), index=i, format_func=lambda n: names[n], key=_wk("selbox"))
        if ni != S.st_sel:
            S.st_sel = ni; st.rerun()
        _st_section_actions(plan, ni, "s4")
        _st_design_box(plan, ni)
        st.markdown("**문구**")
        _st_block_editor(plan, ni)

def _st_step5(plan, x):
    S = st.session_state
    _st_head("STEP 05", "검수", "출력 전에 빈 문구, 자리표시, 이미지, 링크, 근거 없는 숫자를 확인해요.")
    items = st_check(plan, x)
    n_e = sum(1 for r in items if r["lvl"] == "❌"); n_w = sum(1 for r in items if r["lvl"] == "⚠️"); n_i = len(items) - n_e - n_w
    S["_st_err_n"] = n_e
    c = st.columns(3)
    c[0].metric("오류", n_e); c[1].metric("확인 필요", n_w); c[2].metric("참고", n_i)
    if not items:
        st.success("검수 항목이 없어요. STEP 06에서 출력하세요.")
    st.caption("PC·모바일 깨짐은 제목 길이·띄어쓰기 없는 긴 단어·강좌명 길이로 미리 점검해요. 최종 확인은 상단 화면 전환(PC·태블릿·모바일)으로 직접 보세요.")
    for n, r in enumerate(items):
        cA, cB = st.columns([3.3, 1], vertical_alignment="center")
        nm_ = st_block_name(plan["blocks"][r["idx"]]) if r["idx"] is not None and r["idx"] < len(plan["blocks"]) else ""
        where = f"<b>{r['idx'] + 1:02d} {_ehtml.escape(nm_)}</b> · " if nm_ else ""
        msg_ = r["msg"][len(nm_) + 3:] if nm_ and r["msg"].startswith(nm_ + " · ") else r["msg"]
        cA.markdown(f"<div style='font-size:13.5px;line-height:1.5'>{r['lvl']} {where}{_ehtml.escape(msg_)}</div>", unsafe_allow_html=True)
        if cB.button("수정", key=f"st_fix_{n}", use_container_width=True):
            sel = r["idx"] if r["idx"] is not None else S.st_sel
            tab = r["tab"]
            if r["idx"] is not None and plan["blocks"][r["idx"]].get("type") == "hero" and r["step"] == 3:
                tab = 0
            _st_goto(step=r["step"], tab=tab, sel=sel); st.rerun()

ST_OUTPUT_MD = """
| 파일 | 이렇게 써요 |
|---|---|
| **SB 시트** | 섹션 번호(S01…)와 레이아웃 이름이 붙은 시안 — 기획 SB 초안, 디자이너에게 구성 설명 |
| **문구 원고** | 섹션별 확정 문구 — 가격·날짜·수치 최종 확인, 강사 검토 |
| **미리보기 HTML** | 이미지까지 한 파일 — 카톡·메일로 시안 공유 |
| **CMS 삽입용 코드** | 사이트 에디터 HTML 모드에 붙여넣는 본문 — 퍼블리셔 전달 (이미지는 자리표시 → 실제 주소로 교체) |
| **전달 패키지** | 위 파일 + 이미지 원본 + 적용 안내를 한 번에 |
| **프로젝트 파일** | 다음에 불러와서 이어서 편집 |
"""

def _st_step6(plan, x):
    S = st.session_state
    _st_head("STEP 06", "출력")
    items = st_check(plan, x)
    n_e = sum(1 for r in items if r["lvl"] == "❌")
    if n_e:
        st.warning(f"검수 오류가 {n_e}개 남아 있어요. 그래도 출력할 수 있지만, STEP 05에서 먼저 확인하는 걸 권해요.")
    st.markdown(ST_OUTPUT_MD)
    fn = re.sub(r"[\\/:*?\"<>|]", "_", S.st_name or S.ed_label or "PR")
    sbp = dict(plan, sb=True)
    st.download_button("SB 시트 (.html)", ed_build_html(sbp, x, export=True).encode("utf-8"),
                       file_name=f"{fn}_SB.html", mime="text/html", use_container_width=True, type="primary", key="st_o_sb")
    st.download_button("문구 원고 (.md)", ed_copy_md(plan, x).encode("utf-8"), file_name=f"{fn}_문구원고.md",
                       mime="text/markdown", use_container_width=True, key="st_o_md")
    st.download_button("미리보기 HTML", ed_build_html(plan, x, export=True).encode("utf-8"),
                       file_name=f"{fn}_미리보기.html", mime="text/html", use_container_width=True, key="st_o_html")
    st.download_button("CMS 삽입용 코드 (.txt)", ed_build_html(plan, x, export=True, img_mode="placeholder", fragment=True).encode("utf-8"),
                       file_name=f"{fn}_CMS삽입용.txt", mime="text/plain", use_container_width=True, key="st_o_cms")
    st.download_button("전달 패키지 (.zip)", ed_package_zip(plan, x), file_name=f"{fn}_전달패키지.zip",
                       mime="application/zip", use_container_width=True, key="st_o_zip")
    st.download_button("프로젝트 파일 (.json)", json.dumps(st_project_dict(), ensure_ascii=False).encode("utf-8"),
                       file_name=f"{fn}_프로젝트.json", mime="application/json", use_container_width=True, key="st_o_proj")

def _st_settings_sidebar():
    S = st.session_state
    with st.sidebar.expander("설정 · API 키", expanded=False):
        k = st.text_input("Groq API 키", S.get("api_key", ""), type="password", key="st_api_in", placeholder="gsk_...",
                          help="AI 문구 생성에만 필요해요. 없어도 편집·미리보기·출력은 됩니다.")
        if k != S.get("api_key", ""):
            S.api_key = k.strip()
        st.selectbox("Groq 요금제", ["무료 (분당 8천 토큰)", "Developer (카드 등록 · 사용한 만큼 결제)"], key="groq_tier")
        g = st.text_input("Gemini API 키 (배경 이미지 생성)", S.get("gemini_key", ""), type="password", key="st_gem_in")
        if g != S.get("gemini_key", ""):
            S["gemini_key"] = g
        o = st.text_input("OpenAI API 키 (배경 이미지 생성)", S.get("openai_key", ""), type="password", key="st_oai_in")
        if o != S.get("openai_key", ""):
            S["openai_key"] = o
        st.caption(f"자동 저장 위치: {_st_dir()}")

def render_studio():
    S = st.session_state
    st_init()
    _st_settings_sidebar()
    st_sync_assets()
    st.markdown("""<style>
    .block-container{padding-top:1.4rem;padding-bottom:1rem;padding-left:1.6rem;padding-right:1.6rem;max-width:100%}
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
    .stApp p,.stApp label,.stApp input,.stApp textarea,.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp li,.stApp td,.stApp th,.stApp button p,.stApp [data-baseweb="select"] div{font-family:'Pretendard Variable',Pretendard,-apple-system,sans-serif!important;letter-spacing:-.01em}
    .stApp .stButton>button,.stApp [data-testid="stDownloadButton"]>button{font-size:14px!important;font-weight:600!important;transition:none!important}
    div[data-baseweb="popover"],div[data-baseweb="popover"]>div,div[data-baseweb="popover"] ul{background-color:#fff!important;border-color:#e3e6ec!important}
    div[data-baseweb="popover"] li{color:#1f2430!important;font-size:14px!important}
    div[data-baseweb="popover"] li:hover,div[data-baseweb="popover"] li[aria-selected="true"]{background-color:#EEF2FF!important;color:#1D44E0!important}
    .stphd{margin:2px 0 14px}.stphd .stp-eb{font:700 11.5px/1 'Pretendard Variable',Pretendard,sans-serif;letter-spacing:.14em;color:#2E5BFF}
    .stphd .stp-t{font:800 23px/1.3 'Pretendard Variable',Pretendard,sans-serif;letter-spacing:-.035em;margin:6px 0 4px;color:#111827}
    .stphd .stp-d{font:400 13.5px/1.55 'Pretendard Variable',Pretendard,sans-serif;color:#6b7280}
    .navhd{font:700 11.5px Pretendard,sans-serif;letter-spacing:.12em;color:#9aa1ad;margin:4px 0 8px;text-transform:uppercase}
    .subhd{font:700 14px Pretendard,sans-serif;color:#111827;margin:18px 0 8px}
    .savest{font-size:12.5px;color:#16a34a}.savest.err{color:#c2410c}
    .donecard{border:1px solid #BBD3FF;background:#F3F7FF;border-radius:14px;padding:14px 16px;margin:0 0 12px;display:grid;gap:4px}
    .donecard b{font-size:15px;color:#1D44E0}.donecard span{font-size:13px;color:#374151;line-height:1.5}.donecard .warn{color:#B45309}
    .stApp [class*="st-key-st_nav_"] button{min-height:38px!important;justify-content:flex-start!important;padding:4px 12px!important;border:0!important;background:transparent!important;box-shadow:none!important}
    .stApp [class*="st-key-st_nav_"] button>div{justify-content:flex-start!important;width:100%}
    .stApp [class*="st-key-st_nav_"] button p{font-size:14px!important;font-weight:600!important;white-space:pre;text-align:left}
    .stApp [class*="st-key-st_nav_"] button[data-testid="stBaseButton-primary"]{background:#EEF2FF!important;color:#1D44E0!important;border:0!important}
    .stApp [class*="st-key-st_nav_"] button[data-testid="stBaseButton-secondary"]{color:#4b5563!important;border:0!important}
    .stApp [class*="st-key-st_nav_"] button[data-testid="stBaseButton-secondary"]:hover{background:#F4F5F8!important;color:#111827!important}
    .stApp [class*="st-key-st_selb_"] button>div{justify-content:flex-start!important;width:100%}
    .hcard{border:1px solid #E3E6EC;border-radius:14px;padding:6px 6px 8px;background:#fff}
    .hcard.on{border:2px solid #2E5BFF;padding:5px 5px 7px}.hcard.off{opacity:.45}
    .hcard-t{display:flex;align-items:center;gap:6px;margin:8px 4px 2px}.hcard-t b{font-size:13.5px;color:#111827}
    .hcard-t span{font-size:11px;font-weight:700;color:#1D44E0;background:#EEF2FF;border-radius:99px;padding:2px 8px}
    .hcard p{font-size:11.5px;color:#6b7280;line-height:1.45;margin:0 4px;min-height:34px}.hcard p.need{color:#c2410c;min-height:0}
    .stApp .stElementContainer,.stApp [data-testid="stExpander"],.stApp .stHorizontalBlock{flex-shrink:0!important}
    .stApp button{border-radius:10px!important}
    .stApp button[data-testid="stBaseButton-primary"]{background:#2E5BFF!important;border:1px solid #2E5BFF!important;color:#fff!important;box-shadow:none!important}
    .stApp button[data-testid="stBaseButton-secondary"],.stApp [data-testid="stDownloadButton"] button[data-testid="stBaseButton-secondary"]{background:#fff!important;color:#1f2430!important;border:1px solid #d9dde5!important;box-shadow:none!important}
    .stApp button[data-testid="stBaseButton-secondary"]:hover{border-color:#2E5BFF!important;color:#2E5BFF!important}
    .stApp button:disabled{opacity:.45}
    .st-key-st_topbar{position:sticky;top:2.9rem;z-index:990;background:#fff;padding:6px 0 8px;border-bottom:1px solid #eceef2}
    [class*="st-key-st_selb_"] button{min-height:34px!important;padding:2px 10px!important;justify-content:flex-start!important}
    [class*="st-key-st_selb_"] button p,[class*="st-key-st_hid_"] button p{font-size:13px!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
    [class*="st-key-st_hid_"] button{min-height:34px!important;padding:2px 4px!important}
    [data-testid="stSidebarContent"]{font-size:14px}
    </style>""", unsafe_allow_html=True)
    plan = S.ed_plan
    if plan and not any(b.get("type") == "hero" for b in plan.get("blocks") or []):
        plan["blocks"].insert(0, st_block_template("hero"))
    if plan and S.st_sel >= len(plan["blocks"]):
        S.st_sel = 0
    x = _ed_ctx()
    if plan and st_normalize_plan(plan, x) and plan.pop("_converted", False):
        st.toast("예전 테마로 만든 작업이라 마이맥 테마로 바꿨어요. 히어로는 올린 이미지에 맞춰 다시 골랐어요.")
    # 상단 고정 바 — 내보내기는 누를 때 쓰일 데이터를 미리 만들어 둠
    _top_html = lambda: ed_build_html(S.ed_plan, _ed_ctx(), export=True).encode("utf-8")
    _top_sb = lambda: ed_build_html(dict(S.ed_plan, sb=True), _ed_ctx(), export=True).encode("utf-8")
    with st.container(key="st_topbar"):
        _st_topbar(plan, x, _top_html, _top_sb)
    t1, t2, _ = st.columns([1, 1, 6])
    lf = t1.toggle("작업 단계", value=S.st_left, key=_wk("lt"))
    rt = t2.toggle("편집 패널", value=S.st_right, key=_wk("rt"))
    if lf != S.st_left or rt != S.st_right:
        S.st_left, S.st_right = lf, rt; st.rerun()
    ratios = ([.95] if S.st_left else []) + [2.35] + ([1.75] if S.st_right else [])
    cols = st.columns(ratios, gap="medium")
    ci = 0
    if S.st_left:
        with cols[ci]:
            _st_left(plan)
        ci += 1
    with cols[ci]:
        if not plan:
            st.markdown("<div style='border:1px dashed #cfd5df;border-radius:16px;padding:60px 30px;text-align:center;color:#5b6474;margin-top:10px'>"
                        "<b style='font-size:18px;color:#111'>강사 PR 페이지 빌더</b><br><br>"
                        "오른쪽에 원고를 붙여넣거나 강좌 정보를 넣고<br><b>'✨ 컨셉부터 SB까지 한 번에 만들기'</b>를 누르면<br>"
                        "컨셉 · 섹션 구성 · 문구 · 디자인 · 레이아웃까지 완성된 페이지가 여기에 나타나요.<br><br>"
                        "<span style='font-size:13px;color:#8a919c'>고칠 부분만 왼쪽 섹션 목록에서 골라 수정하면 돼요.</span></div>", unsafe_allow_html=True)
        elif S._st_compare:
            cA, cB = st.columns([3, 1])
            cA.markdown("**히어로 형태 실제 비교** — 같은 사진·문구로 렌더링했어요. 마음에 드는 카드를 누르면 바로 적용돼요.")
            if cB.button("비교 닫기", use_container_width=True, key="st_cmp_close"):
                S._st_compare = False; st.rerun()
            with st.container(height=900, border=False):
                if "_st_hero_compare_cards" in globals():
                    _st_hero_compare_cards(plan, x)
                else:
                    _st_iframe(st_hero_compare_html(plan, x), 900)
        else:
            html = ed_build_html(plan, x)
            st_show_preview(_st_preview_html(html, S.st_sel if S.st_step in (ST_STEPS[2], ST_STEPS[3]) else None), S.st_device)
    if S.st_right:
        with cols[ci + 1]:
            with st.container(height=900, border=False):
                step = ST_STEPS.index(S.st_step) if S.st_step in ST_STEPS else 0
                if step == 0 or not plan:
                    _st_step1(plan)
                elif step == 1:
                    _st_step2(plan)
                elif step == 2:
                    _st_step3(plan)
                elif step == 3:
                    _st_step4(plan, x)
                elif step == 4:
                    _st_step5(plan, x)
                else:
                    _st_step6(plan, x)
    st_commit()



# ═══════════════════════════════════════════════════════════════════════════════
# [v27] 컨셉 스킨 · 장식 문법 · 시그널/포스터형 히어로 · 마이맥 전용 모듈 · 이벤트 컨셉 자동 발굴 · 딸깍 SB
# ═══════════════════════════════════════════════════════════════════════════════
import colorsys as _colorsys
from urllib.parse import quote as _urlq

# ── A. 컨셉 스킨: 컨셉 컬러 하나로 페이지 전체 색 · 로고 서체 · 제목 서체 · 모티프 · 장식 ──
def _sk_hls(h):
    r, g, b = [c / 255 for c in _cg_rgb(h)]
    return _colorsys.rgb_to_hls(r, g, b)

def _sk_hex(hh, l, s):
    r, g, b = _colorsys.hls_to_rgb(hh % 1, max(0, min(1, l)), max(0, min(1, s)))
    return _cg_hex((r * 255, g * 255, b * 255))

def _sk_valid(c) -> bool:
    return bool(re.fullmatch(r"#[0-9A-Fa-f]{6}", str(c or "")))

def _sk_darken_for(bg, fg="#FFFFFF", target=4.6):
    """bg를 fg 글자가 target 대비를 넘을 때까지 어둡게"""
    c = bg
    for k in range(30):
        if cg_ratio(fg, c) >= target:
            return c
        c = _cg_mix(bg, "#000000", (k + 1) * .03)
    return c

SK_LOGO_FONTS = {   # 키: (이름, CSS 글꼴, 구글 폰트 family)
    "montserrat": ("굵은 산세리프 (기본)", "'Montserrat','Pretendard Variable',Pretendard,sans-serif", "Montserrat:ital,wght@0,800;0,900;1,900"),
    "condensed": ("세로로 긴 컨덴스드 — 시그널형", "'Anton','Black Han Sans','Pretendard Variable',sans-serif", "Anton"),
    "brush": ("브러시 손글씨 — 임팩트형", "'Permanent Marker','Black Han Sans','Pretendard Variable',sans-serif", "Permanent+Marker"),
    "serif": ("세리프 — 클래식", "'Playfair Display','Noto Serif KR',serif", "Playfair+Display:ital,wght@0,800;0,900;1,800;1,900"),
    "slab": ("두꺼운 한글 로고 (블랙 한 산스)", "'Black Han Sans','Pretendard Variable',sans-serif", "Black+Han+Sans"),
}
SK_LOGO_RATIO = {"montserrat": .7, "condensed": .47, "brush": .74, "serif": .66, "slab": .78}
SK_HEAD_FONTS = {
    "gothic": ("고딕 (Pretendard)", "", ""),
    "impact": ("임팩트 고딕 (블랙 한 산스)", "'Black Han Sans','Pretendard Variable',sans-serif", "Black+Han+Sans"),
    "serif": ("명조 (Noto Serif KR)", "'Noto Serif KR',serif", "Noto+Serif+KR:wght@700;900"),
}
SK_MOTIFS = {"none": "없음", "beam": "빛줄기 — 신호·조명", "route": "점선 항로 — 여정·로드맵", "grain": "종이 질감 — 손맛·아날로그",
             "grid": "격자 — 체계·설계", "confetti": "컨페티 — 이벤트·축하", "snow": "눈송이 — 겨울·연말", "wave": "물결 — 흐름·리듬"}
SK_MODES = {"dark": "어두운 히어로", "light": "밝은 히어로", "vivid": "컨셉 컬러를 크게 (밝은 히어로 + 컬러 섹션)"}

# 레퍼런스(실제 마이맥 페이지)에서 뽑은 아트 디렉션 묶음
SK_PRESETS = {
    "signal": {"name": "시그널 — 빛과 신호", "desc": "네이비 밤 + 하늘빛 · 세로로 긴 대형 로고 뒤에 강사 · 빛줄기 · 단계 점 로드맵",
               "key": "#5AA9FF", "mode": "dark", "logo": "condensed", "head": "gothic", "motif": "beam", "hero": "kv_signal",
               "ghost": True, "memo": True, "pill": True, "lgt": False, "prefer": {"flow": "dots", "three_col": "circles", "statement": "mark"}},
    "impact": {"name": "임팩트 — 브러시 로고", "desc": "강렬한 컨셉 컬러 · 기울어진 브러시 로고 포스터 · 컬러 후기 월 · 버전 비교",
               "key": "#FF5A1F", "mode": "vivid", "logo": "brush", "head": "impact", "motif": "grain", "hero": "kv_poster",
               "ghost": True, "memo": False, "pill": False, "lgt": True, "prefer": {"reviews": "wall", "statement": "keyband", "three_col": "rows"}},
    "voyage": {"name": "항로 — 매달의 여정", "desc": "퍼플 · 점선 항로 · 컬러 띠 선언 · 라벨 카드 · 시즌 일정표",
               "key": "#8C5CF0", "mode": "dark", "logo": "slab", "head": "gothic", "motif": "route", "hero": "kv_type",
               "ghost": False, "memo": False, "pill": True, "lgt": False, "prefer": {"statement": "keyband", "three_col": "pillcards", "flow": "timeline"}},
    "classic": {"name": "클래식 — 명조 프리미엄", "desc": "딥 그린 + 골드 · 세리프 로고 · 명조 제목 · 여백 넓은 2단",
                "key": "#C8A45C", "mode": "dark", "logo": "serif", "head": "serif", "motif": "none", "hero": "kv_split",
                "ghost": False, "memo": False, "pill": False, "lgt": False, "prefer": {"points": "split", "prologue": "split", "quote": "center"}},
    "fresh": {"name": "청량 — 밝은 입문", "desc": "화이트 + 민트 · 격자 · 손글씨 메모 · 체크 카드 (입문·기초 강좌)",
              "key": "#12A594", "mode": "light", "logo": "montserrat", "head": "gothic", "motif": "grid", "hero": "kv_signal",
              "ghost": True, "memo": True, "pill": True, "lgt": False, "prefer": {"flow": "dots", "target": "checks", "three_col": "circles"}},
    "festa": {"name": "페스타 — 이벤트 축제", "desc": "핑크 팝 · 컨페티 · 브러시 로고 포스터 · 참여 STEP · 경품 카드",
              "key": "#FF3D7F", "mode": "vivid", "logo": "brush", "head": "impact", "motif": "confetti", "hero": "kv_poster",
              "ghost": False, "memo": True, "pill": True, "lgt": True, "prefer": {"statement": "keyband"}},
    "winter": {"name": "윈터 — 겨울·연말", "desc": "딥 블루 밤 + 눈송이 · 세리프 로고 · 따뜻한 손글씨 메모",
               "key": "#5B8CFF", "mode": "dark", "logo": "serif", "head": "gothic", "motif": "snow", "hero": "kv_type",
               "ghost": False, "memo": True, "pill": True, "lgt": False, "prefer": {"statement": "keyband"}},
    "warm": {"name": "웜 — 편지·감성", "desc": "웜 오렌지 · 종이 질감 · 명조 제목 · 큰 따옴표 후기",
             "key": "#E8763A", "mode": "light", "logo": "serif", "head": "serif", "motif": "grain", "hero": "kv_type",
             "ghost": False, "memo": True, "pill": False, "lgt": False, "prefer": {"reviews": "featured", "quote": "split"}},
}

def sk_norm(skin):
    """스킨 dict 정리 (없거나 꺼져 있으면 None)"""
    if not isinstance(skin, dict) or not skin.get("on"):
        return None
    base = dict(SK_PRESETS.get(skin.get("preset"), SK_PRESETS["signal"]))
    out = {**base, **{k: v for k, v in skin.items() if v is not None}}
    if not _sk_valid(out.get("key")):
        out["key"] = base["key"]
    out["mode"] = out.get("mode") if out.get("mode") in SK_MODES else "dark"
    out["logo"] = out.get("logo") if out.get("logo") in SK_LOGO_FONTS else "montserrat"
    out["head"] = out.get("head") if out.get("head") in SK_HEAD_FONTS else "gothic"
    out["motif"] = out.get("motif") if out.get("motif") in SK_MOTIFS else "none"
    return out

def sk_from_preset(preset: str, key: str = "") -> dict:
    p = SK_PRESETS.get(preset) or SK_PRESETS["signal"]
    d = {"on": True, "preset": preset if preset in SK_PRESETS else "signal"}
    for k in ("key", "mode", "logo", "head", "motif", "ghost", "memo", "pill", "lgt"):
        d[k] = p[k]
    if _sk_valid(key):
        d["key"] = key.upper()
    return d

def sk_tokens(key: str, mode: str = "dark") -> dict:
    """컨셉 컬러 하나 → MM 테마 토큰 전체"""
    hh, l, s = _sk_hls(key)
    s0 = max(s, .32)
    if mode in ("light", "vivid"):
        tk = {"k1": _sk_hex(hh, .975, min(s0, .65)), "k2": _sk_hex(hh, .935, min(s0, .7)), "k3": _sk_hex(hh, .88, min(s0, .65)), "hon": _sk_hex(hh, .12, .4)}
    else:
        tk = {"k1": _sk_hex(hh, .045, min(s0, .55)), "k2": _sk_hex(hh, .12, min(s0, .6)), "k3": _sk_hex(hh, .24, min(s0, .55)), "hon": "#FFFFFF"}
    acc2 = key if cg_ratio(key, "#FFFFFF") >= 4.5 else _sk_darken_for(key)
    tk.update({"glow": key, "dk": _sk_hex(hh, .10, min(s0, .42)), "dk2": _sk_hex(hh, .155, min(s0, .42)),
               "tint": _sk_hex(hh, .962, min(s0, .55)), "ink": _sk_hex(hh, .11, .28), "sub": _sk_hex(hh, .38, .1),
               "acc": key, "acc2": acc2, "hl": _sk_hex(hh, .80, min(1, s0 + .15)), "en": "'Montserrat'"})
    return tk

def mm_safe_css_tk(tk: dict) -> str:
    """mm_safe_tokens와 같은 계산을 임의 토큰으로"""
    light, dark, hero = ["#FFFFFF", tk["tint"]], [tk["dk"], tk["dk2"]], [tk["k1"], tk["k2"]]
    out = {"acc-l": cg_fit(tk["acc"], light)[0], "acc-d": cg_fit(tk["acc"], dark)[0], "acc-h": cg_fit(tk["acc"], hero)[0],
           "acc2": cg_fit(tk["acc2"], ["#FFFFFF", tk["tint"]])[0], "hl-d": cg_fit(tk["hl"], dark)[0],
           "ink0": cg_fit(tk["ink"], light)[0], "sub0": cg_fit(tk["sub"], light)[0], "hon": cg_fit(tk["hon"], hero, 3.0)[0]}
    a = .66
    while a < 1 and min(cg_ratio(_cg_mix(d, "#FFFFFF", a), d) for d in dark) < 4.5:
        a += .04
    out["subd"] = f"rgba(255,255,255,{min(a, 1):.2f})"
    return "#dm-promo-wrap{" + ";".join(f"--{k}:{v}" for k, v in out.items()) + "}"

def _mx_vars(tk: dict, key: str = "") -> str:
    """컨셉 컬러 섹션·버전 카드에 쓰는 변수 (스킨이 없어도 테마 색으로)"""
    key = key if _sk_valid(key) else tk.get("acc2") or "#2E5BFF"
    keybg = _sk_darken_for(key)                                  # 흰 글자 4.6:1 이상인 컨셉 컬러 배경
    keyd = key if cg_ratio(key, "#FFFFFF") >= 3.2 else _sk_darken_for(key, target=3.2)   # 밝은 배경 위 큰 로고 글자
    hh, l, s = _sk_hls(key)
    key2 = _sk_darken_for(_sk_hex(hh + .38, .44, max(.45, min(s, .7))))
    pale = _sk_hex(hh, .93, min(max(s, .4), .8))
    keyhl = next((c for c in ("#FFE98A", "#FFF3C4", "#FFFFFF") if cg_ratio(c, keybg) >= 3.3), "#FFFFFF")
    card = "#1E2024"
    keylt = cg_fit(key, [card], 4.6)[0]
    key2lt = cg_fit(_sk_hex(hh + .38, .6, max(.45, min(s, .7))), [card], 4.6)[0]
    return (f"#dm-promo-wrap{{--key:{key};--keybg:{keybg};--keyd:{keyd};--key2:{key2};--keypale:{pale};--keyhl:{keyhl};--keylt:{keylt};--key2lt:{key2lt};"
            f"--memo:'Nanum Pen Script',cursive}}")

def _sk_svg_uri(svg: str) -> str:
    return "url(\"data:image/svg+xml," + _urlq(svg, safe=" =:/'") + "\")"

def sk_motif_css(sk: dict, tk: dict) -> str:
    m = sk.get("motif")
    key = sk.get("key")
    W = "#dm-promo-wrap"
    if m == "beam":
        return (f"{W} .mm-sky:before{{content:'';position:absolute;left:-12%;top:-30%;width:62%;height:140%;"
                f"background:linear-gradient(118deg,color-mix(in srgb,var(--glow) 42%,transparent),transparent 62%);transform:skewX(-16deg);filter:blur(26px);opacity:.75}}"
                f"{W} .mm-sky:after{{content:'';position:absolute;inset:-10%;background:repeating-linear-gradient(114deg,transparent 0 70px,"
                f"color-mix(in srgb,var(--glow) 26%,transparent) 70px 73px,transparent 73px 150px);"
                f"-webkit-mask-image:radial-gradient(ellipse 65% 75% at 18% 0%,#000,transparent 72%);mask-image:radial-gradient(ellipse 65% 75% at 18% 0%,#000,transparent 72%);filter:blur(1.5px)}}")
    if m == "route":
        svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 900 300'><path d='M10 260 C 220 250, 300 120, 470 140 S 760 60, 890 30' "
               f"fill='none' stroke='{key}' stroke-width='3' stroke-dasharray='2 12' stroke-linecap='round' opacity='.85'/>"
               + "".join(f"<circle cx='{cx}' cy='{cy}' r='6' fill='{key}'/><circle cx='{cx}' cy='{cy}' r='14' fill='{key}' opacity='.25'/>"
                         for cx, cy in ((120, 247), (330, 150), (520, 131), (700, 80), (850, 40))) + "</svg>")
        return (f"{W} .mm-sky:after{{content:'';position:absolute;inset:0;background:{_sk_svg_uri(svg)} no-repeat right 4% bottom 10%/62% auto;opacity:.75}}"
                f"{W} .mm-tint.mx-sch:before,{W} .tone-tint .mx-sch:before{{content:'';position:absolute;inset:auto 0 0 0;height:240px;background:{_sk_svg_uri(svg)} no-repeat center bottom/90% auto;opacity:.18;pointer-events:none}}")
    if m == "grain":
        svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' "
               "numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(#n)' opacity='.55'/></svg>")
        return (f"{W} .mm-sky:after,{W} .mx-key:after,{W} .mm-kvq:after{{content:'';position:absolute;inset:0;background:{_sk_svg_uri(svg)};mix-blend-mode:overlay;opacity:.35;pointer-events:none}}"
                f"{W} .mm-kvq{{position:relative}}")
    if m == "grid":
        return (f"{W} .mm-sky:after{{content:'';position:absolute;inset:0;background-image:linear-gradient(color-mix(in srgb,var(--glow) 22%,transparent) 1px,transparent 1px),"
                f"linear-gradient(90deg,color-mix(in srgb,var(--glow) 22%,transparent) 1px,transparent 1px);background-size:56px 56px;"
                f"-webkit-mask-image:radial-gradient(ellipse 80% 70% at 50% 30%,#000,transparent 75%);mask-image:radial-gradient(ellipse 80% 70% at 50% 30%,#000,transparent 75%)}}")
    if m == "confetti":
        hl = tk.get("hl", "#FFE14A")
        dots = []
        for k in range(18):
            x_, y_ = (k * 37 + 11) % 100, (k * 53 + 7) % 90
            c = [key, hl, "#FFFFFF", key][k % 4]
            r = 3 + (k * 7) % 5
            dots.append(f"radial-gradient({r}px {r}px at {x_}% {y_}%,{c} 98%,transparent 100%)")
        return (f"{W} .mm-sky:after,{W} .mm-kvq:before{{content:'';position:absolute;inset:0;background:{','.join(dots)};opacity:.7;pointer-events:none}}"
                f"{W} .mm-kvq{{position:relative}}")
    if m == "snow":
        return (f"{W} .mm-sky:after{{content:'';position:absolute;inset:0;background-image:radial-gradient(3px 3px at 20% 30%,#fff 50%,transparent 51%),"
                f"radial-gradient(2px 2px at 60% 10%,#fff 50%,transparent 51%),radial-gradient(4px 4px at 80% 50%,#fff 50%,transparent 51%),"
                f"radial-gradient(2.5px 2.5px at 40% 70%,#fff 50%,transparent 51%),radial-gradient(3px 3px at 90% 85%,#fff 50%,transparent 51%);"
                f"background-size:340px 300px;opacity:.55;filter:blur(.4px)}}")
    if m == "wave":
        svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 200'>" + "".join(
            f"<path d='M0 {60 + k * 26} Q 150 {20 + k * 26} 300 {60 + k * 26} T 600 {60 + k * 26} T 900 {60 + k * 26} T 1200 {60 + k * 26}' fill='none' stroke='{key}' stroke-width='2' opacity='{.5 - k * .08:.2f}'/>"
            for k in range(5)) + "</svg>")
        return f"{W} .mm-sky:after{{content:'';position:absolute;inset:auto 0 0 0;height:46%;background:{_sk_svg_uri(svg)} no-repeat center bottom/120% auto}}"
    return ""

SK_HEAD_SEL = (".mm-h,.mm-kvs-h,.mm-kvb-h,.mm-kvt-h,.mm-close-h,.mm-big-l,.mm-stmt-l,.mm-kvi-h,.mm-kvq-h,.mx-h,.mx-gift-h,.mx-band-l,"
               ".mm-kvs-h,.mm-kvk-h,.mm-pro-c")

def sk_css(sk: dict, tk: dict) -> str:
    W = "#dm-promo-wrap"
    logo = SK_LOGO_FONTS[sk["logo"]][1]
    css = f"{W}{{--mmen:{logo}}}"
    if sk["head"] != "gothic":
        fam = SK_HEAD_FONTS[sk["head"]][1]
        sel = ",".join(f"{W} {s.strip()}" for s in SK_HEAD_SEL.split(",") if s.strip())
        css += f"{sel}{{font-family:{fam}!important;" + ("font-weight:400!important;letter-spacing:-.015em!important}" if sk["head"] == "impact" else "font-weight:900!important;letter-spacing:-.045em!important}")
    if sk["logo"] == "brush":
        css += f"{W} .mm-logo,{W} .mm-kvg-logo,{W} .mm-kvq-logo{{font-weight:400!important;letter-spacing:0!important}}"
    if sk["logo"] == "condensed":
        css += f"{W} .mm-logo,{W} .mm-kvg-logo{{font-weight:400!important;letter-spacing:.01em!important;text-transform:uppercase}}"
    if sk["logo"] == "slab":
        css += f"{W} .mm-logo,{W} .mm-kvg-logo,{W} .mm-kvq-logo{{font-weight:400!important;letter-spacing:-.02em!important}}"
    if sk["mode"] in ("light", "vivid"):
        css += (f"{W} .mm-logo{{background:linear-gradient(180deg,var(--hon) 35%,var(--acc2));-webkit-background-clip:text;background-clip:text;filter:none}}"
                f"{W} .mm-kvt-h{{background:linear-gradient(180deg,var(--hon) 30%,var(--acc2));-webkit-background-clip:text;background-clip:text;filter:none}}"
                f"{W} .mm-stars{{display:none}}{W} .mm-btn.line{{border-color:color-mix(in srgb,var(--hon) 30%,transparent)}}"
                f"{W} .mm-tabs{{background:color-mix(in srgb,var(--ink0) 94%,transparent)}}")
    css += sk_motif_css(sk, tk)
    return css + SK_DECO_CSS

SK_DECO_CSS = r"""
/* [v27] 장식 문법 — 세로 고스트 글자 · 손글씨 메모 · 컨셉 라벨 · 제목 속 로고 */
#dm-promo-wrap .sk-ghost{position:absolute;top:96px;right:2.5%;writing-mode:vertical-rl;font-family:'Pretendard Variable',Pretendard,sans-serif;font-weight:900;
 font-size:clamp(64px,8.4vw,132px);line-height:1;letter-spacing:-.02em;color:transparent;-webkit-text-stroke:2px color-mix(in srgb,var(--acc) 30%,transparent);
 pointer-events:none;z-index:0;white-space:nowrap;user-select:none;font-style:normal}
#dm-promo-wrap .sk-ghost.l{right:auto;left:2.5%}
#dm-promo-wrap .mm-tint .sk-ghost,#dm-promo-wrap .tone-tint .sk-ghost{color:#fff;-webkit-text-stroke:0;opacity:.95}
#dm-promo-wrap .mm-dk .sk-ghost,#dm-promo-wrap .mm-dk2 .sk-ghost,#dm-promo-wrap .tone-dark .sk-ghost,#dm-promo-wrap .mx-key .sk-ghost{-webkit-text-stroke-color:rgba(255,255,255,.16);color:transparent}
#dm-promo-wrap .mm-sec>.ed-in{position:relative;z-index:1}
#dm-promo-wrap .sk-memo{display:block;width:max-content;margin:0 auto 4px;font-family:var(--memo);font-size:32px;line-height:1;color:var(--acc);transform:rotate(-5deg);font-style:normal;font-weight:400}
#dm-promo-wrap .ms-l .sk-memo,#dm-promo-wrap .m2-l .sk-memo{margin-left:0}
#dm-promo-wrap.sk-pill .mm-lab{background:var(--acc2);color:#fff!important;padding:8px 18px;border-radius:99px;font-family:'Pretendard Variable',Pretendard,sans-serif;
 font-weight:800;font-size:14.5px;letter-spacing:0;text-transform:none}
#dm-promo-wrap .sk-lg,#dm-promo-wrap .mm-h em.sk-lg{font-family:var(--mmen);font-style:normal;font-weight:900;color:var(--keyd);letter-spacing:0;padding:0 .04em}
#dm-promo-wrap .mm-dk .mm-h em.sk-lg,#dm-promo-wrap .mm-dk2 .mm-h em.sk-lg,#dm-promo-wrap .tone-dark .mm-h em.sk-lg,#dm-promo-wrap .mx-key .mm-h em.sk-lg,#dm-promo-wrap .mx-key .sk-lg{color:var(--acc)}
@media(max-width:900px){#dm-promo-wrap .sk-ghost{display:none}#dm-promo-wrap .sk-memo{font-size:26px}}
"""

def sk_wrap_cls(sk) -> str:
    if not sk:
        return ""
    out = ["sk-on", f"sk-m-{sk['motif']}", f"sk-l-{sk['logo']}", f"sk-h-{sk['head']}", f"sk-mode-{sk['mode']}"]
    if sk.get("pill"):
        out.append("sk-pill")
    return " ".join(out)

def sk_font_link(sk) -> str:
    fams = ["Nanum+Pen+Script"]
    if sk:
        for f in (SK_LOGO_FONTS[sk["logo"]][2], SK_HEAD_FONTS[sk["head"]][2]):
            if f and f not in fams:
                fams.append(f)
    return '<link href="https://fonts.googleapis.com/css2?' + "&".join(f"family={f}" for f in fams) + '&display=swap" rel="stylesheet">'

_mm_css_v26 = mm_css

def mm_css(theme: str, brand: str = "", skin=None) -> str:
    sk = sk_norm(skin)
    if sk:
        base = "mm_bright" if sk["mode"] in ("light", "vivid") else "mm_ocean"
        tk = sk_tokens(sk["key"], sk["mode"])
        root = ("#dm-promo-wrap{" + ";".join(f"--{k}:{v}" for k, v in tk.items() if k != "en")
                + f";--ink0:{tk['ink']};--sub0:{tk['sub']}}}")
        return (_mm_css_base_fn(base) + root + MM_CSS_EXT + mm_safe_css_tk(tk) + MM_CSS_CG
                + _mx_vars(tk, sk["key"]) + MX_CSS + sk_css(sk, tk))
    tk = dict(MM_THEMES.get(theme, MM_THEMES["mm_ocean"])["tk"])
    key = brand if _sk_valid(brand) else ""
    return _mm_css_v26(theme, brand) + _mx_vars(tk, key) + MX_CSS

def sk_decorate(h: str, b: dict, n: int, sk, kit: dict) -> str:
    """섹션 HTML에 세로 고스트 글자 · 손글씨 메모를 끼워 넣기 (스킨이 켜졌을 때만)"""
    if not sk or not h or b.get("type") in ("hero", "closing", "marquee", "notice", "pass_box", "product", "faq"):
        return h
    m = re.search(r'<section class="ed-sec mm-sec[^"]*"[^>]*>', h)
    if not m:
        return h
    if sk.get("ghost") and n % 2 == 1:
        g = re.sub(r"[·\-—/()\[\]]", " ", str(b.get("nav") or "")).strip()
        if g and len(g) <= 7:
            h = h[:m.end()] + f'<i class="sk-ghost{" l" if n % 4 == 3 else ""}" aria-hidden="true">{_mm_e(g)}</i>' + h[m.end():]
    memos = [str(t).strip() for t in ((kit or {}).get("memos") or []) if str(t).strip() and len(str(t)) <= 18]
    if sk.get("memo") and memos and n % 3 == 1 and '<div class="mm-head">' in h:
        h = h.replace('<div class="mm-head">', f'<div class="mm-head"><i class="sk-memo">{_mm_e(memos[(n // 3) % len(memos)])}</i>', 1)
    return h

# 컨셉 라벨(알약)과 제목 속 로고 — _mm_head / _mm_title 덧씌우기
SK_GENERIC_LABELS = {"Point", "Features", "Q&A", "Process", "Curriculum", "For you", "Reviews", "Record", "Textbook", "Prologue",
                     "Schedule", "Preview", "Event", "Showcase", "Line-up", "Method"}
_mm_head_v26, _mm_title_v26 = _mm_head, _mm_title

def _mm_head(label="", title="", sub="", lead="", serif_label=False):
    pill = _MM_CTX.get("pill")
    if pill and label in SK_GENERIC_LABELS:
        _MM_CTX["pill_n"] = _MM_CTX.get("pill_n", 0) + 1
        if _MM_CTX["pill_n"] % 2 == 1:
            label, serif_label = pill, False
    return _mm_head_v26(label, title, sub, lead, serif_label)

def _mm_title(t) -> str:
    s = _mm_title_v26(t)
    lab = _MM_CTX.get("lgt") or ""
    if lab and len(lab) <= 16:
        e = _mm_e(lab)
        if e in s and "sk-lg" not in s:
            s = s.replace(e, f'<em class="sk-lg">{e}</em>', 1)
    return s

MX_CSS = r"""
/* [v27] 시그널형 히어로 */
.mm-kvg{min-height:900px;text-align:center;background:linear-gradient(180deg,var(--k1) 0%,var(--k2) 100%)}
.mm-kvg-in{position:relative;max-width:1240px;margin:0 auto;min-height:900px;padding:64px 24px 56px;display:flex;flex-direction:column;align-items:center}
.mm-kvg-chips{position:absolute;left:28px;top:80px;display:flex;flex-direction:column;gap:10px;z-index:5;align-items:flex-start}
.mm-kvg-chips span{font-weight:800;font-size:16px;padding:9px 20px;border-radius:99px;border:2px solid color-mix(in srgb,var(--hon) 70%,transparent);color:var(--hon);background:color-mix(in srgb,var(--k1) 40%,transparent)}
.mm-kvg-chips span.f{background:var(--acc2);border-color:var(--acc2);color:#fff}
.mm-kvg-stage{position:relative;width:100%;flex:1;min-height:640px;display:flex;flex-direction:column;align-items:center}
.mm-kvg:not(.ph) .mm-kvg-stage{min-height:0;justify-content:center;padding-top:60px}
.mm-kvg-lw{position:relative;display:inline-block}
.mm-kvg-logo{font-family:var(--mmen);font-weight:900;line-height:.84;letter-spacing:-.01em;margin:0;white-space:nowrap;
 background:linear-gradient(180deg,var(--hon) 0%,color-mix(in srgb,var(--acc) 70%,var(--hon)) 52%,color-mix(in srgb,var(--acc) 55%,transparent) 100%);
 -webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 12px 44px color-mix(in srgb,var(--glow) 45%,transparent));position:relative;z-index:1}
.mm-kvg-k{position:absolute;left:50%;top:36%;transform:translateX(-50%);z-index:4;margin:0;white-space:nowrap;font-size:clamp(13px,1.35vw,19px);font-weight:700;
 letter-spacing:.32em;color:var(--hon);background:color-mix(in srgb,var(--k1) 55%,transparent);padding:6px 14px;border-radius:4px}
.mm-kvg-ph{position:absolute;bottom:-56px;left:50%;transform:translateX(-50%);height:calc(100% - 70px);max-height:600px;max-width:58%;object-fit:contain;object-position:bottom;z-index:2;
 -webkit-mask-image:linear-gradient(180deg,#000 76%,transparent 99%);mask-image:linear-gradient(180deg,#000 76%,transparent 99%)}
.mm-kvg-foot{position:relative;z-index:3;max-width:760px;margin:0 auto}
.mm-kvg.ph:after{content:"";position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,transparent,color-mix(in srgb,var(--k2) 92%,transparent) 62%,var(--k2));z-index:2;pointer-events:none}
.mm-kvg.ph .mm-kvg-foot{margin-top:-96px}
.mm-kvg-t{margin:0;font-size:clamp(20px,2.3vw,32px);font-weight:800;letter-spacing:.08em;color:var(--hon);word-break:keep-all}
.mm-kvg-t em{font-style:normal;color:var(--acc)}
.mm-kvg .mm-hero-sub{margin:12px auto 0}
.mm-kvg-play{position:absolute;right:9%;top:30%;z-index:5;width:104px;height:104px;border-radius:50%;background:var(--acc2);color:#fff;text-decoration:none;
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;box-shadow:0 0 0 12px color-mix(in srgb,var(--acc) 24%,transparent),0 20px 40px rgba(0,0,0,.35)}
.mm-kvg-play i{font-style:normal;font-size:30px;line-height:1;margin-left:6px}.mm-kvg-play span{font-size:12.5px;font-weight:800}
/* 포스터형 히어로 */
.mm-kvq{min-height:760px;background:linear-gradient(180deg,var(--k1) 0%,var(--k2) 100%)}
.mm-kvq-in{position:relative;z-index:1;max-width:1200px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;min-height:760px;padding:80px 32px}
.mm-kvq-l{text-align:left}
.mm-kvq-qm{display:block;font-style:normal;font-family:Georgia,serif;font-size:150px;line-height:.7;color:color-mix(in srgb,var(--hon) 22%,transparent);margin:0 0 4px -6px}
.mm-kvq-h{margin:0;font-size:clamp(30px,3.5vw,50px);font-weight:900;line-height:1.3;letter-spacing:-.045em;color:var(--hon);word-break:keep-all}
.mm-kvq-h em{font-style:normal;color:var(--acc)}
.mm-kvq .mm-hero-sub{margin:20px 0 0}
.mm-kvq-r{position:relative;text-align:center;padding:10px 0 30px}
.mm-kvq-tag{display:inline-block;position:relative;margin:0 0 18px;background:var(--acc2);color:#fff;font-weight:800;font-size:clamp(16px,1.6vw,22px);padding:12px 24px;border-radius:6px;letter-spacing:-.03em}
.mm-kvq-tag:after{content:"";position:absolute;right:22px;bottom:-12px;border:8px solid transparent;border-top:8px solid var(--acc2);border-right:8px solid var(--acc2)}
.mm-kvq-tag em{font-style:normal;color:var(--hl)}
.mm-kvq-logo{margin:0;font-family:var(--mmen);font-weight:900;line-height:.92;color:var(--acc);transform:skewX(-9deg);letter-spacing:-.01em;
 text-shadow:0 14px 34px color-mix(in srgb,var(--acc) 28%,transparent)}
.mm-kvq-badge{position:absolute;right:0;bottom:-2%;width:136px;height:136px;border-radius:50%;background:#111827;color:#fff;border:5px solid var(--acc);
 display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;font-size:17px;line-height:1.3;padding:14px;word-break:keep-all;box-shadow:0 14px 30px rgba(0,0,0,.25)}
.mm-kvq-r.one .mm-kvq-badge{position:relative;right:auto;bottom:auto;display:inline-flex;margin:22px 0 0 auto;width:118px;height:118px;font-size:15px}
.mm-kvq-r.one{display:flex;flex-direction:column;align-items:center}
#dm-promo-wrap.sk-mode-vivid .mm-kvq{background:#fff;--hon:var(--ink0);--acc:var(--keyd)}#dm-promo-wrap.sk-mode-vivid .mm-kvq .mm-sky{display:none}
#dm-promo-wrap.sk-mode-vivid .mm-kvq-tag,#dm-promo-wrap.sk-mode-vivid .mm-kvq-badge{background:var(--ink0)}#dm-promo-wrap.sk-mode-vivid .mm-kvq-tag:after{border-top-color:var(--ink0);border-right-color:var(--ink0)}
/* 강사 이력 타임라인 — 사진이 없을 때 가운데 */
.mm-cred:not(.ph) .mct{max-width:620px;margin:30px auto 0}
/* 공통 와이어 */
.mx-wire{margin-top:10px}
/* 컨셉 컬러 섹션 */
.ed-acc{color:var(--acc)}
.mx-key{background:var(--keybg);color:#fff;--ink:#fff;--sub:#fff;--acc:#fff;--hl-t:var(--keyhl)}
.mx-key .ed-acc,.mx-key em{color:var(--keyhl)}
/* 컨셉 컬러 섹션에 '밝은/연한 배경'을 직접 고르면 글자도 진하게 */
.tone-light .mx-key,.tone-tint .mx-key{color:var(--ink0);--ink:var(--ink0);--sub:var(--sub0);--acc:var(--acc-l);--keyhl:var(--acc-l)}
.tone-light .mx-key .mx-gift-h,.tone-tint .mx-key .mx-gift-h,.tone-light .mx-key .mx-gift-sub,.tone-tint .mx-key .mx-gift-sub,.tone-light .mx-key .mx-gift-per,.tone-tint .mx-key .mx-gift-per,
.tone-light .mx-key .mx-gift-l li,.tone-tint .mx-key .mx-gift-l li,.tone-light .mx-key .mx-gift-l b,.tone-tint .mx-key .mx-gift-l b,.tone-light .mx-key .mx-band-s,.tone-tint .mx-key .mx-band-s,
.tone-light .mx-key .mx-wall-h,.tone-tint .mx-key .mx-wall-h,.tone-light .mx-key .mm-h,.tone-tint .mx-key .mm-h{color:var(--ink0)!important}
.tone-light .mx-key .mx-gift-btn,.tone-tint .mx-key .mx-gift-btn{color:var(--ink0);border-color:var(--ink0)}
.tone-light .mx-key .mx-gift-per span,.tone-tint .mx-key .mx-gift-per span{border-color:var(--ink0)}
.tone-light .mx-key .mx-wall-l,.tone-tint .mx-key .mx-wall-l{background:#fff;border-color:#E3E6EC}
.tone-light .mx-key .mx-wall-l p,.tone-tint .mx-key .mx-wall-l p,.tone-light .mx-key .mx-wall-l small,.tone-tint .mx-key .mx-wall-l small{color:var(--ink0)}
.tone-light .mx-key .mx-wall-bg span,.tone-tint .mx-key .mx-wall-bg span{color:var(--key)}
.mx-key .mm-h,.mx-key .mm-hs{color:#fff}
.mx-band{padding:96px 24px}
.mx-band-l{margin:0 auto;max-width:960px;font-size:clamp(26px,3.4vw,44px);font-weight:800;line-height:1.4;letter-spacing:-.045em;word-break:keep-all}
.mx-band-l mark{background:none;box-shadow:none;color:var(--keyhl)!important;padding:0}
.mx-band-l em{font-style:normal;color:var(--keyhl)}
.mx-band-s{margin:22px auto 0;max-width:720px;font-size:17.5px;line-height:1.8;color:#fff}
/* 일정표 */
.mx-sch{text-align:center}
.mx-sch-w{overflow-x:auto;padding-bottom:6px}
.mx-sch-hint{display:none;margin:8px 0 0;font-size:12.5px;color:var(--sub);text-align:right}
.mx-sch-g{display:grid;grid-template-columns:110px repeat(var(--n),minmax(70px,1fr));gap:4px;min-width:calc(110px + var(--n) * 74px);max-width:1040px;margin:0 auto 4px}
.mx-sch-g .h{background:#5B606B;color:#fff;font-weight:800;font-size:15px;padding:14px 6px;border-radius:4px}
.mx-sch-g .c{background:#fff;font-weight:700;font-size:15.5px;padding:14px 6px;border-radius:4px;color:var(--ink0);box-shadow:0 1px 0 rgba(0,0,0,.04)}
.mx-sch-g.s{margin-top:16px;gap:8px}
.mx-sch-bar b{display:block;padding:12px 8px;border-radius:8px;color:#fff;font-weight:900;font-size:16px;letter-spacing:.02em;
 background:linear-gradient(90deg,var(--keybg),color-mix(in srgb,var(--keybg) 78%,#000))}
.mx-sch-bar p{margin:10px 0 0;font-size:14px;line-height:1.55;color:var(--sub);font-weight:600}
/* DAY 구성 */
.mx-tr-w{display:grid;gap:28px 40px;max-width:1000px;margin:0 auto;padding:34px 0;border-top:1px solid #D9DCE2;border-bottom:1px solid #D9DCE2}
.mx-tr-w.n2{grid-template-columns:1fr 1fr}.mx-tr-w.n3{grid-template-columns:repeat(3,1fr)}.mx-tr-w.n4{grid-template-columns:repeat(2,1fr)}
.mx-tr-h{display:flex;align-items:center;gap:12px;justify-content:center;margin:0 0 18px}
.mx-tr-h span{background:var(--ink0);color:#fff;font-weight:900;font-size:15px;padding:8px 18px;border-radius:99px}
.mx-tr-h b{font-size:20px;font-weight:900;color:var(--acc)}
/* 배경이 고정된 카드는 섹션 톤과 상관없이 카드 기준 색으로 */
.mx-cc,.mx-tr-i em,.mx-sch-g .c,.mx-ht-s,.mx-pz-c,.mx-bp,.mx-pc,.mx-in-c,.mx-pd-box{--ink:var(--ink0);--sub:var(--sub0);--acc:var(--acc-l);color:var(--ink0)}
.mx-pl-f,.mx-vs-c,.mx-in-box,.mx-dt-box{--ink:#fff;--sub:var(--subd);--acc:var(--acc-d);--hl-t:var(--hl-d)}
.mx-tr-i{display:grid;gap:8px;grid-template-columns:repeat(2,1fr)}.mx-tr-i.n1{grid-template-columns:1fr}.mx-tr-i.n3{grid-template-columns:repeat(3,1fr)}
.mx-tr-i em{font-style:normal;background:#fff;border:1px solid #DFE2E8;border-radius:4px;padding:14px 8px;font-weight:700;font-size:15px;color:var(--ink0)}
/* 버전 비교 */
.mx-vs-pill{margin:0 0 14px}.mx-vs-pill span{display:inline-block;border:1.5px solid color-mix(in srgb,var(--ink) 40%,transparent);border-radius:99px;padding:8px 20px;font-weight:700;font-size:15px;color:var(--ink)}
.mx-vs-w{display:grid;gap:22px;max-width:1040px;margin:0 auto}.mx-vs-w.n1{max-width:520px}.mx-vs-w.n2{grid-template-columns:1fr 1fr}.mx-vs-w.n3{grid-template-columns:repeat(3,1fr)}
.mx-vs-c{--c:var(--keybg);--cl:var(--keylt);background:#1E2024;color:#fff;border:3px solid var(--cl);border-radius:16px;padding:30px 28px 32px;text-align:center}
.mx-vs-c.k1{--c:var(--key2);--cl:var(--key2lt)}.mx-vs-c.k2{--c:#4B5563;--cl:#9CA3AF}
.mx-vs-t{display:flex;justify-content:center;align-items:center;gap:12px;margin:0 0 16px;padding-bottom:16px;border-bottom:1px solid rgba(255,255,255,.12)}
.mx-vs-t b{font-family:var(--mmen);font-size:22px;color:var(--cl);font-weight:900}
.mx-vs-t span{background:var(--c);color:#fff;font-weight:900;font-size:15px;padding:7px 16px;border-radius:99px}
.mx-vs-big{margin:0 0 18px;font-size:24px;font-weight:900;letter-spacing:-.03em}
.mx-mon{margin:0 auto 18px;width:78%;max-width:300px}
.mx-mon-s{position:relative;aspect-ratio:16/10;border-radius:8px;border:6px solid #F3F4F6;background:linear-gradient(160deg,#2C4A3E,#16261F);overflow:hidden;display:flex;align-items:flex-end;justify-content:center}
.mx-mon-s img{width:100%;height:100%;object-fit:cover}.mx-mon-s img.cut{object-fit:contain;object-position:bottom;height:92%;width:auto}
.mx-vs-wm{position:absolute;left:12px;top:10px;font-family:var(--mmen);font-size:16px;color:rgba(255,255,255,.75)}
.mx-mon>i{display:block;width:34%;height:14px;margin:0 auto;background:linear-gradient(#E5E7EB,#C7CAD1);clip-path:polygon(20% 0,80% 0,100% 100%,0 100%)}
.mx-vs-chips{display:flex;flex-direction:column;align-items:center;gap:8px;margin:0 0 16px}
.mx-vs-chips span{border:1.5px solid var(--cl);border-radius:99px;padding:5px 16px;font-weight:700;font-size:14px}
.mx-vs-d{margin:0 0 10px;font-size:15.5px;line-height:1.6;color:rgba(255,255,255,.9);font-weight:600}
.mx-vs-d em{font-style:normal;color:var(--cl)}
.mx-vs-f{margin:14px 0 0;font-weight:900;font-size:19px;color:var(--cl);letter-spacing:-.03em}
/* 사은품 박스 */
.mx-gift{padding:110px 24px}
.mx-gift .ed-in{display:grid;grid-template-columns:1fr;gap:40px;align-items:center;text-align:left;max-width:1080px}
.mx-gift.img .ed-in{grid-template-columns:1.05fr .95fr}
.mx-gift-lab{margin:0 0 14px;font-family:'Playfair Display',Georgia,serif;font-style:italic;font-weight:700;font-size:22px;color:var(--keyhl)}
.mx-gift-h{margin:0;font-size:clamp(28px,3.4vw,44px);font-weight:900;line-height:1.3;letter-spacing:-.045em;color:#fff}
.mx-gift-2{font-style:normal;color:var(--keyhl)!important}
.mx-gift-sub{margin:16px 0 0;font-size:17px;line-height:1.7;color:#fff}
.mx-gift-per{margin:22px 0 0;font-size:17px;font-weight:700;color:#fff}.mx-gift-per span{display:inline-block;margin-right:12px;padding:2px 10px;border:1px solid rgba(255,255,255,.7);border-radius:4px;font-size:14px}
.mx-gift-l{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:6px}
.mx-gift-l li{font-size:15px;line-height:1.6;color:#fff}.mx-gift-l b{display:inline-block;min-width:72px;margin-right:10px;color:#fff;font-weight:900;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(255,255,255,.5)}
.mx-gift-btn{display:inline-block;margin-top:28px;border:1.5px solid rgba(255,255,255,.85);color:#fff;text-decoration:none;font-weight:800;padding:14px 46px;border-radius:4px}
.mx-gift-v{position:relative;text-align:center}
.mx-gift-v img{max-width:100%;max-height:420px;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))}
.mx-gift-badge{position:absolute;right:6%;top:2%;width:104px;height:104px;border-radius:50%;background:#fff;color:var(--keybg);font-weight:900;font-size:16px;line-height:1.25;
 display:flex;align-items:center;justify-content:center;text-align:center;box-shadow:0 10px 24px rgba(0,0,0,.25)}
/* 강의 미리보기 (플레이어) */
.mx-pl-w{position:relative;max-width:1060px;margin:0 auto}
.mx-pl-side{position:absolute;left:-56px;top:34px;z-index:3;display:flex;flex-direction:column;gap:12px}
.mx-pl-side a{width:92px;height:92px;border-radius:50%;background:var(--acc2);color:#fff;text-decoration:none;display:flex;flex-direction:column;align-items:center;justify-content:center;
 font-weight:900;font-size:19px;line-height:1.05;font-style:italic;box-shadow:0 12px 26px rgba(0,0,0,.18)}
.mx-pl-side a b{font-size:15px;font-style:normal}
.mx-pl-f{background:#15181F;border-radius:22px;padding:14px;box-shadow:0 30px 60px rgba(10,20,40,.25)}
.mx-pl-s{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:20px;min-height:420px;border-radius:14px;padding:34px 32px 30px;overflow:hidden;
 background:radial-gradient(ellipse 50% 60% at 50% 40%,color-mix(in srgb,var(--glow) 20%,transparent),transparent 70%),linear-gradient(160deg,var(--dk2),var(--dk))}
.mx-pl-s.ph{grid-template-columns:1fr 34% 1fr}
.mx-pl-l,.mx-pl-r{position:relative;z-index:2;text-align:left;display:flex;flex-direction:column;gap:10px;justify-content:center;color:#fff}
.mx-pl-chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.mx-pl-chips span{border:1.5px solid rgba(255,255,255,.8);border-radius:99px;padding:5px 14px;font-weight:800;font-size:13.5px;color:#fff}
.mx-pl-chips span.f{background:#fff;color:#111827;border-color:#fff}
.mx-pl-lead{margin:0 0 4px;font-size:17px;font-weight:800;line-height:1.5;color:#fff}
.mx-pl-pt{margin:0;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:12px 16px;font-size:14.5px;line-height:1.55;color:#fff;font-weight:600}
.mx-pl-pt em,.mx-pl-lead em{font-style:normal;color:var(--hl)}
.mx-pl-ph{position:absolute;left:50%;bottom:0;transform:translateX(-50%);height:96%;max-width:40%;object-fit:contain;object-position:bottom;z-index:1}
.mx-pl-s.ph .mx-pl-r{grid-column:3}
.mx-pl-rt{margin:0 0 6px;font-weight:800;font-size:15px;color:#fff;display:flex;align-items:center;gap:10px}
.mx-pl-rt:before,.mx-pl-rt:after{content:"";flex:1;height:1px;background:rgba(255,255,255,.35)}
.mx-pl-tg{margin:0;display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.12);border-radius:10px;padding:11px 14px;font-size:14px;line-height:1.5;color:#fff;font-weight:600}
.mx-pl-tg i{flex:0 0 26px;height:26px;border-radius:50%;background:var(--hl);color:#111827;font-style:normal;font-weight:900;font-size:13px;display:flex;align-items:center;justify-content:center}
.mx-pl-bar{display:flex;align-items:center;gap:14px;padding:12px 14px 4px}
.mx-pl-bar i{display:block;height:4px;border-radius:4px}.mx-pl-bar .pl{width:0;height:0;border:7px solid transparent;border-left:11px solid rgba(255,255,255,.8);border-radius:0}
.mx-pl-bar .tr{flex:1;background:rgba(255,255,255,.2);position:relative}.mx-pl-bar .tr b{position:absolute;left:0;top:0;bottom:0;width:38%;border-radius:4px;background:var(--acc)}
.mx-pl-bar .ic{width:60px;background:rgba(255,255,255,.25)}
/* 교재 구성 패널 */
.mx-bp{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center;text-align:left;max-width:1060px;margin:0 auto 22px;padding:44px 46px;border-radius:26px;background:var(--tint)}
.mx-bp.r .mx-bp-t{order:2}.mx-bp.noimg{grid-template-columns:1fr}
.mx-bp-n{display:inline-flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:14px;background:var(--acc2);color:#fff;font-family:'Montserrat',sans-serif;font-weight:900;font-size:20px;margin-bottom:16px}
.mx-bp-t h4{margin:0 0 10px;font-size:clamp(22px,2.4vw,30px);font-weight:900;letter-spacing:-.04em;color:var(--ink0)}
.mx-bp-t p{margin:0;font-size:16px;line-height:1.75;color:var(--sub0)}
.mx-bp-t ul{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:8px}
.mx-bp-t li{position:relative;padding-left:22px;font-size:15.5px;font-weight:700;color:var(--ink0)}.mx-bp-t li:before{content:"";position:absolute;left:2px;top:.55em;width:9px;height:9px;border-radius:50%;background:var(--acc)}
.mx-bp-v{text-align:center}.mx-bp-v img{max-width:100%;max-height:380px;object-fit:contain;border-radius:8px;filter:drop-shadow(0 22px 34px rgba(0,0,0,.18));transform:rotate(-2deg)}
.mx-bp.r .mx-bp-v img{transform:rotate(2deg)}
/* 혁신 포인트 */
.mx-in{max-width:1020px;margin:0 auto 56px}
.mx-in-box{background:#1F2023;border-radius:14px;padding:22px 26px 26px;text-align:center}
.mx-in-pill{display:inline-block;margin:0 0 14px;border:1.5px solid rgba(255,255,255,.7);border-radius:99px;padding:6px 18px;color:#fff;font-weight:700;font-size:14px}
.mx-in-t{margin:0;color:#fff;font-size:clamp(20px,2.2vw,28px);font-weight:900;letter-spacing:-.035em;display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap}
.mx-in-t em{font-style:normal;color:var(--hl)}
.mx-in-badge{background:var(--hl);color:#111827;font-size:15px;font-weight:900;padding:6px 16px;border-radius:99px}
.mx-in-body{display:grid;grid-template-columns:1fr 60px 1fr;gap:16px;align-items:center;margin-top:24px}
.mx-in-body>:only-child{grid-column:1/-1}
.mx-in-imgs{position:relative;display:grid;gap:10px}.mx-in-imgs.n2{grid-template-columns:1fr 1fr}
.mx-in-imgs img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:8px;box-shadow:0 14px 28px rgba(0,0,0,.18)}
.mx-in-c{border-radius:16px;padding:28px 26px;text-align:left;min-height:130px}
.mx-in-c small{display:block;font-weight:800;font-size:13px;letter-spacing:.06em;margin-bottom:8px}
.mx-in-c p{margin:0;font-size:17px;line-height:1.6;font-weight:700}
.mx-in-c.b{background:#EEF0F3;color:#374151}.mx-in-c.b small{color:#4B5563}
.mx-in-c.a{background:#fff;border:3px solid var(--key);color:var(--ink0)}.mx-in-c.a small{color:var(--acc-l)}
.mx-in-ar{display:block;width:0;height:0;margin:0 auto;border:18px solid transparent;border-left:26px solid var(--key);border-right:0}
/* 강좌 상품 행 */
.mx-pd .mm-head{margin-bottom:34px}
.mx-pd-box{max-width:1040px;margin:0 auto;background:#fff;border:1px solid #E3E6EC;border-radius:10px;padding:22px 26px;text-align:left;box-shadow:0 10px 30px rgba(16,24,48,.06)}
.mx-pd-tags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.mx-pd-tags span{font-size:12.5px;font-weight:700;padding:4px 12px;border-radius:99px;background:#FFF1E6;color:#9A3412}
.mx-pd-tags span.k1{background:#FDECEF;color:#9F1239}.mx-pd-tags span.k2{background:#EAF2FF;color:#1D4ED8}
.mx-pd-row{display:grid;grid-template-columns:1fr auto auto auto;gap:22px;align-items:center}
.mx-pd-n b{display:block;font-size:19px;font-weight:800;letter-spacing:-.03em;color:var(--ink0)}
.mx-pd-inc{display:flex;gap:6px 18px;flex-wrap:wrap;margin-top:8px}.mx-pd-inc p{margin:0;font-size:14px;color:var(--sub0)}.mx-pd-inc b{display:inline;font-size:14px;margin-left:6px;color:var(--ink0)}
.mx-pd-ot{border:1.5px solid var(--acc2);color:var(--acc2);text-decoration:none;font-weight:800;font-size:13px;padding:6px 16px;border-radius:99px}
.mx-pd-pr{text-align:right;display:flex;align-items:baseline;gap:8px}.mx-pd-pr em{font-style:normal;font-weight:900;color:#DC2626;font-size:16px}
.mx-pd-pr s{color:#6B7280;font-size:14px}.mx-pd-pr b{font-size:22px;font-weight:900;color:var(--ink0)}
.mx-pd-buy{background:var(--acc2);color:#fff;text-decoration:none;font-weight:800;padding:13px 24px;border-radius:8px;white-space:nowrap}
.mx-pd-buy.off{background:#E5E7EB;color:#4B5563}
.mx-pd-note{margin:14px 0 0;font-size:13.5px;color:var(--sub0)}
/* 자료 쇼케이스 */
.mx-sc-g{display:grid;grid-template-columns:.95fr 1.05fr;gap:64px;align-items:center;text-align:left}
.mx-sc-v{text-align:center}
.mx-sc-stk{position:relative;height:440px}
.mx-sc-stk img{position:absolute;top:0;height:100%;max-width:72%;object-fit:cover;border-radius:6px;box-shadow:0 26px 50px rgba(0,0,0,.45);background:#fff}
.mx-sc-stk.n1 img{left:50%;transform:translateX(-50%)}
.mx-sc-stk .s0{left:20%;z-index:3}.mx-sc-stk .s1{left:4%;z-index:2;transform:scale(.9);opacity:.75}.mx-sc-stk .s2{left:36%;z-index:1;transform:scale(.9);opacity:.75}
.mx-sc-stk.n2 .s1{left:34%}
.mx-sc-dots{margin:18px 0 0;display:flex;gap:8px;justify-content:center}.mx-sc-dots i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.3)}.mx-sc-dots i.on{background:var(--acc)}
.mx-sc-t .mm-h{font-size:clamp(26px,3vw,38px)}
.mx-sc-l{list-style:none;margin:30px 0 0;padding:0;display:grid;gap:22px}
.mx-sc-l li{display:flex;gap:14px;align-items:flex-start}
.mx-sc-l li i{flex:0 0 28px;height:28px;border-radius:7px;border:2px solid var(--acc);color:var(--acc);font-style:normal;font-weight:900;font-size:14px;display:flex;align-items:center;justify-content:center;margin-top:1px}
.mx-sc-l b{display:block;font-size:18px;font-weight:800;letter-spacing:-.03em;margin-bottom:4px}.mx-sc-l p{margin:0;font-size:15px;line-height:1.7;color:var(--sub)}
.mx-sc.solo .mx-sc-t{max-width:900px;margin:0 auto;text-align:center}.mx-sc.solo .mx-sc-l{grid-template-columns:1fr 1fr;text-align:left;gap:16px}
.mx-sc.solo .mx-sc-l li{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:16px;padding:22px}
.mx-sc-q{margin:60px auto 0;max-width:900px;font-size:clamp(19px,2vw,24px);font-weight:800;letter-spacing:-.03em;line-height:1.5;text-align:center}
.mx-sc-q i{font-style:normal;font-family:Georgia,serif;font-size:1.6em;color:var(--acc);margin:0 10px;vertical-align:-.25em;opacity:.8}
.mx-sc-q em{font-style:normal;color:var(--acc)}
/* 참여 방법 */
.mx-ht-w{display:grid;gap:18px;max-width:1040px;margin:0 auto;position:relative}
.mx-ht-w.n1{max-width:420px}.mx-ht-w.n2{grid-template-columns:repeat(2,1fr)}.mx-ht-w.n3{grid-template-columns:repeat(3,1fr)}.mx-ht-w.n4{grid-template-columns:repeat(4,1fr)}.mx-ht-w.n5{grid-template-columns:repeat(5,1fr)}
.mx-ht-s{position:relative;background:#fff;border:2px solid color-mix(in srgb,var(--key) 35%,#E5E7EB);border-radius:20px;padding:30px 20px 28px;text-align:center}
.mx-ht-s:not(:last-child):after{content:"";position:absolute;right:-16px;top:50%;width:14px;height:14px;border-top:3px solid var(--key);border-right:3px solid var(--key);transform:translateY(-50%) rotate(45deg);z-index:2}
.mx-ht-n{display:inline-block;background:var(--keybg);color:#fff;font-family:'Montserrat',sans-serif;font-weight:900;font-size:14px;letter-spacing:.06em;padding:6px 16px;border-radius:99px;margin-bottom:14px}
.mx-ht-s b{display:block;font-size:19px;font-weight:900;letter-spacing:-.03em;color:var(--ink0)}.mx-ht-s p{margin:8px 0 0;font-size:14.5px;line-height:1.6;color:var(--sub0)}
.mx-ht-per{margin:34px auto 0;display:flex;gap:10px 18px;justify-content:center;flex-wrap:wrap;font-size:16px;font-weight:700;color:var(--ink)}
.mx-ht-per b{background:var(--acc2);color:#fff;border-radius:6px;padding:4px 12px;font-size:14px;margin-left:10px}.mx-ht-per b:first-child{margin-left:0}
/* 경품 */
.mx-pz-w{display:grid;gap:18px;max-width:1040px;margin:0 auto}.mx-pz-w.n1{max-width:360px}.mx-pz-w.n2{grid-template-columns:repeat(2,1fr);max-width:760px}
.mx-pz-w.n3{grid-template-columns:repeat(3,1fr)}.mx-pz-w.n4{grid-template-columns:repeat(4,1fr)}
.mx-pz-c{background:#fff;border-radius:22px;padding:22px 20px 26px;box-shadow:0 14px 34px rgba(16,24,48,.07)}
.mx-pz-v{position:relative;aspect-ratio:1/1;border-radius:16px;background:var(--keypale);display:flex;align-items:center;justify-content:center;margin-bottom:16px;overflow:hidden}
.mx-pz-v img{max-width:86%;max-height:86%;object-fit:contain}.mx-pz-ic{width:38%;height:auto;color:var(--keyd)}
.mx-pz-v em{position:absolute;right:10px;top:10px;font-style:normal;background:var(--keybg);color:#fff;font-weight:900;font-size:14px;padding:5px 12px;border-radius:99px}
.mx-pz-c b{display:block;font-size:18px;font-weight:900;letter-spacing:-.03em;color:var(--ink0)}.mx-pz-c p{margin:6px 0 0;font-size:14.5px;line-height:1.6;color:var(--sub0)}
/* 점 로드맵 */
.mx-dt{position:relative;display:grid;grid-template-columns:repeat(var(--n,5),1fr);gap:8px;max-width:1040px;margin:0 auto}
.mx-dt.n2{--n:2}.mx-dt.n3{--n:3}.mx-dt.n4{--n:4}.mx-dt.n5{--n:5}.mx-dt.n6{--n:6}
.mx-dt:before{content:"";position:absolute;left:8%;right:8%;top:17px;height:2px;background:color-mix(in srgb,var(--acc) 30%,#D7DBE2)}
.mx-dt-s{position:relative;text-align:center}
.mx-dt-s i{position:relative;z-index:1;display:flex;margin:0 auto 14px;width:36px;height:36px;border-radius:50%;align-items:center;justify-content:center;font-style:normal;font-weight:900;
 background:#fff;border:2px solid color-mix(in srgb,var(--acc) 45%,#CBD0D8);color:color-mix(in srgb,var(--acc) 80%,#555)}
.mx-dt-s.on i{background:var(--acc2);border-color:var(--acc2);color:#fff;box-shadow:0 0 0 6px color-mix(in srgb,var(--acc) 22%,transparent)}
.mx-dt-s b{display:block;font-size:17px;font-weight:900;letter-spacing:-.03em;color:var(--ink)}
.mx-dt-s.on b{color:var(--acc)}
.mx-dt-s p{margin:8px auto 0;max-width:180px;font-size:13.5px;line-height:1.55;color:var(--sub)}
.mx-dt-v{display:block;width:2px;height:46px;margin:26px auto 18px;background:repeating-linear-gradient(180deg,var(--acc) 0 4px,transparent 4px 9px)}
.mx-dt-box{max-width:760px;margin:0 auto;background:var(--dk);border-radius:12px;padding:26px 30px}
.mx-dt-box p{margin:0;color:#fff;font-size:clamp(17px,1.9vw,22px);font-weight:700;line-height:1.6;letter-spacing:-.02em}
.mx-dt-box p em{font-style:normal;color:var(--hl-d,var(--hl));letter-spacing:.06em}
/* 원형 배지 */
.mx-cc-w{display:grid;grid-template-columns:repeat(var(--n,4),1fr);gap:22px;max-width:1080px;margin:0 auto}
.mx-cc-w.n2{--n:2;max-width:620px}.mx-cc-w.n3{--n:3;max-width:860px}.mx-cc-w.n4{--n:4}.mx-cc-w.n5{--n:5}
.mx-cc{aspect-ratio:1/1;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:14%;box-shadow:0 18px 40px rgba(16,40,80,.1)}
.mx-cc b{display:block;font-size:clamp(17px,1.7vw,21px);font-weight:900;letter-spacing:-.035em;color:var(--acc);margin-bottom:10px;line-height:1.3}
.mx-cc p{margin:0;font-size:14.5px;line-height:1.6;color:var(--sub0);word-break:keep-all}
/* 라벨 카드 */
.mx-pc-w{display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:18px;max-width:1060px;margin:0 auto}
.mx-pc-w.n2{--n:2}.mx-pc-w.n4{--n:4}
.mx-pc{text-align:left;border-radius:16px;padding:30px 28px 32px;background:linear-gradient(180deg,#F6F6F8,var(--keypale));border:1px solid #ECEDF1}
.mx-pc-p{margin:0 0 18px}.mx-pc-p span{display:inline-block;background:var(--acc2);color:#fff;font-weight:800;font-size:13px;padding:5px 14px;border-radius:99px}
.mx-pc h4{margin:0 0 16px;font-size:clamp(22px,2.2vw,28px);font-weight:900;letter-spacing:-.04em;color:var(--ink0);padding-bottom:16px;border-bottom:1px solid color-mix(in srgb,var(--acc) 30%,#DDD)}
.mx-pc p{margin:0;font-size:15.5px;line-height:1.75;color:var(--sub0)}
.mx-pc ul{margin:0;padding:0 0 0 18px}.mx-pc li{font-size:15px;line-height:1.85;color:var(--sub0)}
/* 후기 월 */
.mx-wall{padding:110px 24px}
.mx-wall-bg{position:absolute;inset:-20% -10%;display:flex;flex-wrap:wrap;gap:10px 40px;align-content:center;transform:rotate(-8deg);opacity:.12;pointer-events:none}
.mx-wall-bg span{font-family:var(--mmen);font-weight:900;font-size:110px;line-height:1;color:#fff;white-space:nowrap}
.mx-wall-h{color:#fff!important;margin-bottom:40px}
.mx-wall-l{list-style:none;margin:0 auto;padding:30px 34px;max-width:960px;display:grid;grid-template-columns:1fr 1fr;gap:0 40px;border-radius:20px;
 background:rgba(0,0,0,.22);border:1px solid rgba(255,255,255,.3);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
.mx-wall-l li{padding:16px 6px;border-bottom:1px solid rgba(255,255,255,.22)}
.mx-wall-l p{margin:0;font-size:15.5px;line-height:1.6;font-weight:600;color:#fff}.mx-wall-l small{display:block;margin-top:6px;font-size:13px;color:#fff}
@media(max-width:900px){
 .mm-kvg,.mm-kvg-in{min-height:720px}.mm-kvg-in{padding:40px 18px 44px}
 .mm-kvg-chips{position:static;flex-direction:row;flex-wrap:wrap;justify-content:center;margin-bottom:18px}.mm-kvg-chips span{font-size:13.5px;padding:7px 14px}
 .mm-kvg-k{white-space:normal;width:86vw;max-width:340px;letter-spacing:.06em;line-height:1.5;top:24%;font-size:13px}
 .mx-sch-hint{display:block}
 .mm-kvg-stage{min-height:440px}.mm-kvg-ph{max-width:92%;height:calc(100% - 40px);max-height:420px;bottom:-30px}.mm-kvg.ph:after{height:220px}.mm-kvg.ph .mm-kvg-foot{margin-top:-60px}.mm-kvg-k{letter-spacing:.16em;top:30%}
 .mm-kvg-play{right:12px;top:auto;bottom:200px;width:78px;height:78px}.mm-kvg-play i{font-size:22px}
 .mm-kvq-in{grid-template-columns:1fr;padding:56px 22px;gap:34px;min-height:0}.mm-kvq-r{order:-1}.mm-kvq-badge{width:104px;height:104px;font-size:14px;right:0;bottom:-6%}
 .mx-tr-w.n2,.mx-tr-w.n3,.mx-tr-w.n4{grid-template-columns:1fr}
 .mx-vs-w.n2,.mx-vs-w.n3{grid-template-columns:1fr}
 .mx-gift.img .ed-in{grid-template-columns:1fr}.mx-gift .ed-in{text-align:center}.mx-gift-l{text-align:left}
 .mx-pl-side{position:static;flex-direction:row;justify-content:center;margin-bottom:14px}.mx-pl-side a{width:74px;height:74px;font-size:16px}
 .mx-pl-s,.mx-pl-s.ph{grid-template-columns:1fr;padding:24px 18px}.mx-pl-ph{position:relative;left:auto;transform:none;height:300px;max-width:100%;margin:0 auto;order:2}
 .mx-pl-s.ph .mx-pl-r{grid-column:auto;order:3}
 .mx-bp,.mx-bp.r{grid-template-columns:1fr;padding:30px 24px;gap:24px}.mx-bp.r .mx-bp-t{order:0}
 .mx-in-body{grid-template-columns:1fr}.mx-in-ar{transform:rotate(90deg)}
 .mx-pd-row{grid-template-columns:1fr;gap:12px}.mx-pd-pr{justify-content:flex-start}.mx-pd-buy{text-align:center}
 .mx-sc-g{grid-template-columns:1fr;gap:34px}.mx-sc-stk{height:320px}.mx-sc.solo .mx-sc-l{grid-template-columns:1fr}
 .mx-ht-w.n2,.mx-ht-w.n3,.mx-ht-w.n4,.mx-ht-w.n5{grid-template-columns:1fr}.mx-ht-s:not(:last-child):after{right:50%;top:auto;bottom:-16px;transform:translateX(50%) rotate(135deg)}
 .mx-pz-w.n2,.mx-pz-w.n3,.mx-pz-w.n4{grid-template-columns:1fr 1fr}
 .mx-dt{grid-template-columns:1fr 1fr;row-gap:26px}.mx-dt:before{display:none}
 .mx-cc-w,.mx-cc-w.n3,.mx-cc-w.n4,.mx-cc-w.n5{grid-template-columns:1fr 1fr;gap:12px}.mx-cc{padding:10%}.mx-cc p{font-size:12.5px}.mx-cc b{font-size:15px;margin-bottom:6px}
 .mx-pc-w,.mx-pc-w.n2,.mx-pc-w.n4{grid-template-columns:1fr}
 .mx-wall-l{grid-template-columns:1fr;padding:20px}.mx-wall-bg span{font-size:64px}
}
"""

# ── B. 히어로 2종 추가: 시그널형(대형 로고 뒤 강사) · 포스터형(브러시 로고 + 인용 문구) ──
def _v27_logo_fs(wm: str, width: int, max_px: int, logo: str = None):
    logo = logo or (_MM_CTX.get("skin") or {}).get("logo") or "montserrat"
    ratio = SK_LOGO_RATIO.get(logo, .7)
    if re.search(r"[가-힣]", wm):
        ratio = max(ratio, .96)
    n = max(1, len(wm.replace(" ", ""))) * ratio + wm.count(" ") * .28
    fs = int(min(max_px, width / n))
    mn = int(max(30, min(fs, 330 / n)))
    return fs, mn

def _v27_chips(b) -> list:
    return [str(c).strip() for c in (b.get("chips") or []) if str(c).strip() and not _st_is_placeholder(str(c))][:3]

def _mm_hero_signal(b, x):
    photo = x.get("photo")
    wm = strip_hanja(str(b.get("wordmark") or x.get("label") or "")).strip() or "TITLE"
    kicker, sub = str(b.get("kicker") or ""), str(b.get("sub") or "")
    slogan = [t.strip() for t in str(b.get("slogan") or "").split("/") if t.strip()]
    subj, inst = x.get("subject", ""), x.get("inst", "")
    year = str(get_season().get("year", ""))
    top = kicker or " · ".join(t for t in (f"{year} 수능", subj, inst and inst + " 선생님") if t)
    fs, mn = _v27_logo_fs(wm, 1120, 320)
    chips = _v27_chips(b)
    vid = (x.get("anchors") or {}).get("video")
    tag = " ".join(slogan) if slogan else ""
    return (f'<section class="mm-hero mm-kvg{" ph" if photo else ""}">{_mm_sky(x)}<div class="mm-kvg-in">'
            + (f'<div class="mm-kvg-chips">' + "".join(f'<span{" class=f" if k == 0 else ""}>{_mm_e(c)}</span>' for k, c in enumerate(chips)) + '</div>' if chips else "")
            + f'<div class="mm-kvg-stage"><div class="mm-kvg-lw"><h1 class="mm-kvg-logo" style="font-size:clamp({mn}px,{fs / 14.4:.1f}vw,{fs}px)">{_mm_e(wm)}</h1>'
            f'<p class="mm-kvg-k">{_mm_rich(top)}</p></div>'
            + (f'<img class="mm-kvg-ph" src="{photo}" alt="{_mm_e(inst)}">' if photo else "")
            + '</div><div class="mm-kvg-foot">' + (f'<p class="mm-kvg-t">{_mm_rich(tag)}</p>' if tag else "")
            + f'<p class="mm-hero-sub">{_mm_rich(sub)}</p>{_mm_btns(x, True)}</div>'
            + (f'<a class="mm-kvg-play" href="#{vid}" data-cta="hero-play"><i aria-hidden="true">▶</i><span>OT 보기</span></a>' if vid else "")
            + '</div></section>')

def _mm_hero_poster(b, x):
    wm = strip_hanja(str(b.get("wordmark") or x.get("label") or "")).strip() or "TITLE"
    kicker, sub = str(b.get("kicker") or ""), str(b.get("sub") or "")
    slogan = [t.strip() for t in str(b.get("slogan") or "").split("/") if t.strip()]
    subj, inst = x.get("subject", ""), x.get("inst", "")
    year = str(get_season().get("year", ""))
    top = kicker or " · ".join(t for t in (f"{year} 수능", subj, inst and inst + " 선생님") if t)
    parts = wm.split() if 2 <= len(wm.split()) <= 3 else [wm]
    if len(parts) == 1 and "-" in wm.strip("-") and len(wm) >= 6:
        a_, b_ = wm.split("-", 1)
        parts = [a_ + "-", b_]
    longest = max(parts, key=len)
    fs, mn = _v27_logo_fs(longest, 600, 260)
    chips = _v27_chips(b)
    head = "<br>".join(_mm_rich(t) for t in (slogan or [sub or wm]))
    return (f'<section class="mm-hero mm-kvq">{_mm_sky(x)}<div class="mm-kvq-in"><div class="mm-kvq-l"><i class="mm-kvq-qm" aria-hidden="true">“</i>'
            f'<h1 class="mm-kvq-h">{head}</h1>' + (f'<p class="mm-hero-sub">{_mm_rich(sub)}</p>' if slogan and sub else "")
            + f'{_mm_btns(x)}</div><div class="mm-kvq-r{" one" if len(parts) == 1 else ""}"><p class="mm-kvq-tag">{_mm_rich(top)}</p>'
            f'<p class="mm-kvq-logo" style="font-size:clamp({mn}px,{fs / 14.4:.1f}vw,{fs}px)">' + "<br>".join(_mm_e(p) for p in parts) + '</p>'
            + (f'<span class="mm-kvq-badge">{_mm_e(chips[0])}</span>' if chips else "") + '</div></div></section>')

_mm_hero_v26 = _mm_hero

def _mm_hero(b, x):
    v = b.get("variant")
    if v == "kv_signal":
        return _mm_hero_signal(b, x)
    if v == "kv_poster":
        return _mm_hero_poster(b, x)
    return _mm_hero_v26(b, x)

MM_HERO_ORDER += ["kv_signal", "kv_poster"]
MM_HERO_NEEDS.update({"kv_signal": set(), "kv_poster": set()})
MM_HERO_LABELS.update({"kv_signal": "시그널형 — 대형 로고 뒤 강사", "kv_poster": "포스터형 — 브러시 로고 + 인용 문구"})
MM_HERO_DESC.update({"kv_signal": "화면을 가득 채운 세로 로고 뒤에 강사 누끼, 빛줄기와 배지 — 신규 강좌 런칭 첫인상 (사진 없어도 로고만으로 완성)",
                     "kv_poster": "왼쪽 큰 따옴표 문구 + 오른쪽 기울어진 컨셉 컬러 로고와 라벨 박스 — 사진 없이도 강렬한 개편·이벤트형"})
for _t in MM_THEMES.values():
    _t["heroes"] = list(dict.fromkeys(_t["heroes"] + ["kv_signal", "kv_poster"]))
ED_HERO_VARIANTS.update({k: MM_HERO_LABELS[k] for k in ("kv_signal", "kv_poster")})
for _k in MM_THEMES:
    if _k in ED_THEMES:
        ED_THEMES[_k]["heroes"] = list(MM_THEMES[_k]["heroes"])
MM_RENDERERS["hero"] = _mm_hero

# ── C. 마이맥 전용 모듈 ──
def _v27_assets(x, *kinds) -> list:
    A = [a for a in (x.get("assets") or {}).values() if isinstance(a, dict) and a.get("data")]
    out = []
    for k in kinds:
        lst = sorted([a for a in A if a.get("kind") == k], key=lambda a: not a.get("main"))
        out += [a["data"] for a in lst if a["data"] not in out]
    return out

def _v27_pick(b, x, *kinds) -> list:
    a = (x.get("assets") or {}).get(b.get("_img") or "")
    first = [a["data"]] if a and a.get("data") else []
    return first + [u for u in _v27_assets(x, *kinds) if u not in first]

def _v27_wire(t, d):
    return f'<div class="ed-wire mx-wire"><b>{_mm_e(t)}</b><span>{_mm_e(d)}</span></div>'

def _v27_sec(cls, inner, extra=""):
    return f'<section class="ed-sec mm-sec {cls}"{extra}><div class="ed-in">{inner}</div></section>'

def mx_schedule(b, x):
    rows = x.get("schedule") or []
    head = _mm_head(b.get("label") or "Schedule", b.get("title") or "시기에 맞춰 이어지는 학습", b.get("sub", ""))
    if not rows:
        return _v27_sec("mm-tint mx-sch", head + _v27_wire("일정표 자리", "STEP 01 › 일정 칸에 '1호 | 12월 말 | SEASON 1 | 내용'처럼 넣으면 표가 들어갑니다")) if x.get("sb") else ""
    n = len(rows)
    r1 = b.get("row1") or "구성"
    r2 = b.get("row2") or ("입고일" if any("호" in r[0] for r in rows) else "일정")
    g = f'style="--n:{n}"'
    cells1 = "".join(f'<span class="c">{_mm_e(r[0])}</span>' for r in rows)
    cells2 = "".join(f'<span class="c">{_mm_e(r[1])}</span>' for r in rows)
    seas, k = [], 0
    while k < n:
        s_ = rows[k][2]
        j = k
        while j + 1 < n and rows[j + 1][2] == s_:
            j += 1
        desc = next((rows[z][3] for z in range(k, j + 1) if rows[z][3]), "")
        seas.append((s_, desc, j - k + 1))
        k = j + 1
    bars = "".join((f'<div class="mx-sch-bar" style="grid-column:span {sp}"><b>{_mm_e(s_)}</b>' + (f'<p>{_mm_e(d)}</p>' if d else "") + '</div>')
                   if s_ else f'<i style="grid-column:span {sp}"></i>' for s_, d, sp in seas)
    has_s = any(s_ for s_, _, _ in seas)
    return _v27_sec("mm-tint mx-sch", head + f'<div class="mx-sch-w"><div class="mx-sch-g" {g}><span class="h">{_mm_e(r1)}</span>{cells1}'
                    f'<span class="h">{_mm_e(r2)}</span>{cells2}</div>'
                    + (f'<div class="mx-sch-g s" {g}><i></i>{bars}</div>' if has_s else "") + '</div>'
                    + ('<p class="mx-sch-hint">옆으로 넘겨 보세요 →</p>' if n > 4 else ""))

def mx_tracks(b, x):
    tr = [t for t in (b.get("tracks") or []) if isinstance(t, dict) and (t.get("title") or t.get("items"))][:4]
    if not tr:
        return ""
    cols = "".join(f'<div class="mx-tr-c"><p class="mx-tr-h"><span>{_mm_e(t.get("tag", ""))}</span><b>{_mm_rich(t.get("title", ""))}</b></p>'
                   f'<div class="mx-tr-i n{min(len(t.get("items") or []), 4)}">' + "".join(f'<em>{_mm_e(i)}</em>' for i in (t.get("items") or [])[:6]) + '</div></div>'
                   for t in tr)
    return _v27_sec("mm-lt mx-tr", _mm_head(b.get("label") or "", b.get("title", ""), b.get("sub", "")) + f'<div class="mx-tr-w n{len(tr)}">{cols}</div>')

def mx_versions(b, x):
    vs = x.get("versions") or []
    head = ((f'<p class="mx-vs-pill"><span>{_mm_e(b.get("pill"))}</span></p>' if b.get("pill") else "")
            + _mm_head("", b.get("title") or "학습 스타일에 맞게 고르세요", b.get("sub", "")))
    if not vs:
        return _v27_sec("mm-tint mx-vs", head + _v27_wire("버전 비교 카드 자리", "STEP 01 › 버전 칸에 '현장강의ver | 36차시 완성 | 개강 12월 24일 | 완강 3월 15일 | 설명'처럼 넣으면 카드가 들어갑니다")) if x.get("sb") else ""
    imgs = _v27_pick(b, x, "lecture", "screen")
    ph = x.get("photo")
    wm = x.get("label", "")
    cards = ""
    for k, v in enumerate(vs[:3]):
        img = imgs[k] if k < len(imgs) else ""
        scr = (f'<img src="{img}" alt="">' if img else (f'<img class="cut" src="{ph}" alt="">' if ph else "") + f'<b class="mx-vs-wm">{_mm_e(wm)}</b>')
        chips = "".join(f'<span>{_mm_e(c)}</span>' for c in (v["open"], v["end"]) if c)
        cards += (f'<div class="mx-vs-c k{k}"><p class="mx-vs-t"><b>{_mm_e(wm)}</b><span>{_mm_e(v["name"])}</span></p>'
                  + (f'<p class="mx-vs-big">{_mm_e(v["big"])}</p>' if v["big"] else "")
                  + f'<div class="mx-mon"><div class="mx-mon-s">{scr}</div><i aria-hidden="true"></i></div>'
                  + (f'<div class="mx-vs-chips">{chips}</div>' if chips else "")
                  + (f'<p class="mx-vs-d">{_mm_rich(v["desc"])}</p>' if v["desc"] else "")
                  + (f'<p class="mx-vs-f">{_mm_rich(v["foot"])}</p>' if v["foot"] else "") + '</div>')
    return _v27_sec("mm-tint mx-vs", head + f'<div class="mx-vs-w n{min(len(vs), 3)}">{cards}</div>')

def mx_gift(b, x):
    rows = x.get("benefit_rows") or []
    imgs = _v27_pick(b, x, "goods") or (x.get("books") or [])[:1]
    t = [p.strip() for p in str(b.get("title") or "").split("/") if p.strip()]
    if not t and not rows and not imgs:
        return ""
    title = (f'{_mm_rich(t[0])}' + (f'<br><em class="mx-gift-2">{_mm_rich(t[1])}</em>' if len(t) > 1 else "")) if t else "특별 혜택"
    per = x.get("period") or ""
    a = x.get("anchors") or {}
    tgt = a.get("howto") or a.get("prizes") or a.get("benefit") or a.get("pass_box") or a.get("product")
    soldout = any("소진" in s for s in [str(x.get("notice") or "")] + [" ".join(r) for r in rows])
    lis = "".join(f'<li><b>{_mm_e(k)}</b>{_mm_e(v)}</li>' for k, v in rows[:4])
    return (f'<section class="ed-sec mm-sec mx-key mx-gift{" img" if imgs else ""}"><div class="ed-in"><div class="mx-gift-t">'
            f'<p class="mx-gift-lab">{_mm_e(b.get("label") or "Special Merit")}</p><h2 class="mx-gift-h">{title}</h2>'
            + (f'<p class="mx-gift-sub">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "")
            + (f'<p class="mx-gift-per"><span>기간</span>{_mm_e(per)}</p>' if per else "")
            + (f'<ul class="mx-gift-l">{lis}</ul>' if lis else "")
            + (f'<a class="mx-gift-btn" href="#{tgt}" data-cta="gift">자세히 보기</a>' if tgt else "") + '</div>'
            + (f'<div class="mx-gift-v"><img src="{imgs[0]}" alt="">' + ('<span class="mx-gift-badge">소진 시<br>마감</span>' if soldout else "") + '</div>' if imgs else "")
            + '</div></section>')

def mx_player(b, x):
    ph = x.get("photo")
    pts = [str(p) for p in (b.get("points") or []) if str(p).strip()][:3]
    tg = [str(p) for p in (b.get("targets") or []) if str(p).strip()][:4]
    chips = _v27_chips(b)
    vid = (x.get("anchors") or {}).get("video")
    head = _mm_head(b.get("label") or "Preview", b.get("title", ""), b.get("sub", ""))
    left = ((f'<div class="mx-pl-chips">' + "".join(f'<span{" class=f" if k == 0 else ""}>{_mm_e(c)}</span>' for k, c in enumerate(chips)) + '</div>' if chips else "")
            + (f'<p class="mx-pl-lead">{_mm_rich(b.get("lead"))}</p>' if b.get("lead") else "")
            + "".join(f'<p class="mx-pl-pt">{_mm_rich(p)}</p>' for p in pts))
    right = ('<p class="mx-pl-rt">수강 추천 대상</p>' + "".join(f'<p class="mx-pl-tg"><i aria-hidden="true">✓</i><span>{_mm_rich(t)}</span></p>' for t in tg)) if tg else ""
    side = (f'<div class="mx-pl-side"><a href="#{vid}" data-cta="player-ot"><b>OT</b>Play!</a></div>' if vid else "")
    return _v27_sec("mm-tint mx-pl", head + f'<div class="mx-pl-w">{side}<div class="mx-pl-f"><div class="mx-pl-s{" ph" if ph else ""}">'
                    f'<div class="mx-pl-l">{left}</div>' + (f'<img class="mx-pl-ph" src="{ph}" alt="{_mm_e(x.get("inst", ""))}">' if ph else "")
                    + f'<div class="mx-pl-r">{right}</div></div><div class="mx-pl-bar" aria-hidden="true"><i class="pl"></i><i class="tr"><b></b></i><i class="ic"></i></div></div></div>')

def mx_book_panels(b, x):
    pn = [p for p in (b.get("panels") or []) if isinstance(p, dict) and (p.get("title") or p.get("desc"))][:5]
    imgs = _v27_pick(b, x, "book_detail") or list(x.get("books") or [])
    if not pn:
        return ""
    rows = ""
    for k, p in enumerate(pn):
        img = imgs[k] if k < len(imgs) else (imgs[0] if len(imgs) == 1 and k == 0 else "")
        items = "".join(f'<li>{_mm_rich(t)}</li>' for t in (p.get("items") or [])[:4])
        rows += (f'<div class="mx-bp{" r" if k % 2 else ""}{" noimg" if not img else ""}"><div class="mx-bp-t"><span class="mx-bp-n">{_mm_e(p.get("no") or f"{k + 1:02d}")}</span>'
                 f'<h4>{_mm_rich(p.get("title", ""))}</h4><p>{_mm_rich(p.get("desc", ""))}</p>' + (f'<ul>{items}</ul>' if items else "") + '</div>'
                 + (f'<div class="mx-bp-v"><img src="{img}" alt=""></div>' if img else "") + '</div>')
    return _v27_sec("mm-lt mx-bps", _mm_head(b.get("label") or "Textbook", b.get("title") or "교재 구성", b.get("sub", "")) + rows)

def mx_innov(b, x):
    pts = [p for p in (b.get("points") or []) if isinstance(p, dict) and (p.get("title") or p.get("after"))][:3]
    if not pts:
        return ""
    imgs = _v27_pick(b, x, "lecture", "screen", "etc")
    out = ""
    for k, p in enumerate(pts):
        box = (f'<div class="mx-in-box"><p class="mx-in-pill">{_mm_e(p.get("pill") or f"POINT {k + 1}")}</p><p class="mx-in-t">'
               + (f'<span class="mx-in-badge">{_mm_e(p.get("badge"))}</span>' if p.get("badge") else "") + f'{_mm_rich(p.get("title", ""))}</p></div>')
        im = imgs[k * 2:k * 2 + 2] if imgs else []
        L = (f'<div class="mx-in-imgs n{len(im)}">' + "".join(f'<img src="{u}" alt="">' for u in im) + '</div>') if im else \
            (f'<div class="mx-in-c b"><small>이전</small><p>{_mm_rich(p.get("before"))}</p></div>' if p.get("before") else "")
        R = f'<div class="mx-in-c a"><small>{_mm_e(x.get("label", "") or "NOW")}</small><p>{_mm_rich(p.get("after"))}</p></div>' if p.get("after") else ""
        body = f'<div class="mx-in-body">{L}' + ('<i class="mx-in-ar" aria-hidden="true"></i>' if L and R else "") + f'{R}</div>' if (L or R) else ""
        out += f'<div class="mx-in">{box}{body}</div>'
    return _v27_sec("mm-lt mx-ins", _mm_head(b.get("label") or "Innovation", b.get("title", ""), b.get("sub", "")) + out)

def mx_product(b, x):
    p = x.get("pass") or {}
    if not (p.get("name") or p.get("price")):
        return _v27_sec("mm-lt mx-pd", _mm_head("", b.get("title") or "수강 신청") + _v27_wire("강좌 상품 자리", "STEP 01 › 구매 · 혜택에 상품명·가격을 넣으면 상품 행이 들어갑니다")) if x.get("sb") else ""
    year = str(st.session_state.get("target_year") or get_season().get("year", ""))
    tags = [t for t in (x.get("subject"), x.get("target"), x.get("inst") and x.get("inst") + " 선생님") if t]
    inc = [t.strip() for t in str(p.get("includes") or "").splitlines() if t.strip()]
    lines = []
    for t in inc[:4]:
        m = re.match(r"(.+?)\s*[|:：]\s*(.+)$", t)
        lines.append((m.group(1), m.group(2)) if m else (t, ""))
    orig, price = _ed_won(p.get("orig", "")), _ed_won(p.get("price", ""))
    disc = str(p.get("disc") or "").strip()
    if re.fullmatch(r"\d+(\.\d+)?", disc):
        disc += "%"
    link = _ed_safe_url(p.get("link"))
    vid = (x.get("anchors") or {}).get("video")
    lis = "".join(f'<p><span>{_mm_e(a)}</span>' + (f'<b>{_mm_e(c)}</b>' if c else "") + '</p>' for a, c in lines)
    return _v27_sec("mm-lt mx-pd", _mm_head("", b.get("title") or "수강 신청") + f'<div class="mx-pd-box"><div class="mx-pd-tags">'
                    + "".join(f'<span class="k{k}">{_mm_e(t)}</span>' for k, t in enumerate(tags)) + '</div><div class="mx-pd-row">'
                    f'<div class="mx-pd-n"><b>[{_mm_e(year)}] {_mm_e(p.get("name") or x.get("label", ""))}</b>' + (f'<div class="mx-pd-inc">{lis}</div>' if lis else "") + '</div>'
                    + (f'<a class="mx-pd-ot" href="#{vid}" data-cta="product-ot">OT</a>' if vid else "")
                    + '<div class="mx-pd-pr">' + (f'<em>{_mm_e(disc)}</em>' if disc else "") + (f'<s>{_mm_e(orig)}</s>' if orig else "")
                    + f'<b>{_mm_e(price or "가격 입력 필요")}</b></div>'
                    + (f'<a class="mx-pd-buy" href="{_ehtml.escape(link)}" data-cta="product">수강 신청</a>' if link else '<span class="mx-pd-buy off">구매 링크 입력 필요</span>')
                    + '</div>' + (f'<p class="mx-pd-note">{_mm_e(p.get("note"))}</p>' if p.get("note") else "") + '</div>')

def mx_showcase(b, x):
    items = [it for it in (b.get("items") or []) if isinstance(it, dict) and (it.get("title") or it.get("desc"))][:4]
    if not items and not b.get("title"):
        return ""
    imgs = _v27_pick(b, x, "screen", "book_detail", "etc")[:3]
    lis = "".join(f'<li><i aria-hidden="true">✓</i><div><b>{_mm_rich(it.get("title", ""))}</b><p>{_mm_rich(it.get("desc", ""))}</p></div></li>' for it in items)
    t = f'<p class="mm-lab">{_mm_e(b.get("label") or "Showcase")}</p><h2 class="mm-h">{_mm_title(b.get("title", ""))}</h2><ul class="mx-sc-l">{lis}</ul>'
    q = f'<p class="mx-sc-q"><i aria-hidden="true">“</i>{_mm_rich(b.get("quote"))}<i aria-hidden="true">”</i></p>' if b.get("quote") else ""
    if imgs:
        stack = "".join(f'<img class="s{k}" src="{u}" alt="">' for k, u in enumerate(imgs))
        dots = "".join(f'<i{" class=on" if k == 0 else ""}></i>' for k in range(len(imgs)))
        return (f'<section class="ed-sec mm-sec mm-dk mx-sc"><div class="ed-in"><div class="mx-sc-g"><div class="mx-sc-v"><div class="mx-sc-stk n{len(imgs)}">{stack}</div>'
                f'<p class="mx-sc-dots" aria-hidden="true">{dots}</p></div><div class="mx-sc-t">{t}</div></div>{q}</div></section>')
    return f'<section class="ed-sec mm-sec mm-dk mx-sc solo"><div class="ed-in"><div class="mx-sc-t">{t}</div>{q}</div></section>'

def mx_howto(b, x):
    steps = x.get("howto") or [(s_.get("title", ""), s_.get("desc", "")) for s_ in (b.get("steps") or []) if isinstance(s_, dict) and s_.get("title")]
    if not steps:
        return ""
    cells = "".join(f'<div class="mx-ht-s"><span class="mx-ht-n">STEP {k + 1}</span><b>{_mm_rich(t)}</b>' + (f'<p>{_mm_rich(d)}</p>' if d else "") + '</div>'
                    for k, (t, d) in enumerate(steps[:5]))
    return _v27_sec("mm-lt mx-ht", _mm_head(b.get("label") or "How to", b.get("title") or "참여 방법", b.get("sub", "")) + f'<div class="mx-ht-w n{min(len(steps), 5)}">{cells}</div>'
                    + (f'<p class="mx-ht-per"><b>이벤트 기간</b>{_mm_e(x.get("period"))}' + (f'<b>발표</b>{_mm_e(x.get("announce"))}' if x.get("announce") else "") + '</p>' if x.get("period") else ""))

V27_GIFT_SVG = ('<svg class="mx-pz-ic" aria-hidden="true" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round">'
                '<rect x="9" y="24" width="46" height="12" rx="2"/><path d="M13 36v18h38V36M32 24v30"/><path d="M32 24c-4-9-16-12-16-5 0 5 8 5 16 5zM32 24c4-9 16-12 16-5 0 5-8 5-16 5z"/></svg>')

def mx_prizes(b, x):
    pz = x.get("prizes") or []
    if not pz:
        return _v27_sec("mm-tint mx-pz", _mm_head("", b.get("title") or "경품 안내") + _v27_wire("경품 카드 자리", "STEP 01 › 이벤트 정보 › 경품 칸에 '경품명 | 인원 | 설명'처럼 넣으면 카드가 들어갑니다")) if x.get("sb") else ""
    imgs = _v27_pick(b, x, "goods")
    cards = ""
    for k, (nm, cnt, d) in enumerate(pz[:6]):
        img = imgs[k] if k < len(imgs) else ""
        cards += (f'<div class="mx-pz-c"><div class="mx-pz-v">' + (f'<img src="{img}" alt="">' if img else V27_GIFT_SVG)
                  + (f'<em>{_mm_e(cnt)}</em>' if cnt else "") + f'</div><b>{_mm_e(nm)}</b>' + (f'<p>{_mm_e(d)}</p>' if d else "") + '</div>')
    return _v27_sec("mm-tint mx-pz", _mm_head(b.get("label") or "Gift", b.get("title") or "경품 안내", b.get("sub", "")) + f'<div class="mx-pz-w n{min(len(pz), 4)}">{cards}</div>')

# 기존 섹션의 새 레이아웃 4종 (레퍼런스: 시그널 단계 점 · 원형 배지 / 매월승리 라벨 카드 · 컬러 띠 / 임팩트 후기 월)
_mm_flow_v26, _mm_three_v26, _mm_stmt_v26, _mm_rev_v26 = mm_flow_v, mm_three_col_v, mm_statement_v, mm_reviews_v

def mm_flow_v27(b, x):
    if _mm_lay(b, "flow", "table") != "dots":
        return _mm_flow_v26(b, x)
    steps = [s_ for s_ in (b.get("steps") or []) if isinstance(s_, dict)][:6]
    if not steps:
        return _mm_flow_v26(b, x)
    nodes = "".join(f'<div class="mx-dt-s{" on" if k == 0 else ""}"><i aria-hidden="true">{"✓" if k == 0 else "+"}</i><b>{_mm_rich(s_.get("label", ""))}</b>'
                    + (f'<p>{_mm_rich(s_.get("desc", ""))}</p>' if s_.get("desc") else "") + '</div>' for k, s_ in enumerate(steps))
    res = (f'<div class="mx-dt-box"><p>{_mm_rich(b.get("result"))}</p></div>') if b.get("result") else ""
    return _v27_sec("mm-lt mx-dts", _mm_head("Process", b.get("title", "")) + f'<div class="mx-dt n{len(steps)}">{nodes}</div>'
                    + ('<i class="mx-dt-v" aria-hidden="true"></i>' if res else "") + res)

def mm_three_col_v27(b, x):
    lay = _mm_lay(b, "three_col", "bubble")
    items = [it for it in (b.get("items") or []) if isinstance(it, dict)][:5]
    if lay not in ("circles", "pillcards") or not items:
        return _mm_three_v26(b, x)
    head = _mm_head(b.get("title_en") or "Features", b.get("title_ko", ""))
    if lay == "circles":
        cells = "".join(f'<div class="mx-cc"><b>{_mm_rich(it.get("title", ""))}</b><p>{_mm_rich(it.get("desc", ""))}</p></div>' for it in items)
        return _v27_sec("mm-tint mx-ccs", head + f'<div class="mx-cc-w n{len(items)}">{cells}</div>')
    cards = ""
    for it in items:
        d = str(it.get("desc") or "")
        bl = [t.strip(" -·") for t in re.split(r"\s*/\s*|\n", d) if t.strip(" -·")]
        body = ('<ul>' + "".join(f'<li>{_mm_rich(t)}</li>' for t in bl) + '</ul>') if len(bl) >= 2 else f'<p>{_mm_rich(d)}</p>'
        cards += (f'<div class="mx-pc">' + (f'<p class="mx-pc-p"><span>{_mm_e(it.get("small"))}</span></p>' if it.get("small") else "")
                  + f'<h4>{_mm_rich(it.get("title", ""))}</h4>{body}</div>')
    return _v27_sec("mm-lt mx-pcs", head + f'<div class="mx-pc-w n{len(items)}">{cards}</div>')

def mm_statement_v27(b, x):
    if _mm_lay(b, "statement", "mark") != "keyband":
        return _mm_stmt_v26(b, x)
    line = str(b.get("line", ""))
    parts = re.split(r"([,，.])\s*", line, maxsplit=1)
    hl = (f'{_mm_rich(parts[0])}{_mm_e(parts[1])} <mark>{_mm_rich(parts[2])}</mark>' if len(parts) == 3 and parts[2].strip() else _mm_rich(line))
    return (f'<section class="ed-sec mm-sec mx-key mx-band"><div class="ed-in"><p class="mx-band-l">{hl}</p>'
            + (f'<p class="mx-band-s">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "") + '</div></section>')

def mm_reviews_v27(b, x):
    if _mm_lay(b, "reviews", "grid") != "wall":
        return _mm_rev_v26(b, x)
    revs = x.get("reviews") or []
    if not revs:
        return _mm_rev_v26(b, x)
    wm = _mm_e(x.get("label", "") or "REVIEW")
    wall = "".join(f'<span>{wm}</span>' for _ in range(24))
    items = "".join(f'<li><p>{_mm_e(t)}</p><small>{_mm_e(n)}</small></li>' for c, n, t in revs[:14])
    return (f'<section class="ed-sec mm-sec mx-key mx-wall"><div class="mx-wall-bg" aria-hidden="true">{wall}</div><div class="ed-in">'
            f'<h2 class="mm-h mx-wall-h">{_mm_title(b.get("title") or "수많은 선택에는 이유가 있습니다")}</h2>'
            f'<ul class="mx-wall-l">{items}</ul></div></section>')

MM_RENDERERS.update({"flow": mm_flow_v27, "three_col": mm_three_col_v27, "statement": mm_statement_v27, "reviews": mm_reviews_v27,
                     "schedule": mx_schedule, "tracks": mx_tracks, "versions": mx_versions, "gift": mx_gift, "player": mx_player,
                     "book_panels": mx_book_panels, "innov": mx_innov, "product": mx_product, "showcase": mx_showcase,
                     "howto": mx_howto, "prizes": mx_prizes})
MM_LAYOUTS["flow"].append(("dots", "점 로드맵 + 강조 박스", "dots"))
MM_LAYOUTS["three_col"] += [("circles", "원형 배지", "circles"), ("pillcards", "라벨 카드 (매거진형)", "card3")]
MM_LAYOUTS["statement"].append(("keyband", "컨셉 컬러 띠", "band"))
MM_LAYOUTS["reviews"].append(("wall", "후기 월 (컨셉 컬러 배경)", "wall"))
MM_LAYOUT_NAME = {t: {k: n for k, n, _ in v} for t, v in MM_LAYOUTS.items()}
MM_LAYOUT_SHAPE = {t: {k: s for k, _, s in v} for t, v in MM_LAYOUTS.items()}
MM_TONE_TYPE.update({"schedule": "t", "tracks": "l", "versions": "t", "gift": "k", "player": "t", "book_panels": "l", "innov": "l",
                     "product": "l", "showcase": "d", "howto": "l", "prizes": "t"})
MM_TONE_LAY.update({("flow", "dots"): "l", ("three_col", "circles"): "t", ("three_col", "pillcards"): "l", ("statement", "keyband"): "k",
                    ("reviews", "wall"): "k"})

# ── D. 입력 데이터 · AI 지시 · 섹션 라이브러리 · 목적별 구성 ──
V27_TYPES = {"schedule", "tracks", "versions", "gift", "player", "book_panels", "innov", "product", "showcase", "howto", "prizes"}
_ED_DEFAULTS.update({"ed_schedule": "", "ed_versions": "", "ed_period": "", "ed_howto": "", "ed_prizes": "", "ed_announce": "", "st_brief": ""})
for _k in ("ed_schedule", "ed_versions", "ed_period", "ed_howto", "ed_prizes", "ed_announce"):
    if _k not in ST_TEXT_KEYS:
        ST_TEXT_KEYS.append(_k)
ED_DATA_BLOCKS |= {"schedule", "versions", "product", "prizes"}

def _v27_lines(v) -> list:
    return [t.strip() for t in str(v or "").splitlines() if t.strip()]

def _v27_cols(t: str, n: int) -> list:
    c = [p.strip() for p in re.split(r"\s*\|\s*", t)]
    return (c + [""] * n)[:n]

def _v27_benefit_rows(v) -> list:
    out = []
    for r_ in _v27_lines(v):
        p = re.split(r"\s*[:：]\s*", r_, maxsplit=1)
        out.append([p[0], p[1]] if len(p) == 2 and p[1] else ["", r_])
    return out

def v27_inputs(x: dict):
    g = st.session_state.get
    x.setdefault("schedule", [_v27_cols(t, 4) for t in _v27_lines(g("ed_schedule"))])
    x.setdefault("versions", [dict(zip(("name", "big", "open", "end", "desc", "foot"), _v27_cols(t, 6))) for t in _v27_lines(g("ed_versions"))])
    x.setdefault("prizes", [tuple(_v27_cols(t, 3)) for t in _v27_lines(g("ed_prizes"))])
    x.setdefault("howto", [(re.sub(r"^\s*(?:STEP\s*\d+|\d+\s*[.)])\s*[.:·-]?\s*", "", a, flags=re.I), b_) for a, b_ in (_v27_cols(t, 2) for t in _v27_lines(g("ed_howto")))])
    x.setdefault("period", str(g("ed_period") or "").strip())
    x.setdefault("announce", str(g("ed_announce") or "").strip())
    x.setdefault("benefit_rows", _v27_benefit_rows(g("ed_benefit")))
    return x

_ed_inputs_text_v26 = _ed_inputs_text

def _ed_inputs_text() -> str:
    g = st.session_state.get
    extra = []
    for k, lab in (("ed_period", "이벤트·판매 기간"), ("ed_announce", "당첨자 발표"), ("ed_howto", "이벤트 참여 방법"), ("ed_prizes", "경품 (이름|인원|설명)"),
                   ("ed_schedule", "일정 (회차|날짜|시즌|내용)"), ("ed_versions", "강좌 버전 (이름|핵심|개강|완강|설명)")):
        v = str(g(k) or "").strip()
        if v:
            extra.append(f"- {lab}: {v.replace(chr(10), ' / ')}")
    kinds = sorted({a.get("kind") for a in (g("st_assets") or []) if isinstance(a, dict)})
    if kinds:
        extra.append("- 올린 이미지: " + ", ".join(ST_ASSET_KINDS.get(k, (k,))[0] for k in kinds if k))
    return _ed_inputs_text_v26() + ("\n" + "\n".join(extra) if extra else "")

_ed_brief_v26 = ed_brief

def ed_brief() -> str:
    c = st.session_state.get("_st_concept_txt") or ""
    return _ed_brief_v26() + ("\n" + c if c else "")

ED_BLOCK_SPECS["hero"] = (ED_BLOCK_SPECS["hero"][0], ED_BLOCK_SPECS["hero"][1][:-1]
                          + ',"chips":["[강좌 정보]에 있는 짧은 사실 0~2개 (예: 전차시 완강 / 2주 완성 / 스튜디오 ver. 개강) — 없으면 빈 목록"]}')
ED_BLOCK_SPECS.update({
    "schedule": ("월별·회차 일정표 (일정은 입력값을 코드가 표로 채움)",
                 '{"type":"schedule","nav":"일정","label":"영문 라벨 (예: Schedule)","title":"시기와 학습을 잇는 제목 — 날짜·회차는 쓰지 않는다","sub":"한 줄"}'),
    "tracks": ("주간·회차 학습 구성 (DAY 1~4 / DAY 5 등 — 메모에 있는 구성만)",
               '{"type":"tracks","nav":"학습 구성","title":"구성 섹션 제목","sub":"한 줄","tracks":[{"tag":"구간 라벨 (예: DAY 1~4)","title":"구간 이름 (예: 데일리 학습)","items":["구성 항목 — 메모에 있는 것만"]}]}'),
    "versions": ("버전·옵션 비교 카드 (버전 정보는 입력값을 코드가 채움)",
                 '{"type":"versions","nav":"버전 선택","pill":"짧은 윗줄 (예: 학습 스타일과 목적에 맞게 선택하는)","title":"비교 섹션 제목","sub":"한 줄"}'),
    "gift": ("사은품·특별 혜택 박스 (기간·혜택은 입력값을 코드가 채움)",
             '{"type":"gift","nav":"특별 혜택","label":"영문 라벨 (예: Special Merit)","title":"혜택을 말하는 제목 두 구절, 사이에 / — 입력한 혜택만 (예: 단교재 구매하고 / 달력 & 키링 굿즈 선물 받자)","sub":"한 줄 (선택)"}'),
    "player": ("강의 미리보기 — 영상 플레이어 화면 (강사 사진 + 추천 대상)",
               '{"type":"player","nav":"강의 미리보기","label":"짧은 라벨","title":"강의 방향을 말하는 제목, 핵심어 [[ ]]","sub":"한 줄",'
               '"lead":"화면 왼쪽 첫 문장 (20~34자)","points":["화면 왼쪽 문장 3개 (각 18~32자, 강좌 정보 근거)"],"targets":["수강 추천 대상 4개 (각 12~24자)"]}'),
    "book_panels": ("교재 구성 패널 (교재 정보 근거)",
                    '{"type":"book_panels","nav":"교재 구성","title":"교재 구성 제목","sub":"한 줄","panels":[{"no":"01","title":"구성 이름 (입력한 교재 구성)","desc":"설명 1~2문장","items":["특징 짧게 2~3개"]}]}'),
    "innov": ("혁신 포인트 박스 (달라진 점 · 메모 근거)",
              '{"type":"innov","nav":"달라진 점","title":"섹션 제목","sub":"한 줄","points":[{"pill":"POINT 1. 바뀐 점을 말하는 짧은 문장","title":"강조 한 줄","badge":"짧은 영문 배지 (예: NEW) 또는 빈칸","before":"이전·일반적인 방식 한 줄","after":"이 강좌가 바꾼 방식 한 줄"}]}  — points 1~3개, 메모에 있는 변화만'),
    "product": ("강좌 상품 목록 (가격은 입력값을 코드가 채움)", '{"type":"product","nav":"수강 신청","title":"상품 섹션 제목 — 가격·숫자는 쓰지 않는다"}'),
    "showcase": ("자료 쇼케이스 — 이미지 + 체크 리스트 (매거진·앱 화면·교재 내지)",
                 '{"type":"showcase","nav":"구성","label":"영문 라벨","title":"제목 (예: 조교들이 수험생에게 전하는 이야기)","items":[{"title":"항목 제목 8~16자","desc":"설명 1~2문장"}],"quote":"맨 아래 강조 한 문장"}  — items 3개'),
    "howto": ("이벤트 참여 방법 STEP (입력·메모에 있는 방법만)",
              '{"type":"howto","nav":"참여 방법","title":"참여 방법 제목 — 컨셉의 상황 말로","sub":"한 줄","steps":[{"title":"단계 이름","desc":"할 일 한 줄"}]}'),
    "prizes": ("경품·혜택 목록 (경품은 입력값을 코드가 채움)", '{"type":"prizes","nav":"경품","title":"경품 섹션 제목 — 컨셉의 상황 말로","sub":"한 줄"}'),
})
ED_KEY_FIELDS.update({"gift": {"title": "혜택 박스 제목"}, "player": {"title": "강의 미리보기 제목", "lead": "화면 첫 문장"},
                      "showcase": {"title": "쇼케이스 제목", "quote": "쇼케이스 마무리 문장"}, "innov": {"title": "달라진 점 섹션 제목"},
                      "howto": {"title": "참여 방법 제목"}, "prizes": {"title": "경품 섹션 제목"}, "schedule": {"title": "일정 섹션 제목"},
                      "versions": {"title": "버전 비교 제목"}, "product": {"title": "상품 섹션 제목"}, "book_panels": {"title": "교재 구성 제목"},
                      "tracks": {"title": "학습 구성 제목"}})
ED_FIELD_LABELS.update({"chips": "배지 (입력한 사실만)", "tracks": "구성 목록", "panels": "패널 목록", "targets": "추천 대상", "before": "이전 방식",
                        "after": "바뀐 방식", "quote": "맨 아래 한 문장", "row1": "표 첫 줄 이름", "row2": "표 둘째 줄 이름", "memos": "손글씨 메모"})
ED_NEEDS_HELP.update({
    "schedule": "STEP 01 › 일정 · 버전 › 일정 칸에 '1호 | 12월 말 | SEASON 1 | 필수 기출 분석'처럼 한 줄씩 적어주세요.",
    "versions": "STEP 01 › 일정 · 버전 › 버전 칸에 '현장강의ver | 36차시 완성 | 개강 12월 24일 | 완강 3월 15일 | 설명'처럼 적어주세요.",
    "product": "STEP 01 › 구매 · 혜택 › 상품명과 가격을 적어주세요.",
    "prizes": "STEP 01 › 이벤트 정보 › 경품 칸에 '경품명 | 인원 | 설명'처럼 적어주세요.",
    "gift": "STEP 01 › 구매 · 혜택 › 혜택 칸을 채우거나, 자료에 굿즈·사은품 사진을 올려주세요.",
    "howto": "STEP 01 › 이벤트 정보 › 참여 방법을 한 줄에 하나씩 적어주세요.",
    "tracks": "강좌 특징 · 원고에 'DAY 1~4: 독서 1지문, 문학 1지문'처럼 주간 구성을 적어주세요.",
    "innov": "강좌 특징 · 원고에 바뀐 점(개편·신규·업그레이드)을 적어주세요.",
    "book_panels": "STEP 01 › 교재 정보를 적거나 교재 내지 이미지를 올려주세요.",
})

_ed_block_needs_v26 = ed_block_needs

def ed_block_needs() -> dict:
    g = st.session_state.get
    d = _ed_block_needs_v26()
    memo = str(g("ed_memo") or "")
    A = g("st_assets") or []
    has_kind = lambda k: any(isinstance(a, dict) and a.get("kind") == k for a in A)
    d.update({
        "schedule": "" if str(g("ed_schedule") or "").strip() else "일정",
        "versions": "" if str(g("ed_versions") or "").strip() else "강좌 버전",
        "product": "" if (g("ed_pass_name") or g("ed_pass_price")) else "구매 상품명·가격",
        "prizes": "" if str(g("ed_prizes") or "").strip() else "경품",
        "gift": "" if (str(g("ed_benefit") or "").strip() or has_kind("goods")) else "혜택 또는 굿즈 이미지",
        "howto": "" if (str(g("ed_howto") or "").strip() or re.search(r"참여|응모|작성|인증|업로드|댓글", memo)) else "참여 방법",
        "tracks": "" if re.search(r"DAY|요일|주\s*\d|매주|월요일|회차별|1~4|주간", memo, re.I) else "원고에 주간·회차 구성",
        "innov": "" if (re.search(r"개편|새롭게|신규|업그레이드|달라|NEW|리뉴얼|출시|추가|바뀐|변경", memo, re.I)
                        or str(g("st_purpose") or "").startswith("강좌 개편")) else "원고에 달라진 점",
        "book_panels": "" if (str(g("ed_books") or "").strip() or has_kind("book_detail") or g("ed_books_img")) else "교재 정보",
    })
    return d

ST_LIBRARY.update({
    "gift": ("사은품 · 특별 혜택 박스", "gift", "굿즈·사은품 이벤트 박스 (시그널형)"),
    "player": ("강의 미리보기 (플레이어형)", "player", "강사 사진이 들어간 영상 화면 + 추천 대상"),
    "schedule": ("월별 · 회차 일정표", "schedule", "회차·입고일·시즌 막대 — 입력한 일정만"),
    "tracks": ("주간 학습 구성", "tracks", "DAY 1~4 / DAY 5 같은 구성"),
    "versions": ("버전 비교 카드", "versions", "현장강의ver vs 스튜디오ver 같은 선택형 비교"),
    "book_panels": ("교재 구성 패널", "book_panels", "번호별 큰 패널 + 교재 내지 이미지"),
    "innov": ("달라진 점 · 혁신 포인트", "innov", "POINT 박스 + 이전 → 지금"),
    "product": ("강좌 상품 목록", "product", "강좌명·가격·수강 신청 (입력한 가격만)"),
    "showcase": ("자료 쇼케이스", "showcase", "이미지 + 체크 리스트 (매거진·앱 화면·교재 내지)"),
    "howto": ("이벤트 참여 방법", "howto", "참여 STEP 1·2·3"),
    "prizes": ("경품 목록", "prizes", "입력한 경품 카드"),
})
for _k, (_n, _t, _d) in ST_LIBRARY.items():
    ST_TYPE_NAME.setdefault(_t, _n)
ST_ASSET_KINDS.update({
    "book_detail": ("교재 내지 · 상세", "교재 구성 패널 · 자료 쇼케이스 · 교재 소개", False),
    "goods": ("굿즈 · 사은품", "사은품 박스 · 경품 카드", True),
    "screen": ("앱 · 강의 화면", "자료 쇼케이스 · 버전 비교 카드 모니터", False),
})
ST_ASSET_FOR_TYPE.update({"gift": ("goods", "book"), "prizes": ("goods",), "showcase": ("screen", "book_detail", "etc"),
                          "versions": ("lecture", "screen"), "innov": ("lecture", "screen", "etc"), "book_panels": ("book_detail", "book"),
                          "player": ("person",)})

ST_PURPOSES = {
    "신규 강좌 런칭": ("새 강좌 하나를 알리는 페이지 — 시그널형 구성 (대형 로고 히어로 · 사은품 박스 · 점 로드맵 · 플레이어)",
                   ["hero", "gift", "message", "roadmap", "player", "features", "career", "video", "target", "reviews", "product", "cta", "notice"]),
    "신규 커리큘럼": ("연간 커리큘럼을 처음 공개하는 페이지",
                  ["hero", "prologue", "problem", "solution", "roadmap", "curriculum", "schedule", "video", "books", "reviews", "product", "cta", "notice"]),
    "강좌 개편 · 리뉴얼": ("바뀐 점을 강조하는 페이지 — 임팩트형 구성 (브러시 로고 포스터 · 후기 월 · 혁신 포인트 · 버전 비교)",
                     ["hero", "reviews", "message", "innov", "versions", "book_panels", "curriculum", "video", "product", "cta", "notice"]),
    "월간지 · 정기 콘텐츠": ("매달·매주 나오는 콘텐츠 페이지 — 항로형 구성 (컬러 띠 선언 · 라벨 카드 · 시즌 일정표 · DAY 구성)",
                      ["hero", "message", "features", "showcase", "schedule", "tracks", "reviews", "purchase", "faq", "notice"]),
    "교재 및 교재패스 판매": ("교재·교재패스 판매 페이지",
                       ["hero", "message", "books", "book_panels", "features", "showcase", "target", "reviews", "purchase", "benefit", "faq", "cta", "notice"]),
    "이벤트 및 프로모션": ("기간 한정 이벤트 — 시기·상황에 맞는 컨셉을 찾아 문구까지 맞춤",
                     ["hero", "gift", "message", "howto", "prizes", "benefit", "purchase", "faq", "cta", "notice"]),
    "강사 브랜딩": ("강사의 철학과 신뢰를 보여주는 페이지",
               ["hero", "prologue", "philosophy", "career", "stats", "player", "lineup", "video", "reviews", "letter", "cta", "notice"]),
    "자유 기획": ("필요한 섹션만 골라 만드는 페이지", ["hero", "message", "features", "cta", "notice"]),
}
ST_PURPOSE_HERO.update({"신규 강좌 런칭": "kv_signal", "강좌 개편 · 리뉴얼": "kv_poster", "월간지 · 정기 콘텐츠": "kv_type", "이벤트 및 프로모션": "kv_poster"})
ST_PURPOSE_NEED.update({"강좌 개편 · 리뉴얼": ["hero", "innov", "cta"], "월간지 · 정기 콘텐츠": ["hero", "showcase"],
                        "신규 강좌 런칭": ["hero", "player", "cta"], "이벤트 및 프로모션": ["hero", "cta"]})
ST_THEME_BY_PURPOSE.update({"강좌 개편 · 리뉴얼": "mm_ember", "월간지 · 정기 콘텐츠": "mm_midnight"})
ST_PURPOSE_PRESET = {"신규 강좌 런칭": "signal", "신규 커리큘럼": "voyage", "강좌 개편 · 리뉴얼": "impact", "월간지 · 정기 콘텐츠": "voyage",
                     "교재 및 교재패스 판매": "classic", "이벤트 및 프로모션": "festa", "강사 브랜딩": "classic", "자유 기획": "fresh"}
ST_PURPOSE_OLD = {"신규 강좌 런칭": "신규 강좌 런칭"}   # 예전 프로젝트의 목적 이름은 그대로 호환

_ST_PH_WORDS2 = _ST_PH_WORDS + "|구간|대상|방식|바뀐|혜택|구성|화면|쇼케이스|이름"
ST_PH_RE = re.compile(r"\[(?!\[)[^\]\[]{0,30}(?:" + _ST_PH_WORDS2 + r")[^\]\[]{0,30}\](?!\])|○○|OOO|TBD|lorem|\(예시\)", re.I)

_st_block_template_v26 = st_block_template

def st_block_template(lib: str) -> dict:
    name, t, _ = ST_LIBRARY[lib]
    if t not in V27_TYPES:
        b = _st_block_template_v26(lib)
        if t == "hero":
            b.setdefault("chips", [])
        return b
    P = lambda s: f"[{s}]"
    b = {"type": t, "_lib": lib, "_draft": True, "nav": name.split(" ·")[0].split(" (")[0]}
    if t == "schedule":
        b.update(label="Schedule", title="시기에 맞춰 이어지는 학습", sub="")
    elif t == "tracks":
        b.update(title=P("학습 구성 제목"), sub="", tracks=[{"tag": P("구간 라벨"), "title": P("구간 이름"), "items": [P("구성 항목")]}])
    elif t == "versions":
        b.update(pill="", title="학습 스타일에 맞게 고르세요", sub="")
    elif t == "gift":
        b.update(label="Special Merit", title=P("혜택 제목 앞 구절") + " / " + P("혜택 제목 뒤 구절"), sub="")
    elif t == "player":
        b.update(label="Preview", title=P("강의 미리보기 제목"), sub="", lead=P("화면 첫 문장"), chips=[],
                 points=[P(f"화면 문장 {k}") for k in (1, 2, 3)], targets=[P(f"추천 대상 {k}") for k in (1, 2, 3, 4)])
    elif t == "book_panels":
        panels = []
        for k, x_ in enumerate(_st_lines("ed_books")[:4]):
            nm, rest = (re.split(r"[:：]", x_, 1) + [""])[:2]
            panels.append({"no": f"{k + 1:02d}", "title": nm.strip(), "desc": P("구성 설명"),
                           "items": [t_.strip() for t_ in re.split(r"[,，]", rest) if t_.strip()][:4]})
        b.update(label="Textbook", title=P("교재 구성 제목"), sub="",
                 panels=panels or [{"no": "01", "title": P("교재 구성 이름"), "desc": P("구성 설명"), "items": []}])
    elif t == "innov":
        b.update(label="Innovation", title=P("달라진 점 섹션 제목"), sub="",
                 points=[{"pill": f"POINT {k}. " + P("바뀐 점"), "title": P("강조 한 줄"), "badge": "NEW" if k == 1 else "",
                          "before": P("이전 방식"), "after": P("바뀐 방식")} for k in (1, 2)])
    elif t == "product":
        b.update(title="수강 신청")
    elif t == "showcase":
        b.update(label="Showcase", title=P("쇼케이스 제목"), items=[{"title": P(f"항목 {k}"), "desc": P("설명")} for k in (1, 2, 3)], quote=P("맨 아래 강조 문장"))
    elif t == "howto":
        b.update(label="How to", title="참여 방법", sub="", steps=[])
    elif t == "prizes":
        b.update(label="Gift", title="경품 안내", sub="")
    return b

ST_AUTO_ADD = {   # 목적별로 '자료가 있으면 더하는' 섹션 (이벤트 페이지에 강사 이력·일정표가 끼지 않게)
    "_": {"career", "stats", "video", "schedule", "versions", "reviews", "purchase", "benefit", "faq"},
    "이벤트 및 프로모션": {"video", "purchase", "faq"},
    "월간지 · 정기 콘텐츠": {"stats", "video", "reviews", "purchase", "benefit", "faq"},
    "교재 및 교재패스 판매": {"career", "stats", "video", "reviews", "purchase", "benefit", "faq"},
    "강사 브랜딩": {"career", "stats", "video", "reviews", "faq"},
    "신규 강좌 런칭": {"career", "stats", "video", "reviews", "purchase", "faq", "versions"},
    "강좌 개편 · 리뉴얼": {"career", "video", "schedule", "versions", "reviews", "purchase", "faq"},
}

def st_auto_sections(purpose: str):
    """목적 추천 구성 → 자료가 없는 섹션은 빼고, 자료가 있는 섹션은 더한다. (섹션 키 목록, 뺀 섹션 이름 목록)"""
    S = st.session_state
    g = lambda k: str(S.get(k) or "").strip()
    courses = [t for t in g("ed_courses").splitlines() if t.strip()]
    needs = ed_block_needs()
    has = {
        "reviews": bool(g("ed_reviews")), "stats": bool(g("ed_stats")), "career": bool(g("ed_career")),
        "faq": "|" in g("ed_faq"), "video": bool(re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", g("ed_video"))),
        "purchase": bool(g("ed_pass_name") or g("ed_pass_price")), "benefit": bool(g("ed_benefit")),
        "books": bool(g("ed_books") or S.get("ed_books_img")), "book_detail": bool(g("ed_books")),
        "curriculum": bool(courses), "lineup": len(courses) >= 3, "letter": False,
    }
    for k in ("schedule", "versions", "product", "prizes", "gift", "howto", "tracks", "innov", "book_panels"):
        has[k] = not needs.get(k)
    plist = ST_PURPOSES.get(purpose, ST_PURPOSES["자유 기획"])[1]
    libs, skipped = [], []
    for k in plist:
        if k in has and not has[k]:
            if k == "curriculum" and "roadmap" not in plist:
                libs.append("roadmap")
            if k not in ("gift", "howto", "tracks", "innov"):
                skipped.append(ST_LIBRARY[k][0])
            continue
        libs.append(k)
    allow = ST_AUTO_ADD.get(purpose, ST_AUTO_ADD["_"])
    def ins(k, before):
        if k in libs or not has.get(k) or k not in allow:
            return
        pos = next((libs.index(b) for b in before if b in libs), len(libs))
        libs.insert(pos, k)
    ins("career", ["features", "solution", "roadmap", "player", "video", "target", "reviews", "product", "purchase", "cta"])
    ins("stats", ["video", "target", "reviews", "product", "purchase", "cta"])
    ins("video", ["target", "books", "reviews", "product", "purchase", "cta"])
    ins("schedule", ["video", "books", "reviews", "product", "purchase", "cta"])
    ins("versions", ["book_panels", "curriculum", "video", "product", "purchase", "cta"])
    ins("reviews", ["product", "purchase", "benefit", "faq", "cta"])
    if not has.get("product") or "product" not in libs:
        ins("purchase", ["benefit", "faq", "cta"])
    ins("benefit", ["faq", "cta"])
    ins("faq", ["cta"])
    if "product" in libs and "purchase" in libs:
        libs.remove("purchase")
    if "gift" in libs and "benefit" in libs:
        libs.remove("benefit")
    for need in ("hero", "cta", "notice"):
        if need not in libs:
            libs.insert(0, need) if need == "hero" else libs.append(need)
    if libs.index("notice") < libs.index("cta"):
        libs.remove("notice"); libs.append("notice")
    return libs, skipped

def v27_fix_k(blocks: list) -> list:
    """컨셉 컬러 풀배경 섹션(사은품 박스·컬러 띠·후기 월)이 연달아 붙지 않게"""
    prev = ""
    for b in blocks:
        if b.get("hidden") or b.get("type") == "marquee":
            continue
        t = mm_block_tone(b)
        if t == "k" and prev == "k" and not b.get("_lay_manual") and b.get("type") in MM_LAYOUTS:
            alt = next((k for k, _, s_ in MM_LAYOUTS[b["type"]] if (b["type"], k) not in MM_TONE_LAY or MM_TONE_LAY[(b["type"], k)] != "k"), None)
            if alt and alt not in ("keyband", "wall"):
                b["mm_layout"] = alt
                t = mm_block_tone(b)
        prev = t
    return blocks

_mm_assign_layouts_v26 = mm_assign_layouts

def mm_assign_layouts(blocks: list, seed: int = None, keep_manual: bool = True, only_missing: bool = False) -> list:
    return v27_fix_k(_mm_assign_layouts_v26(blocks, seed, keep_manual, only_missing))

def sk_apply_prefer(blocks: list, sk) -> list:
    """컨셉 스킨이 좋아하는 레이아웃을 우선 적용 (직접 고른 레이아웃·바로 앞과 같은 모양은 건드리지 않음)"""
    pref = (sk or {}).get("prefer") or {}
    prev, prev_t = "hero", ""
    for b in blocks:
        if b.get("hidden"):
            continue
        t = b.get("type")
        want = pref.get(t)
        if (want and not b.get("_lay_manual") and want in MM_LAYOUT_NAME.get(t, {}) and MM_LAYOUT_SHAPE[t][want] != prev
                and not (MM_TONE_LAY.get((t, want)) == "k" and prev_t == "k")):
            b["mm_layout"] = want
        prev = MM_LAYOUT_SHAPE.get(t, {}).get(b.get("mm_layout"), t)
        prev_t = mm_block_tone(b)
    return v27_fix_k(mm_balance_tones(blocks))

def st_hero_pick(x: dict, sk=None) -> str:
    reco = st_hero_reco(x)
    if (x.get("imgs") or {}).get("hero_bg"):
        return "kv_image"
    want = (sk or {}).get("hero") or ST_PURPOSE_HERO.get(st.session_state.get("st_purpose"), "")
    if str(st.session_state.get("st_purpose") or "").startswith("교재") and x.get("books"):
        return "kv_book"
    ph = str(x.get("photo") or "")
    if want == "kv_signal" and ph and not ph.startswith("data:image/png"):
        return reco[0]                     # 배경 있는 사진은 로고 뒤에 세우지 않음
    if want == "kv_book" and not x.get("books"):
        return reco[0]
    if want in ("kv_signal", "kv_poster", "kv_type") or (want and st_hero_usable(want, x)):
        return want
    return reco[0]

_st_hero_svg_v26 = st_hero_svg

def st_hero_svg(v: str, tk: dict) -> str:
    if v not in ("kv_signal", "kv_poster"):
        return _st_hero_svg_v26(v, tk)
    k1, k3, acc, hl = tk["k1"], tk["k3"], tk["acc"], tk["hl"]
    if v == "kv_signal":
        body = (f'<defs><linearGradient id="gsg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{k1}"/><stop offset="1" stop-color="{k3}"/></linearGradient>'
                f'<linearGradient id="gsl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="{acc}" stop-opacity=".5"/></linearGradient></defs>'
                f'<rect width="200" height="120" rx="10" fill="url(#gsg)"/><path d="M0 0 L70 0 L30 120 L0 120Z" fill="{acc}" opacity=".18"/>'
                + "".join(f'<rect x="{38 + j * 22}" y="14" width="16" height="70" rx="2" fill="url(#gsl)"/>' for j in range(6))
                + f'<rect x="70" y="40" width="60" height="5" rx="2" fill="#fff" opacity=".9"/><circle cx="100" cy="66" r="11" fill="#d9c3b0"/>'
                f'<rect x="80" y="77" width="40" height="43" rx="16" fill="#2b2f3a"/><rect x="64" y="104" width="72" height="5" rx="2" fill="#fff"/>'
                f'<rect x="10" y="16" width="26" height="8" rx="4" fill="{acc}"/><rect x="10" y="28" width="26" height="8" rx="4" fill="none" stroke="#fff" stroke-width=".8"/>'
                f'<circle cx="170" cy="50" r="10" fill="{acc}"/><path d="M167 45 L167 55 L175 50Z" fill="#fff"/>')
    else:
        body = (f'<rect width="200" height="120" rx="10" fill="#fff"/><text x="12" y="34" font-size="30" fill="#ccc" font-family="Georgia">“</text>'
                f'<rect x="14" y="40" width="70" height="8" rx="2" fill="#222"/><rect x="14" y="54" width="58" height="8" rx="2" fill="{acc}"/>'
                f'<rect x="14" y="74" width="50" height="4" rx="2" fill="#999"/><rect x="108" y="14" width="76" height="12" rx="2" fill="#222"/>'
                f'<g transform="skewX(-10)"><rect x="128" y="34" width="58" height="22" rx="3" fill="{acc}"/><rect x="134" y="62" width="40" height="22" rx="3" fill="{acc}"/></g>'
                f'<circle cx="176" cy="94" r="14" fill="#222" stroke="{acc}" stroke-width="2"/>')
    return f'<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;border-radius:10px">{body}</svg>'

# ── E. 컨셉 자동 발굴 — 강좌·이벤트 성격 + 지금 시기(월) + 상황 → 컨셉 3개 (AI가 없으면 규칙으로) ──
ST_SEASON_CONCEPTS = {   # 월 → [(이름, 상황, 프리셋, 컨셉 컬러, 영문)]
    12: [("윈터 스타트", "수능이 끝나고 예비 고3의 1년이 시작되는 12월, 남보다 먼저 출발선에 서는 순간", "winter", "#5B8CFF", "WINTER START"),
         ("연말 선물", "한 해를 마무리하는 12월, 나에게 주는 선물 같은 시작", "festa", "#E5484D", "HOLIDAY"),
         ("첫 신호", "예비 고3 겨울, 수능 공부의 첫 신호를 받는 순간", "signal", "#5AA9FF", "FIRST SIGNAL")],
    1: [("새해 첫 루틴", "새해 첫 달, 매일 반복할 공부 루틴을 정하는 시기", "fresh", "#12A594", "NEW ROUTINE"),
        ("윈터 스쿨", "겨울방학, 한 과목을 깊게 끝내는 집중 레이스", "winter", "#4C7DFF", "WINTER SCHOOL")],
    2: [("개학 전 마지막 점검", "새 학년 개학을 앞두고 빈 곳을 메우는 2월", "signal", "#5AA9FF", "LAST CHECK"),
        ("봄을 앞둔 준비", "봄이 오기 전, 기본기를 다시 다지는 시기", "fresh", "#22B07D", "PRE-SPRING")],
    3: [("새 학기 첫 단추", "새 학기의 첫 단추를 제대로 끼우는 3월", "fresh", "#12A594", "FIRST STEP"),
        ("3월 모의고사 출발선", "첫 모의고사를 앞두고 실력의 출발선을 확인하는 시기", "impact", "#FF5A1F", "START LINE")],
    4: [("봄의 리듬", "학교 시험과 수능 공부의 리듬을 맞추는 4월", "fresh", "#F06595", "SPRING"),
        ("중간 점검", "봄 학기 한가운데, 지금까지의 공부를 점검하는 시기", "signal", "#5AA9FF", "CHECK POINT")],
    5: [("고마운 사람에게", "가정의 달 5월, 응원해 준 사람에게 결과로 답하는 시기", "warm", "#E8763A", "THANKS"),
        ("반환점 앞에서", "6월 모평을 앞둔 반환점, 다시 속도를 내는 시기", "impact", "#FF5A1F", "HALF WAY")],
    6: [("6월 모평의 신호", "평가원 6월 모의평가가 보내는 신호를 읽는 시기", "signal", "#5AA9FF", "JUNE SIGNAL"),
        ("여름 앞 정비", "여름방학 전에 계획을 다시 세우는 시기", "fresh", "#12A594", "TUNE UP")],
    7: [("서머 스퍼트", "여름방학, 성적이 갈리는 가장 긴 레이스", "impact", "#FF7A00", "SUMMER SPURT"),
        ("한여름의 루틴", "더운 여름에도 흔들리지 않는 하루 루틴", "fresh", "#0EA5E9", "SUMMER ROUTINE")],
    8: [("다음 스테이지", "여름의 끝, 9월 모평으로 넘어가는 다음 단계", "voyage", "#8C5CF0", "NEXT STAGE"),
        ("마지막 방학", "수능 전 마지막 방학을 끝까지 쓰는 시기", "impact", "#FF5A1F", "LAST VACATION")],
    9: [("9월의 신호", "9월 모평 이후, 남은 시간을 다시 설계하는 시기", "signal", "#5AA9FF", "SEPTEMBER"),
        ("가을의 집중", "선선한 가을, 실전 감각을 끌어올리는 시기", "classic", "#C8A45C", "FOCUS")],
    10: [("파이널 카운트다운", "수능까지 남은 날을 거꾸로 세는 시기", "impact", "#FF3B30", "FINAL"),
         ("마지막 정리", "수능 전 마지막 한 권으로 정리하는 시기", "classic", "#C8A45C", "LAST PAGE")],
    11: [("수능 응원", "수험생 모두를 응원하는 11월", "warm", "#E8763A", "CHEER UP"),
         ("새로운 출발", "수능 직후, 다음 학년의 첫 페이지를 여는 시기", "winter", "#5B8CFF", "NEW START")],
}
ST_EVENT_KINDS = [   # (찾는 말, 컨셉 이름, 상황, 프리셋, 컨셉 컬러, 영문, 버튼 말)
    (r"후기|리뷰", "후기 한 줄의 선물", "공부한 시간을 한 줄 후기로 남기면, 그 기록이 선물로 돌아오는 장면", "warm", "#E8763A", "REVIEW GIFT", "후기 남기러 가기"),
    (r"사은품|굿즈|키링|달력|캘린더|선물|증정", "언박싱 데이", "교재를 펼치는 날, 선물 상자도 함께 여는 장면", "festa", "#FF3D7F", "UNBOXING", "선물 받으러 가기"),
    (r"할인|특가|쿠폰|\d+\s*%", "타임 세일", "정해진 기간에만 열리는 가장 좋은 조건, 시계가 멈추기 전의 장면", "impact", "#FF3B30", "TIME SALE", "혜택 받고 시작하기"),
    (r"출석|챌린지|미션|인증|도장", "도장 깨기 챌린지", "매일 하나씩 미션을 깨며 루틴을 쌓아 가는 장면", "fresh", "#12A594", "CHALLENGE", "챌린지 참여하기"),
    (r"추천|친구|함께|같이", "같이 가자", "친구와 함께 시작하면 더 멀리 가는 장면", "festa", "#7C5CFF", "WITH YOU", "친구와 함께 참여하기"),
    (r"설명회|라이브|LIVE|특강", "라이브 초대장", "강사가 직접 전하는 이야기에 초대받는 장면", "signal", "#5AA9FF", "LIVE", "초대장 받기"),
    (r"오픈|런칭|출시|기념", "오픈 기념", "새로운 시작을 함께 축하하는 장면", "impact", "#FF5A1F", "GRAND OPEN", "오픈 혜택 보기"),
]
SK_MEMOS = {"signal": ["출발!", "여기서부터", "놓치지 마세요"], "impact": ["바로 이것", "달라졌다!", "주목!"], "voyage": ["이번 달은?", "다음 항로", "체크!"],
            "classic": ["한 번 더", "기억하세요", "핵심"], "fresh": ["오늘부터 1일", "체크!", "쉽게 시작"], "festa": ["선착순!", "놓치면 아쉬워요", "선물 도착!"],
            "winter": ["올겨울 필수", "따뜻하게 시작", "지금부터"], "warm": ["고마워요", "진심으로", "함께해요"]}

def _st_concept(name, situation, preset, key, en, src, cta="", why=""):
    S = st.session_state
    inst = str(S.get("ed_inst") or "").strip()
    preset = preset if preset in SK_PRESETS else "signal"
    return {"name": name, "en": en, "situation": situation, "preset": preset, "key": key if _sk_valid(key) else SK_PRESETS[preset]["key"],
            "src": src, "why": why, "pill": (f"{inst}의 {name}" if inst and len(name) <= 8 else name),
            "memos": list(SK_MEMOS.get(preset, [])), "cta": cta, "kicker": "", "slogan": "", "tone": ""}

def st_concept_rules(n: int = 3) -> list:
    S = st.session_state
    pur = str(S.get("st_purpose") or "")
    label = str(S.get("ed_label") or "").strip()
    text = " ".join(str(S.get(k) or "") for k in ("ed_memo", "ed_benefit", "ed_intent", "ed_concept", "ed_label", "ed_prizes", "ed_howto", "ed_pass_name"))
    month = _dt.datetime.now(KST).month
    ev, season, course = [], [], []
    if pur.startswith("이벤트"):
        for rx, nm, sit, pre, key, en, cta in ST_EVENT_KINDS:
            if re.search(rx, text, re.I):
                ev.append(_st_concept(nm, sit, pre, key, en, "event", cta, "이벤트 내용에서 찾은 상황"))
    for nm, sit, pre, key, en in ST_SEASON_CONCEPTS.get(month, []):
        season.append(_st_concept(nm, sit, pre, key, en, "season", "", f"지금 시기({month}월)에 맞춘 상황"))
    base = ST_PURPOSE_PRESET.get(pur, "signal")
    concept_word = str(S.get("ed_concept") or "").strip()
    course.append(_st_concept(f"{concept_word or label} 시그니처" if (concept_word or label) else "시그니처",
                              f"{label or '이 강좌'}만의 첫인상을 가장 크게 보여주는 장면", base, SK_PRESETS[base]["key"],
                              (concept_word or label or "SIGNATURE").upper()[:18], "course", "", "강좌 성격과 페이지 목적에 맞춘 기본 컨셉"))
    order = (ev[:2] + season[:1] + course + season[1:]) if pur.startswith("이벤트") else (course + season)
    out, seen = [], set()
    for c in order:
        if c["name"] not in seen:
            seen.add(c["name"]); out.append(c)
    return out[:n]

ST_CONCEPT_PROMPT = """당신은 대성마이맥 컨텐츠기획실의 크리에이티브 디렉터입니다. 아래 강좌·이벤트 정보와 '지금 시기'를 보고, PR 페이지 컨셉 3개를 제안하세요.

[오늘] {today} ({month}월) — {season}
[페이지 목적] {purpose}
{inputs}

[컨셉을 찾는 방법]
- 3개는 서로 다른 방향: ① 강좌·강사·교재 이름과 원고에서 나온 컨셉 ② 지금 시기·시험 일정·계절의 상황 ③ 학생이 그 순간 느끼는 감정·장면
- 이벤트라면: 이벤트 내용(후기·사은품·할인·출석 등)과 지금 시기를 엮어 '상황'을 만든다. 예) 12월 + 교재 구매 사은품 → '연말 선물 상자를 여는 순간'
- 컨셉마다 그 상황에 어울리는 히어로 윗줄·슬로건·버튼 말·손글씨 메모를 함께 쓴다. 버튼 말은 상황의 동사로 (예: 선물 받으러 가기)
- 사실·숫자·가격·기간·경품은 위 정보에 있는 것만. 강좌명으로 말장난하지 않는다. 영어 가짜 제목을 만들지 않는다.
- preset은 아래에서 고른다:
{presets}

JSON만 반환:
{{"concepts":[{{"name":"컨셉 이름 (한글 4~10자)","en":"로고·라벨용 영문 1~2단어","situation":"이 컨셉이 그리는 상황·장면 한 문장","why":"이 강좌·이벤트에 맞는 이유 한 줄",
"preset":"프리셋 키","key":"#RRGGBB 컨셉 컬러","pill":"섹션 라벨에 쓸 짧은 말 (예: 강주하의 시그널)","kicker":"히어로 윗줄 한 문장","slogan":"앞 구절 / 뒤 구절",
"memos":["손글씨 메모 3개 (각 3~10자)"],"cta":"버튼 문구 (6~12자)","tone":"카피 톤 한 줄"}}]}}"""

def st_concept_find(n: int = 3) -> list:
    """AI로 컨셉 3개 → 실패하거나 키가 없으면 규칙 기반"""
    S = st.session_state
    rules = st_concept_rules(n)
    if not st_has_ai():
        return rules
    now = _dt.datetime.now(KST)
    try:
        season = re.sub(r"\s+", " ", season_prompt_block())[:300]
    except Exception:
        season = ""
    p = ST_CONCEPT_PROMPT.format(today=now.strftime("%Y-%m-%d"), month=now.month, season=season, purpose=S.get("st_purpose"),
                                 inputs=_ed_inputs_text(), presets="\n".join(f"  - {k}: {v['name']} — {v['desc']}" for k, v in SK_PRESETS.items()))
    try:
        res = safe_json(call_ai(p, max_tokens=1800, temperature=.95))
    except Exception:
        return rules
    out = []
    for c in res.get("concepts") or []:
        if not isinstance(c, dict) or not str(c.get("name") or "").strip():
            continue
        pre = c.get("preset") if c.get("preset") in SK_PRESETS else "signal"
        d = _st_concept(strip_hanja(str(c["name"]).strip())[:16], strip_hanja(str(c.get("situation") or ""))[:120], pre,
                        str(c.get("key") or ""), str(c.get("en") or "").strip()[:20], "ai", strip_hanja(str(c.get("cta") or ""))[:16],
                        strip_hanja(str(c.get("why") or ""))[:80])
        for k in ("pill", "kicker", "slogan", "tone"):
            if str(c.get(k) or "").strip():
                d[k] = strip_hanja(str(c[k]).strip())[:60]
        ms = [strip_hanja(str(m)).strip()[:12] for m in (c.get("memos") or []) if str(m).strip()]
        if ms:
            d["memos"] = ms[:3]
        out.append(d)
    return (out + [r for r in rules if r["name"] not in {o["name"] for o in out}])[:n] if out else rules

def st_concept_text(c: dict, purpose: str = "") -> str:
    if not c:
        return ""
    ev = str(purpose or "").startswith("이벤트")
    rows = ["[이번 페이지 컨셉 — 모든 섹션 문구를 이 컨셉과 상황에 맞춘다]",
            f"- 컨셉: {c.get('name')} ({c.get('en', '')}) / 상황: {c.get('situation', '')}" + (f" / 톤: {c['tone']}" if c.get("tone") else ""),
            (f"- 히어로 윗줄 방향: {c['kicker']}" if c.get("kicker") else "") + (f" / 슬로건 방향: {c['slogan']}" if c.get("slogan") else ""),
            "- 섹션 제목·마무리·버튼 근처 문구는 이 상황(장면)의 말로 쓴다. 단, 사실·숫자·기간·경품·가격은 [강좌 정보]에 있는 것만.",
            f"- kit.pill 은 '{c.get('pill', '')}', kit.memos 는 컨셉에 맞는 손글씨 메모 3개 (각 3~10자)."]
    if ev:
        rows.append("- 이벤트: 참여 방법·경품·기간 안내를 이 상황의 말로 바꿔 말한다 (예: 선물 상자를 여는 장면이면 '상자 열기 전에 확인하세요'). "
                    + (f"버튼 말은 '{c['cta']}' 방향." if c.get("cta") else ""))
    return "\n".join(r for r in rows if r)

def st_apply_concept(plan: dict, c: dict, keep_skin: bool = False) -> dict:
    plan["concept"] = c
    if not keep_skin or not (plan.get("skin") or {}).get("on"):
        plan["skin"] = sk_from_preset(c.get("preset"), c.get("key"))
    kit = plan.setdefault("kit", {})
    if c.get("pill"):
        kit["pill"] = c["pill"]
    if c.get("memos"):
        kit["memos"] = list(c["memos"])
    if c.get("en") and not kit.get("concept_en"):
        kit["concept_en"] = c["en"]
    return plan

# ── st_ai_fill: 컨셉 키트에 pill · memos 추가, 새 섹션 지시 ──
def st_ai_fill(plan: dict, only_draft: bool = True) -> dict:
    """현재 섹션 구성 그대로 AI가 문구를 채움 (잠근 문구·사용자가 고른 히어로/테마/이미지는 유지)"""
    S = st.session_state
    needs = ed_block_needs()
    _ed_pick_techniques()
    targets = []
    for b in plan["blocks"]:
        t = b.get("type")
        if t in ED_AUTO_BLOCKS or t not in ED_BLOCK_SPECS or needs.get(t) or t in ("faq",):
            continue
        if only_draft and not (b.get("_draft") or _ed_is_empty(b)):
            continue
        if t not in targets:
            targets.append(t)
    if not targets:
        return plan
    n1 = 4 if _groq_free() else 7
    chunks = [targets[k:k + n1] for k in range(0, len(targets), n1)]
    cat = lambda ts: "\n".join(f"- {t}: {ED_BLOCK_SPECS[t][0]}\n  {ED_BLOCK_SPECS[t][1]}" for t in ts if t in ED_BLOCK_SPECS)
    rules = ("[작성 규칙]\n- 각 섹션은 서로 다른 역할. 같은 문장·표현을 반복하지 않는다.\n"
             "- 섹션 제목은 실제 대성마이맥 페이지처럼 자연스러운 문장으로(핵심어 하나만 [[ ]]), 설명은 평이하게.\n"
             f"- 페이지 목적: {S.get('st_purpose')} — 이 목적에 맞게 쓴다.\n"
             "- 이력·수치·후기·가격·날짜·기간·경품은 [강좌 정보]에 있는 것만. 없으면 쓰지 않는다.\n"
             "- chips·badge 같은 짧은 배지도 [강좌 정보]에 있는 사실만. 없으면 빈 목록/빈칸.\n")
    S["_last_ctx"] = _ed_inputs_text()
    kit = plan.get("kit") or {}
    got = {}
    kit_json = ('"kit":{"concept_en":"컨셉 영단어","verb":"컨셉 동사","motif":"시각 모티프","keywords":["「키워드」1","2","3"],"antithesis":"대구 한 줄",'
                '"pill":"섹션 라벨에 쓸 짧은 말 (예: 강주하의 시그널)","memos":["손글씨 메모 3개 (각 3~10자)"]},')
    for n, g in enumerate(chunks):
        done = [{k: b.get(k) for k in ("type", "title", "title_ko", "kicker", "line", "closing") if b.get(k)} for b in got.values()]
        want_kit = n == 0 and not kit.get("verb")
        p = (f"{ed_brief()}\n\n" + (f"[이 페이지의 컨셉 키트]\n{json.dumps(kit, ensure_ascii=False)}\n" if kit.get("verb") else "")
             + (f"[이미 쓴 섹션 — 겹치지 않게]\n{json.dumps(done, ensure_ascii=False)}\n" if done else "")
             + f"\n[작성할 블록 — 아래 type을 이 순서대로 하나씩, 빠짐없이]\n{cat(g)}\n\n{rules}"
             + (ST_THEME_PROMPT if n == 0 and plan.get("_want_theme") else "")
             + '\nJSON 하나만 반환:\n{' + ('"theme":"테마 키",' if n == 0 and plan.get("_want_theme") else "")
             + (kit_json if want_kit else "") + '"blocks":[' + ", ".join(g) + ']}')
        try:
            res = safe_json(call_ai(p, max_tokens=6500, temperature=0.85))
        except Exception:
            if n == 0:
                raise
            continue
        if res.get("kit") and want_kit:
            nk = dict(res["kit"])
            for k in ("pill", "memos"):           # 컨셉에서 정한 라벨·메모가 있으면 유지
                if kit.get(k) and not nk.get(k):
                    nk[k] = kit[k]
            kit = {**kit, **{k: v for k, v in nk.items() if v}}
        if res.get("theme") in MM_THEMES:
            plan["_ai_theme"] = res["theme"]
        for nb in res.get("blocks") or []:
            if isinstance(nb, dict) and nb.get("type") in targets:
                got.setdefault(nb["type"], nb)
    plan["kit"] = kit
    for i, b in enumerate(plan["blocks"]):
        nb = got.get(b.get("type"))
        if not nb or (only_draft and not (b.get("_draft") or _ed_is_empty(b))):
            continue
        merged = dict(nb)
        merged["type"] = b["type"]
        for k in ("_lib", "_img", "_style", "_kw", "_locks", "hidden", "nav", "layout", "mm_layout", "_lay_manual", "text_pos", "focus", "with_photo"):
            if k in b:
                merged[k] = b[k]
        if b["type"] == "hero":
            merged["variant"] = b.get("variant")
            merged["wordmark"] = S.ed_label
        for k in b.get("_locks") or []:
            if k in b:
                merged[k] = b[k]
        plan["blocks"][i] = merged
    for n_, b in enumerate(plan["blocks"]):
        b["_oid"] = n_
    plan = _ed_cleanup(plan)
    plan = ed_polish(plan)
    plan = _ed_fix_subject(plan)
    plan["blocks"].sort(key=lambda b: b.get("_oid", 999))
    locked = {i: {k: b.get(k) for k in (b.get("_locks") or [])} for i, b in enumerate(plan["blocks"])}
    plan = ed_copy_workshop(plan)
    plan["blocks"] = proofread_copy(plan["blocks"], S.get("ed_label", ""))
    plan = _ed_cleanup(plan)
    plan["blocks"].sort(key=lambda b: b.get("_oid", 999))
    for i, kv in locked.items():
        if i < len(plan["blocks"]):
            plan["blocks"][i].update(kv)
    for b in plan["blocks"]:
        b.pop("_oid", None)
    _ed_remember_copy(plan)
    return plan

def _st_rule_copy(plan: dict):
    """AI 없이 만들 때 — 컨셉에서 나온 문구로 히어로·마지막 선언의 빈칸을 덜 비게"""
    c = plan.get("concept") or {}
    S = st.session_state
    for b in plan["blocks"]:
        if b.get("type") == "hero" and b.get("_draft"):
            if c.get("situation") and not b.get("kicker"):
                b["kicker"] = c["situation"] if len(c["situation"]) <= 40 else ""
            if c.get("slogan"):
                b["slogan"] = c["slogan"]
        if b.get("type") == "closing" and c.get("cta") and _st_is_placeholder(b.get("title")):
            b["title"] = c["cta"]

def st_build_full(progress=None, concept: dict = None) -> dict:
    """'한 번에 만들기' — 목적 분석 → 섹션 선정 → 컨셉 발굴 → 컨셉 스킨 → 히어로 → 레이아웃 → 문구 → 다듬기"""
    S = st.session_state
    say = progress or (lambda t: None)
    say("목적을 분석하고 섹션을 고르는 중")
    libs, skipped = st_auto_sections(S.st_purpose)
    old_plan = S.get("ed_plan") or {}
    old = {b.get("_lib"): b for b in (old_plan.get("blocks") or []) if b.get("_lib")}
    plan = {"kit": {"concept_en": S.get("ed_concept", ""), "keywords": []}, "fx": True, "studio": True, "_purpose": S.st_purpose,
            "blocks": [st_block_template(k) for k in libs], "_want_theme": False}
    plan["theme"] = plan["pack"] = ST_THEME_BY_PURPOSE.get(S.st_purpose, "mm_ocean")
    if concept is None:
        say("지금 시기와 강좌·이벤트 성격에 맞는 컨셉을 찾는 중")
        cands = st_concept_find(3)
        prev = (old_plan.get("concept") or {}).get("name")
        concept = next((c for c in cands if c["name"] != prev), cands[0]) if cands else _st_concept("시그니처", "", "signal", "", "", "course")
        plan["_concepts"] = cands
    else:
        plan["_concepts"] = old_plan.get("_concepts") or [concept]
        if concept["name"] not in [c["name"] for c in plan["_concepts"]]:
            plan["_concepts"] = [concept] + plan["_concepts"][:2]
    st_apply_concept(plan, concept)
    sk = sk_norm(plan.get("skin"))
    say(f"컨셉 '{concept.get('name')}' — 히어로와 섹션 레이아웃을 고르는 중")
    x = _ed_ctx()
    hb = plan["blocks"][0]
    hb["variant"] = st_hero_pick(x, sk)
    plan["_hero_manual"] = False
    mm_assign_layouts(plan["blocks"], seed=random.randint(0, 99999))
    sk_apply_prefer(plan["blocks"], sk)
    for b in plan["blocks"]:
        ob = old.get(b.get("_lib"))
        if ob and ob.get("_locks"):
            b["_locks"] = list(ob["_locks"])
            for k in ob["_locks"]:
                if k in ob:
                    b[k] = ob[k]
    if st_has_ai():
        say("컨셉에 맞춰 섹션 문구를 쓰는 중 (1~2분)")
        S["_st_concept_txt"] = st_concept_text(concept, S.st_purpose)
        try:
            plan = st_ai_fill(plan, only_draft=False)
        finally:
            S["_st_concept_txt"] = ""
    else:
        _st_rule_copy(plan)
    plan.pop("_want_theme", None)
    for b in plan["blocks"]:
        if b.get("type") in ("faq", "reviews", "credentials", "stats", "notice", "marquee", "schedule", "versions", "product", "prizes"):
            b.pop("_draft", None)
    say("레이아웃 반복과 가독성을 점검하는 중")
    mm_assign_layouts(plan["blocks"], only_missing=True)
    sk_apply_prefer(plan["blocks"], sk)
    plan["_skipped"] = skipped
    plan["_built_at"] = _st_now()
    plan["_asset_sig"] = "".join("1" if c else "0" for c in ((x.get("imgs") or {}).get("hero_bg"), x.get("photo"), x.get("books")))
    return plan

def st_rebuild_with_concept(plan: dict, c: dict, progress=None) -> dict:
    """같은 강좌 정보로 컨셉만 바꿔 다시 만들기 (잠근 문구는 유지)"""
    return st_build_full(progress, concept=c)

# ── F. 딸깍 SB — 표지(컨셉·구성표·자료 체크) + 섹션마다 오른쪽 기획 메모(레이아웃·의도·디자인·문구·자료·확인) ──
SB_IMG_NEEDS = {   # type → [(자료 종류, 설명, 필수 여부)]
    "player": [("person", "강사 누끼 — 화면 가운데", False)],
    "versions": [("lecture", "버전별 수업 장면 (없으면 모니터에 강사 사진)", False)],
    "gift": [("goods", "굿즈·사은품 사진 (배경 없는 PNG 권장)", False)],
    "prizes": [("goods", "경품 사진 (경품 순서대로)", False)],
    "book_panels": [("book_detail", "교재 내지 이미지 (패널 순서대로)", False)],
    "showcase": [("screen", "앱·강의 화면 또는 교재 내지 1~3장", False)],
    "lineup": [("book", "교재 표지", True)],
    "credentials": [("person", "강사 사진", False)],
    "closing": [("person", "강사 누끼", False)],
    "innov": [("lecture", "수업 장면 (없으면 이전 → 지금 카드)", False)],
}
SB_HERO_NEEDS = {"kv_image": [("bg", "완성 KV 이미지", True)], "kv_photo": [("person", "강사 누끼", True)], "kv_split": [("person", "강사 누끼 또는 교재 표지", False)],
                 "kv_book": [("book", "교재 표지 1~3권", True)], "kv_duo": [("person", "강사 누끼", True), ("book", "교재 표지", True)],
                 "kv_stack": [("person", "강사 누끼", False)], "kv_immersive": [("bg", "배경 이미지 또는 강사 사진", True)],
                 "kv_signal": [("person", "강사 누끼 PNG — 로고 뒤 가운데 (없어도 로고만으로 완성)", False)], "kv_poster": [], "kv_logo": [], "kv_type": []}
SB_SKIP_KEYS = {"type", "variant", "layout", "nav", "hidden", "mm_layout", "text_pos", "focus", "with_photo", "wordmark"}

def _sb_strip(t) -> str:
    return re.sub(r"\[\[|\]\]", "", str(t or "")).strip()

def _sb_copy_rows(b: dict) -> list:
    """(칸 이름, 문구) 목록 — 디자이너·퍼블리셔가 그대로 복사해 쓰는 순서"""
    t = b.get("type")
    rows = []
    def lab(k):
        return ED_KEY_FIELDS.get(t, {}).get(k) or ED_FIELD_LABELS.get(k, k)
    pri = ["kicker", "slogan", "en_line", "label", "pill", "pre", "script", "title", "title_ko", "title_en", "line", "lead", "sub", "body", "chips",
           "points", "items", "pairs", "steps", "stages", "checks", "tracks", "panels", "targets", "books", "structure", "closing", "result", "quote", "words"]
    keys = [k for k in b if k not in SB_SKIP_KEYS and not str(k).startswith("_")]
    keys.sort(key=lambda k: pri.index(k) if k in pri else 60)
    for k in keys:
        v = b.get(k)
        if isinstance(v, str) and v.strip():
            rows.append((lab(k), _sb_strip(v)))
        elif isinstance(v, list):
            for j, it in enumerate(v):
                if isinstance(it, str) and it.strip():
                    rows.append((f"{lab(k)} {j + 1}", _sb_strip(it)))
                elif isinstance(it, dict):
                    parts = []
                    for kk, vv in it.items():
                        if isinstance(vv, str) and vv.strip():
                            parts.append(_sb_strip(vv))
                        elif isinstance(vv, list):
                            parts.append(" · ".join(_sb_strip(z) for z in vv if isinstance(z, str) and z.strip()))
                    if parts:
                        rows.append((f"{lab(k)} {j + 1}", " / ".join(p for p in parts if p)))
                elif isinstance(it, (list, tuple)):
                    rows.append((f"{lab(k)} {j + 1}", " : ".join(_sb_strip(z) for z in it)))
    return rows

def _sb_data_rows(b: dict, x: dict) -> list:
    t = b.get("type")
    if t == "reviews":
        return [("입력 후기", f"{len(x.get('reviews') or [])}개 (원문 그대로)")]
    if t == "credentials":
        return [("이력", " / ".join(x.get("career") or []))]
    if t == "stats":
        return [("실적", " / ".join(f"{r[0]}{r[1]} {r[2]}" for r in (x.get("stats") or [])))]
    if t == "faq":
        return [("FAQ", f"{len(x.get('faq') or [])}개 (입력값 그대로)")]
    if t == "schedule":
        return [("일정", " / ".join(" ".join(c for c in r if c) for r in (x.get("schedule") or [])))]
    if t == "versions":
        return [(v.get("name", ""), " · ".join(c for c in (v.get("big"), v.get("open"), v.get("end"), v.get("desc")) if c)) for v in (x.get("versions") or [])]
    if t == "prizes":
        return [(p[0], " · ".join(c for c in p[1:] if c)) for p in (x.get("prizes") or [])]
    if t in ("product", "pass_box"):
        p = x.get("pass") or {}
        return [("상품", p.get("name") or ""), ("가격", " / ".join(c for c in (p.get("orig"), p.get("price"), p.get("disc") and f"{p['disc']} 할인") if c))]
    if t == "gift":
        return [("기간", x.get("period") or "")] + [(r[0] or "혜택", r[1]) for r in (x.get("benefit_rows") or [])]
    if t == "howto" and x.get("howto"):
        return [(f"STEP {k + 1}", " · ".join(c for c in s_ if c)) for k, s_ in enumerate(x["howto"])]
    return []

def _sb_design_note(b: dict, x: dict, sk, n: int) -> list:
    t = b.get("type")
    out = []
    if t == "hero":
        v = b.get("variant")
        out.append(f"히어로: {MM_HERO_LABELS.get(v, v)}")
        if sk:
            out.append(f"로고 서체: {SK_LOGO_FONTS[sk['logo']][0]} · 모티프: {SK_MOTIFS[sk['motif']]}")
        if v == "kv_signal":
            out.append("강좌명 로고를 화면 폭 가득 세로로 길게, 강사 누끼는 로고 아래쪽을 가리며 가운데 · 윗줄 문구는 로고 가운데를 가로지르게")
        if v == "kv_poster":
            out.append("왼쪽 큰 따옴표 + 2줄 문구, 오른쪽 기울어진 컨셉 컬러 로고 · 라벨 박스 · 원형 배지")
        return out
    lay = b.get("mm_layout")
    if lay and t in MM_LAYOUT_NAME:
        out.append(f"레이아웃: {MM_LAYOUT_NAME[t].get(lay, lay)}")
    tone = {"d": "어두운 배경", "l": "흰 배경", "t": "연한 컨셉 톤 배경", "k": "컨셉 컬러 풀배경 · 흰 글자"}.get(mm_block_tone(b), "")
    if tone:
        out.append(f"배경: {tone}")
    if sk:
        if sk.get("ghost") and n % 2 == 1 and b.get("nav") and len(str(b.get("nav"))) <= 7:
            out.append(f"장식: 옆에 세로 고스트 글자 '{b.get('nav')}'")
        if sk.get("head") != "gothic":
            out.append(f"제목 서체: {SK_HEAD_FONTS[sk['head']][0]}")
    extra = {"player": "영상 플레이어 화면 목업 — 가운데 강사, 왼쪽 문장 박스 3개, 오른쪽 추천 대상", "versions": "버전별 컬러 테두리 카드 + 모니터 목업",
             "gift": "컨셉 컬러 박스, 오른쪽 굿즈 사진과 원형 배지", "schedule": "회차·날짜 표 + 시즌 막대", "showcase": "왼쪽 이미지 겹침 + 오른쪽 체크 리스트",
             "innov": "어두운 POINT 박스 + 이전 → 지금 카드", "book_panels": "번호 패널 좌우 번갈아 + 내지 이미지", "howto": "STEP 카드 + 화살표",
             "prizes": "경품 카드 그리드 (인원 배지)", "product": "강좌 상품 행 — 태그·강좌명·가격·수강 신청"}.get(t)
    if extra:
        out.append(extra)
    return out

def _sb_imgs(b: dict, x: dict) -> list:
    """[(설명, 있음 여부, 필수 여부)]"""
    have = {k: bool(_v27_assets(x, k)) for k in ST_ASSET_KINDS}
    have["person"] = have.get("person") or bool(x.get("photo"))
    have["book"] = have.get("book") or bool(x.get("books"))
    have["bg"] = have.get("bg") or bool((x.get("imgs") or {}).get("hero_bg"))
    need = SB_HERO_NEEDS.get(b.get("variant"), []) if b.get("type") == "hero" else SB_IMG_NEEDS.get(b.get("type"), [])
    out = []
    for kind, desc, req in need:
        ok = have.get(kind) or (kind == "lecture" and have.get("screen")) or (kind == "screen" and (have.get("book_detail") or have.get("etc")))
        out.append((desc, bool(ok), req))
    return out

def _sb_checks(b: dict, x: dict) -> list:
    out = []
    raw = json.dumps({k: v for k, v in b.items() if not str(k).startswith("_")}, ensure_ascii=False)
    if ST_PH_RE.search(raw):
        out.append("[자리표시] 문구가 남아 있음 — 직접 쓰거나 AI로 채우기")
    rows = _sb_copy_rows(b) + _sb_data_rows(b, x)
    if any(re.search(r"\d", v) for _, v in rows if v):
        out.append("숫자·날짜·가격은 원문과 한 번 더 대조")
    if b.get("type") == "letter":
        out.append("강사 본인 확인 필요 (편지 문구)")
    if b.get("type") in ("reviews",) and x.get("reviews"):
        out.append("후기 게재 동의·이름 마스킹 확인")
    return out

def sb_note_html(b: dict, x: dict, plan: dict, n: int, sk=None) -> str:
    e = _ehtml.escape
    t = b.get("type")
    name = st_block_name(b) if "st_block_name" in globals() else t
    why = ST_LIBRARY.get(b.get("_lib"), ("", "", ""))[2] if b.get("_lib") in ST_LIBRARY else ED_BLOCK_SPECS.get(t, ("",))[0]
    rows = _sb_copy_rows(b)
    data = [(k, v) for k, v in _sb_data_rows(b, x) if v]
    imgs = _sb_imgs(b, x)
    chk = _sb_checks(b, x)
    dn = _sb_design_note(b, x, sk, n)
    h = (f'<aside class="sbn"><div class="sbn-in"><p class="sbn-no">S{n:02d}</p><p class="sbn-t">{e(name)}</p>'
         + (f'<p class="sbn-why">{e(why)}</p>' if why else "")
         + ('<p class="sbn-h">디자인</p><ul class="sbn-dn">' + "".join(f"<li>{e(d)}</li>" for d in dn) + '</ul>' if dn else "")
         + ('<p class="sbn-h">문구</p><ol class="sbn-cp">' + "".join(f"<li><small>{e(k)}</small>{e(v)}</li>" for k, v in rows) + '</ol>' if rows else "")
         + ('<p class="sbn-h">입력 자료 (그대로 들어감)</p><ol class="sbn-cp d">' + "".join(f"<li><small>{e(k)}</small>{e(v)}</li>" for k, v in data) + '</ol>' if data else "")
         + ('<p class="sbn-h">이미지</p><ul class="sbn-im">' + "".join(f'<li class="{"ok" if ok else ("need" if req else "opt")}">{"있음" if ok else ("필요" if req else "선택")} · {e(d)}</li>' for d, ok, req in imgs) + '</ul>' if imgs else "")
         + ('<p class="sbn-h">확인</p><ul class="sbn-ck">' + "".join(f"<li>{e(c)}</li>" for c in chk) + '</ul>' if chk else "")
         + '</div></aside>')
    return h

V27_LAY_LABEL = {"gift": "컨셉 컬러 박스 + 굿즈 사진", "player": "영상 플레이어 목업", "schedule": "회차 표 + 시즌 막대", "tracks": "구간 라벨 + 항목 박스",
                 "versions": "컬러 테두리 카드 + 모니터", "book_panels": "번호 패널 좌우 번갈아", "innov": "POINT 박스 + 이전 → 지금", "product": "강좌 상품 행",
                 "showcase": "이미지 겹침 + 체크 리스트", "howto": "STEP 카드 + 화살표", "prizes": "경품 카드 그리드", "faq": "질문 펼치기", "closing": "마지막 선언 + 버튼",
                 "notice": "유의사항", "pass_box": "구매 박스 (가격 바)", "benefit": "혜택 표", "video": "OT 영상", "letter": "편지", "index_tiles": "라인업 타일"}

def sb_cover_html(plan: dict, x: dict, shown: list, sk=None) -> str:
    e = _ehtml.escape
    S = st.session_state
    c = plan.get("concept") or {}
    year = S.get("target_year") or get_season().get("year", "")
    meta = [("강사", x.get("inst")), ("과목", x.get("subject")), ("학년도", f"{year}학년도"), ("대상", x.get("target")),
            ("페이지 목적", S.get("st_purpose")), ("작성일", _st_now()[:10]), ("기간", x.get("period")), ("오픈", x.get("open_date"))]
    meta = [(k, v) for k, v in meta if str(v or "").strip()]
    trs = "".join("<tr>" + "".join(f"<th>{e(k)}</th><td>{e(str(v))}</td>" for k, v in meta[j:j + 2]) + "</tr>" for j in range(0, len(meta), 2))
    toc = ""
    for n, b in enumerate(shown, 1):
        t = b.get("type")
        lay = MM_HERO_LABELS.get(b.get("variant"), "") if t == "hero" else (MM_LAYOUT_NAME.get(t, {}).get(b.get("mm_layout"), "") or V27_LAY_LABEL.get(t, ""))
        hl = next((_sb_strip(b.get(k)) for k in ("title", "title_ko", "line", "slogan", "kicker") if str(b.get(k) or "").strip()), "")
        toc += f'<tr><td class="no">S{n:02d}</td><td>{e(st_block_name(b))}</td><td>{e(lay)}</td><td>{e(hl[:60])}</td></tr>'
    need, opt = [], []
    for b in shown:
        for d, ok, req in _sb_imgs(b, x):
            if not ok:
                (need if req else opt).append(f"{st_block_name(b)} — {d}")
    have = [f"{ST_ASSET_KINDS.get(k, (k,))[0]} {len(_v27_assets(x, k))}장" for k in ST_ASSET_KINDS if _v27_assets(x, k)]
    ph_n = sum(1 for b in shown if ST_PH_RE.search(json.dumps({k: v for k, v in b.items() if not str(k).startswith("_")}, ensure_ascii=False)))
    concept = ""
    if c:
        key = (sk or {}).get("key") or c.get("key") or "#2E5BFF"
        concept = (f'<div class="sbc-cc"><i style="background:{e(key)}"></i><div><b>컨셉 · {e(c.get("name", ""))}'
                   + (f' <span>{e(c.get("en", ""))}</span>' if c.get("en") else "") + '</b>'
                   + (f'<p>{e(c.get("situation", ""))}</p>' if c.get("situation") else "")
                   + (f'<p class="s">{e(SK_PRESETS.get(sk["preset"], {}).get("name", "") if sk and sk.get("preset") else "")} · 컨셉 컬러 {e(key)} · 로고 {e(SK_LOGO_FONTS[sk["logo"]][0])} · '
                      f'제목 {e(SK_HEAD_FONTS[sk["head"]][0])} · 모티프 {e(SK_MOTIFS[sk["motif"]])}</p>' if sk else "")
                   + (f'<p class="s">섹션 라벨: {e(c.get("pill", ""))} · 손글씨 메모: {e(" / ".join(c.get("memos") or []))}</p>' if c.get("pill") else "")
                   + '</div></div>')
    return (f'<section class="sbc"><div class="sbc-in"><p class="sbc-k">PR PAGE STORYBOARD</p><h1>{e(x.get("label", ""))} PR 페이지 SB</h1>'
            f'<table class="sbc-meta">{trs}</table>{concept}<h2>섹션 구성 ({len(shown)})</h2>'
            f'<table class="sbc-toc"><tr><th>No</th><th>섹션</th><th>레이아웃</th><th>대표 문구</th></tr>{toc}</table>'
            '<div class="sbc-2"><div><h2>이미지 자료</h2>'
            + (f'<p class="ok">받은 자료: {e(" · ".join(have))}</p>' if have else '<p>받은 이미지 없음</p>')
            + ("".join(f'<p class="need">필요 · {e(t_)}</p>' for t_ in need)) + ("".join(f'<p class="opt">있으면 좋음 · {e(t_)}</p>' for t_ in opt[:8]))
            + '</div><div><h2>확인할 것</h2>'
            + (f'<p class="need">[자리표시] 문구가 남은 섹션 {ph_n}개</p>' if ph_n else '<p class="ok">자리표시 문구 없음</p>')
            + '<p>가격·날짜·수치·이력은 원문과 대조 · 후기는 게재 동의 확인 · 강사 사진·교재 표지는 원본만 사용</p>'
            + '<p>이 SB의 섹션 화면은 실제 HTML로 만든 시안이에요. 디자이너는 레이아웃·톤을, 퍼블리셔는 CMS 삽입용 코드를 쓰면 됩니다.</p>'
            '</div></div></div></section>')

SB_CSS = r"""
#dm-promo-wrap .sbx{display:grid;grid-template-columns:minmax(0,1fr) 380px;border-bottom:10px solid #E4E7EC;position:relative}
#dm-promo-wrap .sbx-m{min-width:0;position:relative}
#dm-promo-wrap .sbn{background:#FAFBFC;border-left:1px solid #E4E7EC;color:#1F2430;font-family:'Pretendard Variable',Pretendard,sans-serif;text-align:left}
#dm-promo-wrap .sbn-in{position:sticky;top:0;padding:26px 24px 30px;max-height:100vh;overflow:auto}
#dm-promo-wrap .sbn-no{margin:0;font:900 13px Montserrat,sans-serif;letter-spacing:.12em;color:#2E5BFF}
#dm-promo-wrap .sbn-t{margin:4px 0 6px;font-size:20px;font-weight:800;letter-spacing:-.03em;color:#111827}
#dm-promo-wrap .sbn-why{margin:0 0 6px;font-size:13px;color:#6B7280;line-height:1.5}
#dm-promo-wrap .sbn-h{margin:18px 0 8px;font-size:11.5px;font-weight:800;letter-spacing:.12em;color:#9AA1AD;text-transform:uppercase}
#dm-promo-wrap .sbn ul,#dm-promo-wrap .sbn ol{list-style:none;margin:0;padding:0;display:grid;gap:6px}
#dm-promo-wrap .sbn-dn li{font-size:13px;line-height:1.55;color:#374151;padding-left:12px;position:relative}
#dm-promo-wrap .sbn-dn li:before{content:"";position:absolute;left:0;top:.6em;width:5px;height:5px;border-radius:50%;background:#2E5BFF}
#dm-promo-wrap .sbn-cp li{background:#fff;border:1px solid #E6E8EE;border-radius:8px;padding:8px 10px;font-size:13.5px;line-height:1.55;color:#111827;word-break:keep-all}
#dm-promo-wrap .sbn-cp li small{display:block;font-size:11px;color:#8A919C;font-weight:700;margin-bottom:2px}
#dm-promo-wrap .sbn-cp.d li{background:#F3F7FF;border-color:#D9E4FF}
#dm-promo-wrap .sbn-im li{font-size:12.5px;line-height:1.5;padding:6px 10px;border-radius:6px}
#dm-promo-wrap .sbn-im li.ok{background:#ECFDF3;color:#166534}#dm-promo-wrap .sbn-im li.need{background:#FEF2F2;color:#991B1B}#dm-promo-wrap .sbn-im li.opt{background:#F3F4F6;color:#4B5563}
#dm-promo-wrap .sbn-ck li{font-size:12.5px;line-height:1.5;color:#92400E;background:#FFFBEB;border-radius:6px;padding:6px 10px}
#dm-promo-wrap .ed-sbtag{z-index:30}
#dm-promo-wrap .sbc{background:#fff;color:#111827;padding:70px 40px 60px;border-bottom:10px solid #E4E7EC;font-family:'Pretendard Variable',Pretendard,sans-serif}
#dm-promo-wrap .sbc-in{max-width:1100px;margin:0 auto;text-align:left}
#dm-promo-wrap .sbc-k{margin:0;font:800 13px Montserrat,sans-serif;letter-spacing:.24em;color:#2E5BFF}
#dm-promo-wrap .sbc h1{margin:8px 0 24px;font-size:38px;font-weight:900;letter-spacing:-.04em}
#dm-promo-wrap .sbc h2{margin:34px 0 12px;font-size:18px;font-weight:800}
#dm-promo-wrap .sbc table{width:100%;border-collapse:collapse;font-size:14px}
#dm-promo-wrap .sbc-meta th{width:110px;background:#F4F5F8;text-align:left;padding:10px 14px;border:1px solid #E4E7EC;color:#4B5563;font-weight:700}
#dm-promo-wrap .sbc-meta td{padding:10px 14px;border:1px solid #E4E7EC}
#dm-promo-wrap .sbc-cc{display:flex;gap:18px;align-items:flex-start;margin-top:20px;padding:20px 22px;border-radius:14px;background:#F7F8FA;border:1px solid #E6E8EE}
#dm-promo-wrap .sbc-cc>i{flex:0 0 56px;height:56px;border-radius:14px}
#dm-promo-wrap .sbc-cc b{font-size:18px}#dm-promo-wrap .sbc-cc b span{font:700 13px Montserrat,sans-serif;color:#6B7280;margin-left:6px}
#dm-promo-wrap .sbc-cc p{margin:6px 0 0;font-size:14px;color:#374151;line-height:1.6}#dm-promo-wrap .sbc-cc p.s{font-size:12.5px;color:#6B7280}
#dm-promo-wrap .sbc-toc th{background:#111827;color:#fff;text-align:left;padding:9px 12px;font-weight:700}
#dm-promo-wrap .sbc-toc td{padding:9px 12px;border-bottom:1px solid #E6E8EE;vertical-align:top}#dm-promo-wrap .sbc-toc td.no{font:800 13px Montserrat,sans-serif;color:#2E5BFF;width:56px}
#dm-promo-wrap .sbc-2{display:grid;grid-template-columns:1fr 1fr;gap:30px}
#dm-promo-wrap .sbc-2 p{margin:6px 0;font-size:13.5px;line-height:1.6;color:#374151;padding:7px 12px;border-radius:8px;background:#F7F8FA}
#dm-promo-wrap .sbc-2 p.ok{background:#ECFDF3;color:#166534}#dm-promo-wrap .sbc-2 p.need{background:#FEF2F2;color:#991B1B}#dm-promo-wrap .sbc-2 p.opt{background:#F3F4F6;color:#4B5563}
#dm-promo-wrap .mx-wire,#dm-promo-wrap .ed-wire{display:flex;flex-direction:column;gap:6px;align-items:center;justify-content:center;min-height:180px;border:2px dashed rgba(127,127,127,.45);border-radius:16px;padding:24px;color:inherit;max-width:1000px;margin:0 auto}
#dm-promo-wrap .ed-wire span{font-size:13.5px;opacity:.8}
"""

# ── 원고 통째로 붙여넣기 → 칸 자동 채우기 ──
ST_BRIEF_FIELDS = {"ed_inst": "강사명", "ed_subject": "과목 (국어·영어·수학·사회·과학 등)", "ed_label": "강좌명·교재명 (워드마크, 원문 표기 그대로)",
                   "ed_target": "수강 대상", "st_purpose": "페이지 목적 — 다음 중 하나: " + " / ".join(ST_PURPOSES),
                   "ed_intent": "핵심 기획 의도 1~2문장 (원고 문장 그대로)", "ed_memo": "강좌 특징·원고 핵심 (원문 문장을 최대한 살려 정리, 여러 줄)",
                   "ed_concept": "컨셉어 (있으면)", "ed_courses": "강좌 라인업 (한 줄에 하나, 괄호에 단계)", "ed_books": "교재 정보 ('교재명: 구성, 구성' 한 줄씩)",
                   "ed_pass_name": "구매 상품명", "ed_pass_orig": "정가", "ed_pass_price": "판매가", "ed_pass_disc": "할인율",
                   "ed_pass_inc": "상품 구성 (한 줄에 하나)", "ed_benefit": "혜택·이벤트 ('항목: 내용' 한 줄씩)", "ed_period": "이벤트·판매 기간",
                   "ed_howto": "이벤트 참여 방법 (한 줄에 하나)", "ed_prizes": "경품 ('경품명 | 인원 | 설명' 한 줄씩)", "ed_announce": "당첨자 발표일",
                   "ed_schedule": "일정 ('회차 | 날짜 | 시즌 | 내용' 한 줄씩)", "ed_versions": "강좌 버전 ('이름 | 핵심 | 개강 | 완강 | 설명' 한 줄씩)",
                   "ed_career": "강사 이력 (한 줄에 하나)", "ed_faq": "FAQ ('질문 | 답' 한 줄씩)", "ed_notice": "유의사항 (한 줄에 하나)",
                   "ed_video": "유튜브 링크", "ed_open_date": "오픈일"}

def st_parse_brief_rules(text: str) -> dict:
    t = str(text or "")
    out = {}
    m = re.search(r"https?://(?:www\.)?(?:youtu\.be/[\w-]{11}\S*|youtube\.com/\S+)", t)
    if m:
        out["ed_video"] = m.group(0)
    prices = [p_.replace(" ", "") for p_ in re.findall(r"\d{1,3}(?:,\d{3})+\s*원", t)]
    if prices:
        val = lambda p_: int(re.sub(r"\D", "", p_))
        mp = re.search(r"(?:판매가|할인가|특가)\s*[:：]?\s*(\d{1,3}(?:,\d{3})+\s*원)", t)
        mo = re.search(r"(?:정가|원가)\s*[:：]?\s*(\d{1,3}(?:,\d{3})+\s*원)", t)
        out["ed_pass_price"] = (mp.group(1).replace(" ", "") if mp else min(prices, key=val))
        if mo or len(set(prices)) >= 2:
            out["ed_pass_orig"] = mo.group(1).replace(" ", "") if mo else max(prices, key=val)
    m = re.search(r"(\d{1,2}\s*[./월]\s*\d{1,2}\s*일?(?:\s*\([^)]*\))?)\s*[~\-–]\s*(\d{1,2}\s*[./월]\s*\d{1,2}\s*일?(?:\s*\([^)]*\))?|[^\n,]{1,14}까지)", t)
    if m:
        out["ed_period"] = re.sub(r"\s+", " ", m.group(0)).strip()
    m = re.search(r"(\d{1,2})\s*%", t)
    if m:
        out["ed_pass_disc"] = m.group(1)
    score = {}
    for pur, rx, w in (("이벤트 및 프로모션", r"이벤트|응모|추첨|경품|후기\s*작성|당첨", 2), ("이벤트 및 프로모션", r"사은품|증정|굿즈", 1),
                       ("강좌 개편 · 리뉴얼", r"개편|리뉴얼|새롭게 돌아|업그레이드", 2), ("월간지 · 정기 콘텐츠", r"월간|매월|매달|\d+호", 2),
                       ("교재 및 교재패스 판매", r"교재패스|교재\s*판매|단교재", 1.5), ("신규 커리큘럼", r"커리큘럼|라인업", 1.5),
                       ("신규 강좌 런칭", r"신규|런칭|오픈|입문|출시|특강", 1.5)):
        score[pur] = score.get(pur, 0) + w * len(re.findall(rx, t))
    best = max(score, key=lambda k: score[k]) if score else ""
    if best and score[best] > 0:
        out["st_purpose"] = best
    ben = [re.sub(r"\s+", " ", m_.strip()) for m_ in re.split(r"[.!\n]", t) if re.search(r"증정|사은품|혜택|굿즈|선물|쿠폰|할인", m_)]
    if ben:
        out["ed_benefit"] = "\n".join(f"혜택: {b_}" for b_ in ben[:3])
    out["ed_memo"] = t.strip()[:3000]
    return out

def st_parse_brief(text: str) -> dict:
    rules = st_parse_brief_rules(text)
    if not st_has_ai() or len(str(text or "").strip()) < 20:
        return rules
    p = ("아래는 대성마이맥 PR 페이지 기획 원고입니다. 각 칸에 들어갈 내용을 원고에서 찾아 JSON으로 정리하세요.\n"
         "- 원고에 없는 내용은 빈 문자열. 지어내지 않는다. 숫자·날짜·가격·이름은 원문 표기 그대로.\n"
         "- 여러 줄 칸은 줄바꿈(\\n)으로.\n\n[칸]\n" + "\n".join(f"- {k}: {v}" for k, v in ST_BRIEF_FIELDS.items())
         + f"\n\n[원고]\n{str(text)[:6000]}\n\nJSON만 반환: {{" + ", ".join(f'"{k}":""' for k in ST_BRIEF_FIELDS) + "}")
    try:
        res = safe_json(call_ai(p, max_tokens=2600, temperature=.2))
    except Exception:
        return rules
    out = dict(rules)
    for k in ST_BRIEF_FIELDS:
        v = res.get(k)
        if isinstance(v, list):
            v = "\n".join(str(z) for z in v)
        v = strip_hanja(str(v or "")).strip()
        if v:
            out[k] = v
    if out.get("st_purpose") not in ST_PURPOSES:
        out["st_purpose"] = rules.get("st_purpose") or st.session_state.get("st_purpose")
    return out

# ── 검수 · 문구 원고 · 이미지 목록 확장 ──
_st_check_v26 = st_check

def st_check(plan: dict, x: dict) -> list:
    out = _st_check_v26(plan, x)
    S = st.session_state
    add = lambda lvl, idx, msg, step=0, tab=2: out.append({"lvl": lvl, "idx": idx, "msg": msg, "step": step, "tab": tab})
    if str(S.get("st_purpose") or "").startswith("이벤트"):
        if not str(S.get("ed_period") or "").strip():
            add("⚠️", None, "이벤트 기간이 비어 있어요 — STEP 01 › 이벤트 정보에서 기간을 넣으세요.")
        if not (str(S.get("ed_benefit") or "").strip() or str(S.get("ed_prizes") or "").strip()):
            add("⚠️", None, "혜택·경품이 비어 있어요 — 이벤트 페이지에 무엇을 주는지가 빠졌어요.")
    for i, b in enumerate(plan.get("blocks") or []):
        if b.get("hidden"):
            continue
        t = b.get("type")
        if t in ("schedule", "versions", "product", "prizes") and ed_block_needs().get(t):
            add("ℹ️", i, f"{st_block_name(b)}: {ED_NEEDS_HELP.get(t, '자료가 없어 화면에 나오지 않아요.')}")
    sk = sk_norm(plan.get("skin"))
    if sk:      # 컨셉 스킨이 켜져 있으면 테마 기준 가독성 항목 대신 컨셉 컬러 기준으로
        out[:] = [r for r in out if not (r["msg"].startswith("가독성") or r["msg"].startswith("포인트 색("))]
        tk = sk_tokens(sk["key"], sk["mode"])
        light, dark, hero = ["#FFFFFF", tk["tint"]], [tk["dk"], tk["dk2"]], [tk["k1"], tk["k2"]]
        roles = [("밝은 섹션 포인트 글자", tk["acc"], light, 4.5), ("어두운 섹션 포인트 글자", tk["acc"], dark, 4.5), ("히어로 포인트 글자", tk["acc"], hero, 4.5),
                 ("버튼 위 흰 글자", "#FFFFFF", [tk["acc2"]], 4.5), ("밝은 섹션 본문", tk["sub"], light, 4.5), ("히어로 기본 글자", tk["hon"], hero, 3.0)]
        fixed = 0
        for role, fg, bgs, need in roles:
            new_, ch = cg_fit(fg, bgs, need) if fg != "#FFFFFF" else (fg, False)
            if min(cg_ratio(new_, b_) for b_ in bgs) < need:
                add("❌", None, f"가독성: {role} — 컨셉 컬러 {sk['key']} 기준 {need}:1 미달 (컨셉 컬러를 바꿔 주세요)", 3, 1)
            fixed += bool(ch)
        if fixed:
            add("ℹ️", None, f"가독성 자동 보정: 컨셉 컬러 {sk['key']} 기준 글자색 {fixed}곳을 4.5:1 이상으로 맞췄어요", 3, 1)
    if sk and cg_ratio(sk["key"], "#FFFFFF") < 2 and sk["mode"] == "vivid":
        add("ℹ️", None, "컨셉 컬러가 아주 밝아요 — 컬러 섹션은 자동으로 진한 톤을 쓰지만, 브랜드 톤과 맞는지 확인하세요.", 3, 1)
    return out

_ed_copy_md_v26 = ed_copy_md

def ed_copy_md(plan: dict, x: dict) -> str:
    md = _ed_copy_md_v26(plan, x)
    c = plan.get("concept") or {}
    sk = sk_norm(plan.get("skin"))
    if not c and not sk:
        return md
    add = [f"- 컨셉: {c.get('name', '')} ({c.get('en', '')}) — {c.get('situation', '')}"] if c else []
    if sk:
        add.append(f"- 컨셉 스킨: {SK_PRESETS.get(sk.get('preset'), {}).get('name', '')} · 컬러 {sk['key']} · 로고 {SK_LOGO_FONTS[sk['logo']][0]} · 모티프 {SK_MOTIFS[sk['motif']]}")
    lines = md.split("\n")
    return "\n".join(lines[:2] + add + lines[2:])

_ed_img_registry_v26 = _ed_img_registry

def _ed_img_registry(x: dict) -> list:
    reg = _ed_img_registry_v26(x)
    have = {u for u, _, _ in reg}
    cnt = {}
    for a in (x.get("assets") or {}).values():
        u, k = a.get("data"), a.get("kind") or "etc"
        if u and u not in have:
            cnt[k] = cnt.get(k, 0) + 1
            reg.append((u, f"{k}_{cnt[k]}", f"{ST_ASSET_KINDS.get(k, (k,))[0]} {cnt[k]}"))
            have.add(u)
    return reg

_st_asset_usage_v26 = st_asset_usage

def st_asset_usage(plan) -> dict:
    use = _st_asset_usage_v26(plan)
    if not plan:
        return use
    A = st.session_state.st_assets
    for b in plan.get("blocks") or []:
        if b.get("hidden"):
            continue
        kinds = ST_ASSET_FOR_TYPE.get(b.get("type"))
        if b.get("type") in V27_TYPES and kinds:
            for a in A:
                if a.get("kind") in kinds and a.get("kind") != "person":
                    use.setdefault(a["id"], [])
                    if st_block_name(b) not in use[a["id"]]:
                        use[a["id"]].append(st_block_name(b))
    return use

# ── G. 화면: STEP 01 딸깍 흐름 · 컨셉 후보 · 테마 탭 컨셉 스킨 · 출력 ──
_st_theme_tab_v26 = _st_theme_tab
ST_GUIDE_MD = """
1. **원고를 통째로 붙여넣고 '칸 자동 채우기'** — 강사명·강좌명·기간·가격·혜택이 알아서 들어가요. 빈 칸만 확인하세요.
2. 이미지가 있으면 끌어다 놓기 — 강사 누끼 · KV · 교재 표지 · 교재 내지 · 굿즈 · 앱 화면 (없어도 완성돼요).
3. **'✨ 컨셉부터 SB까지 한 번에'** — 지금 시기·강좌·이벤트 성격에 맞는 컨셉 3개를 찾아 1순위로 페이지를 만들어요.
4. 마음에 안 들면 아래 **컨셉 후보**를 눌러 같은 정보로 다른 컨셉 페이지를 바로 다시 만들어요.
5. **SB 받기** — 표지(컨셉·섹션 구성·필요 자료) + 섹션마다 오른쪽에 레이아웃·디자인·문구·확인 메모가 붙은 SB가 내려받아져요.
"""

def _st_concept_cards(plan):
    S = st.session_state
    cands = [c for c in (plan.get("_concepts") or []) if isinstance(c, dict)]
    cur = (plan.get("concept") or {}).get("name")
    if not cands:
        return
    st.markdown("<div class='subhd'>컨셉 후보 — 누르면 같은 정보로 그 컨셉 페이지를 다시 만들어요</div>", unsafe_allow_html=True)
    for k, c in enumerate(cands):
        on = c.get("name") == cur
        pre = SK_PRESETS.get(c.get("preset"), {})
        st.markdown(f"<div class='ccard{' on' if on else ''}'><i style='background:{_ehtml.escape(c.get('key') or '#888')}'></i><div>"
                    f"<b>{_ehtml.escape(c.get('name', ''))}</b><span>{_ehtml.escape(c.get('en', ''))}</span>"
                    f"<p>{_ehtml.escape(c.get('situation', ''))}</p><p class='m'>{_ehtml.escape(pre.get('name', ''))}"
                    + (f" · 버튼 말: {_ehtml.escape(c['cta'])}" if c.get("cta") else "") + "</p></div></div>", unsafe_allow_html=True)
        if not on and st.button(f"'{c.get('name', '')}' 컨셉으로 다시 만들기", key=f"st_cc_{k}", use_container_width=True):
            with st.status(f"'{c.get('name')}' 컨셉으로 다시 만드는 중…", expanded=True) as stt:
                try:
                    S.ed_plan = st_build_full(lambda t: stt.write(t), concept=c)
                    stt.update(label="완성했어요", state="complete")
                    S.st_sel, S._st_rev = 0, S._st_rev + 1
                    st.rerun()
                except Exception as e:
                    stt.update(label="만들지 못했어요", state="error"); st.error(f"생성 실패: {e}")
    if st.button("컨셉 후보 새로 찾기", key="st_cc_new", use_container_width=True, icon=":material/refresh:"):
        with st.spinner("컨셉을 찾는 중…"):
            plan["_concepts"] = st_concept_find(3)
        st.rerun()

def _st_quick_downloads(plan, x, where="s1"):
    S = st.session_state
    fn = re.sub(r"[\\/:*?\"<>|]", "_", S.st_name or S.ed_label or "PR")
    c1, c2 = st.columns(2)
    c1.download_button("SB 받기 (.html)", ed_build_html(dict(plan, sb=True), x, export=True).encode("utf-8"), file_name=f"{fn}_SB.html",
                       mime="text/html", use_container_width=True, type="primary", key=f"st_q_sb_{where}")
    c2.download_button("미리보기 HTML", ed_build_html(plan, x, export=True).encode("utf-8"), file_name=f"{fn}_미리보기.html",
                       mime="text/html", use_container_width=True, key=f"st_q_html_{where}")

def _st_step1(plan):
    S = st.session_state
    built = bool(plan and plan.get("_built_at"))
    _st_head("STEP 01", "강좌 정보 → 컨셉 → 페이지 → SB",
             "원고만 붙여넣어도 돼요. 컨셉을 찾아 섹션 구성·문구·디자인·레이아웃까지 만들고, SB로 바로 내려받아요.")
    if built:
        sk_ = plan.get("_skipped") or []
        n_on = sum(1 for b in plan["blocks"] if not b.get("hidden"))
        c = plan.get("concept") or {}
        st.markdown(f"<div class='donecard'><b>페이지를 만들었어요" + (f" — 컨셉 '{_ehtml.escape(c.get('name', ''))}'" if c else "") + "</b>"
                    f"<span>{plan['_built_at'][5:16]} · 섹션 {n_on}개 · 히어로: {MM_HERO_LABELS.get(next((b.get('variant') for b in plan['blocks'] if b.get('type') == 'hero'), ''), '')}</span>"
                    + (f"<span>자료가 없어 뺀 섹션: {', '.join(sk_)} — 자료를 넣고 다시 만들거나 STEP 03에서 추가</span>" if sk_ else "")
                    + ("<span class='warn'>아직 [자리표시] 문구가 남아 있어요" + (" — API 키가 없어 문구를 쓰지 못했어요. 왼쪽 위 ≫ › 설정에서 키를 넣고 다시 누르면 문구까지 써요." if not st_has_ai() else ". 검수에서 확인하세요.") + "</span>"
                       if ST_PH_RE.search(json.dumps(plan.get("blocks"), ensure_ascii=False)) else "")
                    + "</div>", unsafe_allow_html=True)
        _st_quick_downloads(plan, _ed_ctx())
        cA, cB = st.columns(2)
        if cA.button("검수 결과 보기", key="st_go5", use_container_width=True):
            _st_goto(step=4); st.rerun()
        if cB.button("섹션 직접 고치기", key="st_go4", use_container_width=True):
            _st_goto(step=3, tab=2, sel=1 if len(plan["blocks"]) > 1 else 0); st.rerun()
        _st_concept_cards(plan)
        st.markdown("<hr style='margin:18px 0 6px;border:0;border-top:1px solid #eceef2'>", unsafe_allow_html=True)
    with st.expander("원고 · 기획안 통째로 붙여넣기 → 칸 자동 채우기", expanded=not built and not S.get("ed_inst")):
        up = st.file_uploader("원고 파일 (.docx · .txt · .md) — 특장점 원고를 그대로 올리세요", type=["docx", "txt", "md"], key=_wk("brief_file"))
        if up is not None and S.get("_brief_file_id") != (up.name, up.size):
            data = up.getvalue()
            try:
                paras = v28_docx_paras(data) if up.name.lower().endswith(".docx") else v28_text_paras(data.decode("utf-8", "ignore"))
            except Exception as e:
                paras = []
                st.error(f"파일을 읽지 못했어요: {e}")
            if paras:
                S["_brief_paras"], S["_brief_file_id"] = paras, (up.name, up.size)
                S["st_brief"] = "\n".join(t for _, t in paras)
                S._st_rev += 1
                st.rerun()
        st_text("원고", "st_brief", area=True, height=150, placeholder="카톡·메일·기획안 문서의 내용을 그대로 붙여넣으세요.\n강사명, 강좌명, 기간, 가격, 혜택, 경품, 참여 방법, 일정… 찾을 수 있는 건 알아서 칸에 넣어요.")
        ow = st.toggle("이미 쓴 칸도 덮어쓰기", value=False, key=_wk("brief_ow"))
        if st.button("칸 자동 채우기", key="st_brief_go", use_container_width=True, disabled=not str(S.get("st_brief") or "").strip(),
                     icon=":material/auto_fix_high:"):
            with st.spinner("원고에서 정보와 섹션 구조를 찾는 중…"):
                bp = S.get("_brief_paras") or []
                paras = bp if "\n".join(t for _, t in bp) == S.st_brief else v28_text_paras(S.st_brief)
                S["st_outline"] = v28_outline(paras, S.get("ed_label", ""))
                got = st_parse_brief(S.st_brief)
                h_ = S["st_outline"].get("hero") or {}
                if h_.get("wordmark"):
                    got["ed_label"] = h_["wordmark"] if (ow or not str(S.get("ed_label") or "").strip()) else got.get("ed_label", "")
                if h_.get("slogan") and not got.get("ed_intent"):
                    got["ed_intent"] = h_["slogan"]
            n = 0
            for k, v in got.items():
                if not v:
                    continue
                if k == "st_purpose":
                    if v in ST_PURPOSES and (ow or not plan):
                        S.st_purpose = v; n += 1
                    continue
                if ow or not str(S.get(k) or "").strip():
                    S[k] = v; n += 1
            S._st_rev += 1
            st.toast(f"{n}개 칸을 채웠어요. 확인하고 '한 번에' 버튼을 누르세요.")
            st.rerun()
        ol_ = S.get("st_outline")
        if ol_ and (ol_.get("sections") or any((ol_.get("hero") or {}).values())):
            st.markdown("<div class='subhd'>원고 구조를 찾았어요 — 이 순서·문장 그대로 섹션이 돼요</div>", unsafe_allow_html=True)
            st.markdown("\n".join(f"- {t}" for t in v28_outline_summary(ol_)))
            uo = st.toggle("원고 문장 그대로 쓰기 (AI는 원고에 없는 칸만 채움)", value=bool(S.get("st_use_outline", True)), key=_wk("use_ol"))
            if uo != bool(S.get("st_use_outline", True)):
                S["st_use_outline"] = uo
            if st.button("원고 구조 지우기", key="st_ol_clear", icon=":material/close:"):
                S["st_outline"] = None; S._st_rev += 1; st.rerun()
        if not st_has_ai():
            st.caption("API 키가 없으면 가격·기간·링크·목적만 규칙으로 찾고, 섹션 구조는 원고에서 그대로 읽어요.")
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        st_text("강사명 *", "ed_inst", placeholder="예: 강주하")
    with c2:
        st_text("과목 *", "ed_subject", placeholder="예: 국어")
    with c3:
        yrs = [default_target_year() + d for d in (-1, 0, 1, 2)]
        cur = S.get("target_year") or default_target_year()
        y = st.selectbox("학년도 *", yrs, index=yrs.index(cur) if cur in yrs else 1, key=_wk("year"), format_func=lambda v: f"{v}학년도")
        if y != S.get("target_year"):
            S.target_year = y
    c4, c5 = st.columns(2)
    with c4:
        st_text("강좌명 (워드마크) *", "ed_label", placeholder="예: SIGNAL")
    with c5:
        st_text("수강 대상 *", "ed_target", placeholder="예: 예비 고3 · 국어 입문")
    pp = list(ST_PURPOSES)
    pur = st.pills("페이지 목적 *", pp, default=S.st_purpose if S.st_purpose in pp else pp[0], key=_wk("purpose"))
    if pur and pur != S.st_purpose:
        S.st_purpose = pur
    st.caption(ST_PURPOSES.get(S.st_purpose, ("",))[0])
    st_text("핵심 기획 의도 *", "ed_intent", area=True, height=70, placeholder="이 페이지로 학생에게 전하고 싶은 한두 문장.")
    st_text("강좌 특징 · 원고", "ed_memo", area=True, height=120, placeholder="차별점, 수업 방식, 교재 구성, 바뀐 점, 주간 구성(DAY 1~4…)을 자유롭게.\n숫자·가격·날짜는 여기 적은 것만 페이지에 들어가요.")
    if S.st_purpose.startswith("이벤트"):
        st.markdown("<div class='subhd'>이벤트 정보 — 컨셉과 문구가 여기에 맞춰져요</div>", unsafe_allow_html=True)
        e1, e2 = st.columns(2)
        with e1:
            st_text("이벤트 기간", "ed_period", placeholder="예: 2026년 12월 8일(화) ~ 굿즈 소진 시까지")
        with e2:
            st_text("당첨자 발표", "ed_announce", placeholder="예: 1월 5일(월) 공지사항")
        st_text("혜택 ('항목: 내용' 한 줄씩)", "ed_benefit", area=True, height=60, placeholder="대상: 입문 단교재 구매자\n혜택: 2027 달력 + 키링 굿즈")
        st_text("참여 방법 (한 줄에 하나 · '단계 | 설명')", "ed_howto", area=True, height=60, placeholder="교재 구매 | 입문 단교재 결제\n자동 지급 | 교재와 함께 배송")
        st_text("경품 ('경품명 | 인원 | 설명' 한 줄씩)", "ed_prizes", area=True, height=60, placeholder="시그널 키링 | 선착순 300명 | 교재 구매 시 함께 배송")
    st.markdown("<div class='subhd'>이미지 (선택)</div>", unsafe_allow_html=True)
    _st_quick_assets()
    with st.expander("자료가 있으면 섹션이 추가돼요 — 후기 · 이력 · 실적 · FAQ · 라인업 · 영상", expanded=False):
        st_text("실제 수강후기 ('강좌 | 이름 | 후기' 한 줄씩 · 원문 그대로)", "ed_reviews", area=True, height=80)
        st_text("강사 이력 (한 줄에 하나)", "ed_career", area=True, height=70)
        st_text("숫자 실적 ('숫자 | 단위 | 설명 (출처)')", "ed_stats", area=True, height=60, placeholder="98 | % | 강의 만족도 (2027 수강생 설문)")
        st_text("자주 묻는 질문 ('질문 | 답' 한 줄씩)", "ed_faq", area=True, height=60)
        st_text("강좌 라인업 (한 줄에 하나, 괄호에 단계)", "ed_courses", area=True, height=70, placeholder="SIGNAL (입문)\nSIGNAL 개념 (완성)")
        st_text("교재 정보 ('교재명: 구성, 구성')", "ed_books", area=True, height=60)
        st_text("OT 영상 링크 (유튜브)", "ed_video")
        st_text("핵심 컨셉 (선택)", "ed_concept", placeholder="예: 신호, 기준, 항로")
        tones = list(ED_TONES)
        tn = st.selectbox("카피 톤", tones, index=tones.index(S.ed_tone) if S.ed_tone in tones else 0, key=_wk("tone"))
        if tn != S.ed_tone:
            S.ed_tone = tn
    with st.expander("일정 · 버전 (월간지 일정표 · 현장/스튜디오 버전 비교)", expanded=False):
        st_text("일정 ('회차 | 날짜 | 시즌 | 내용' 한 줄씩)", "ed_schedule", area=True, height=90,
                placeholder="1호 | 12월 말 | SEASON 1 | 필수 기출 분석\n2호 | 1월 말 | SEASON 1 |\n3호 | 2월 말 | SEASON 1 |\n4호 | 3월 말 | SEASON 2 | EBS 수특 연계")
        st_text("버전 ('이름 | 핵심 | 개강 | 완강 | 설명 | 아래 한 줄' 한 줄씩)", "ed_versions", area=True, height=70,
                placeholder="현장강의ver | 36차시 완성(예정) | 개강일: 12월 24일 | 완강일: 3월 15일 | 현장의 에너지를 담아 필수 개념을 생생하게")
    with st.expander("구매 · 혜택 (입력하면 상품·구매 박스가 들어가요)", expanded=False):
        st_text("상품명", "ed_pass_name", placeholder="예: [2028] 입문 SIGNAL")
        st_text("구성 (한 줄에 하나 · '항목 | 가격' 가능)", "ed_pass_inc", area=True, height=60, placeholder="강의 | 36,000원\n교재 | 15,000원")
        c5, c6, c7 = st.columns(3)
        with c5:
            st_text("정가", "ed_pass_orig", placeholder="169,000원")
        with c6:
            st_text("판매가", "ed_pass_price", placeholder="152,100원")
        with c7:
            st_text("할인 표시", "ed_pass_disc", placeholder="10%")
        st_text("구매 링크 (https://)", "ed_pass_link")
        st_text("구매 안내 문구", "ed_pass_note")
        if not S.st_purpose.startswith("이벤트"):
            st_text("혜택 · 이벤트 ('항목: 내용' 한 줄씩)", "ed_benefit", area=True, height=60)
            st_text("기간 (판매·이벤트)", "ed_period")
        st_text("유의사항 (한 줄에 하나)", "ed_notice", area=True, height=70)
    ok = all(str(S.get(k) or "").strip() for k in ("ed_inst", "ed_label", "ed_subject"))
    lab = "✨ 컨셉부터 SB까지 다시 만들기" if plan else "✨ 컨셉부터 SB까지 한 번에 만들기"
    if st.button(lab, type="primary", use_container_width=True, disabled=not ok, key="st_build"):
        with st.status("페이지를 만드는 중…", expanded=True) as stt:
            try:
                S.ed_plan = st_build_full(lambda t: stt.write(t))
                S.st_sel, S._st_compare = 0, False
                stt.update(label="완성했어요", state="complete")
                S._st_rev += 1
                st.rerun()
            except Exception as e:
                stt.update(label="만들지 못했어요", state="error")
                st.error(f"생성 실패: {e}")
    if not ok:
        st.caption("강사명 · 과목 · 강좌명을 넣으면 눌러져요. (원고를 붙여넣고 '칸 자동 채우기'를 눌러도 돼요)")
    elif plan:
        st.caption("다시 만들면 컨셉·구성·문구·디자인을 새로 짜요. 잠근 문구는 그대로 유지돼요.")
    with st.expander("처음 쓰신다면 — 딸깍 사용 순서", expanded=False):
        st.markdown(ST_GUIDE_MD)

def _st_skin_card(k: str, cur: bool) -> str:
    p = SK_PRESETS[k]
    tk = sk_tokens(p["key"], p["mode"])
    hero_bg = f"linear-gradient(180deg,{tk['k1']},{tk['k3']})" if p["mode"] == "dark" else ("#fff" if p["mode"] == "vivid" else f"linear-gradient(180deg,{tk['k1']},{tk['k3']})")
    fam = SK_LOGO_FONTS[p["logo"]][1].replace("'", "")
    ink = "#fff" if p["mode"] == "dark" else tk["hon"]
    return (f'<div style="border-radius:14px;overflow:hidden;border:{"3px solid #2E6BFF" if cur else "1px solid #E3E6EC"};margin-bottom:6px">'
            f'<div style="height:74px;background:{hero_bg};position:relative;padding:12px 14px">'
            f'<div style="font:900 22px {fam};color:{p["key"] if p["mode"] != "dark" else ink};letter-spacing:.01em;{"transform:skewX(-8deg);" if p["logo"] == "brush" else ""}">CONCEPT</div>'
            f'<span style="position:absolute;right:12px;bottom:12px;background:{tk["acc2"]};color:#fff;font:700 10px Pretendard;padding:4px 10px;border-radius:99px">{_ehtml.escape(SK_MOTIFS[p["motif"]].split(" —")[0])}</span></div>'
            f'<div style="display:flex;height:10px"><i style="flex:1;background:{tk["dk"]}"></i><i style="flex:1;background:{tk["tint"]}"></i><i style="flex:1;background:{p["key"]}"></i><i style="flex:1;background:{tk["hl"]}"></i></div>'
            f'<div style="padding:8px 12px;background:#fff"><b style="font-size:13px">{_ehtml.escape(p["name"])}</b><br><span style="font-size:11.5px;color:#6b7280">{_ehtml.escape(p["desc"])}</span></div></div>')

def _st_theme_tab(plan):
    S = st.session_state
    skin = plan.get("skin") if isinstance(plan.get("skin"), dict) else {}
    on = st.toggle("컨셉 스킨 쓰기 (컨셉 컬러 하나로 페이지 전체 · 로고 서체 · 모티프 · 장식)", value=bool(skin.get("on")), key=_wk("sk_on"))
    if on != bool(skin.get("on")):
        if on:
            c = plan.get("concept") or {}
            plan["skin"] = sk_from_preset(c.get("preset") or ST_PURPOSE_PRESET.get(S.st_purpose, "signal"), c.get("key", ""))
        else:
            plan["skin"] = dict(skin, on=False)
        st.rerun()
    if on:
        sk = sk_norm(plan["skin"])
        st.markdown("<div class='subhd'>아트 디렉션 — 실제 마이맥 페이지에서 뽑은 묶음</div>", unsafe_allow_html=True)
        cols = st.columns(2)
        for n, k in enumerate(SK_PRESETS):
            with cols[n % 2]:
                cur = sk.get("preset") == k
                st.markdown(_st_skin_card(k, cur), unsafe_allow_html=True)
                if st.button("✓ 적용됨" if cur else "적용", key=f"st_sk_{k}", use_container_width=True, disabled=cur, type="primary" if cur else "secondary"):
                    keep = plan["skin"].get("key") if plan["skin"].get("_key_manual") else ""
                    plan["skin"] = sk_from_preset(k, keep)
                    if keep:
                        plan["skin"]["_key_manual"] = True
                    sk_apply_prefer(plan["blocks"], sk_norm(plan["skin"]))
                    st.rerun()
        st.markdown("<div class='subhd'>세부 조정</div>", unsafe_allow_html=True)
        col = st.color_picker("컨셉 컬러", sk["key"], key=_wk("sk_key_" + str(sk.get("preset"))))
        if col.upper() != sk["key"].upper():
            plan["skin"]["key"] = col.upper(); plan["skin"]["_key_manual"] = True; st.rerun()
        a1, a2 = st.columns(2)
        md = a1.selectbox("히어로 톤", list(SK_MODES), index=list(SK_MODES).index(sk["mode"]), format_func=lambda k: SK_MODES[k], key=_wk("sk_mode_" + str(sk.get("preset"))))
        mo = a2.selectbox("모티프", list(SK_MOTIFS), index=list(SK_MOTIFS).index(sk["motif"]), format_func=lambda k: SK_MOTIFS[k], key=_wk("sk_motif_" + str(sk.get("preset"))))
        b1, b2 = st.columns(2)
        lg = b1.selectbox("로고 서체", list(SK_LOGO_FONTS), index=list(SK_LOGO_FONTS).index(sk["logo"]), format_func=lambda k: SK_LOGO_FONTS[k][0], key=_wk("sk_logo_" + str(sk.get("preset"))))
        hd = b2.selectbox("제목 서체", list(SK_HEAD_FONTS), index=list(SK_HEAD_FONTS).index(sk["head"]), format_func=lambda k: SK_HEAD_FONTS[k][0], key=_wk("sk_head_" + str(sk.get("preset"))))
        d1, d2, d3, d4 = st.columns(4)
        gh = d1.toggle("세로 고스트 글자", value=bool(sk.get("ghost")), key=_wk("sk_gh_" + str(sk.get("preset"))))
        me = d2.toggle("손글씨 메모", value=bool(sk.get("memo")), key=_wk("sk_me_" + str(sk.get("preset"))))
        pl = d3.toggle("컨셉 라벨", value=bool(sk.get("pill")), key=_wk("sk_pl_" + str(sk.get("preset"))))
        lt = d4.toggle("제목 속 로고", value=bool(sk.get("lgt")), key=_wk("sk_lt_" + str(sk.get("preset"))))
        new = {"mode": md, "motif": mo, "logo": lg, "head": hd, "ghost": gh, "memo": me, "pill": pl, "lgt": lt}
        if any(plan["skin"].get(k) != v for k, v in new.items()):
            plan["skin"].update(new); st.rerun()
        kit = plan.setdefault("kit", {})
        if pl:
            pv = st.text_input("컨셉 라벨 문구", kit.get("pill", ""), key=_wk("sk_pilltxt_" + str(sk.get("preset"))), placeholder="예: 강주하의 시그널")
            if pv != kit.get("pill", ""):
                kit["pill"] = pv
        if me:
            mv = st.text_input("손글씨 메모 (쉼표로 구분 · 각 10자 이내)", ", ".join(kit.get("memos") or []), key=_wk("sk_memotxt_" + str(sk.get("preset"))))
            ml = [t.strip() for t in mv.split(",") if t.strip()]
            if ml != (kit.get("memos") or []):
                kit["memos"] = ml
        st.caption("컨셉 스킨이 켜져 있으면 아래 기본 테마 대신 컨셉 컬러로 페이지 전체 색을 계산해요. 글자 대비는 자동으로 보정돼요.")
        with st.expander("기본 테마 6종 (컨셉 스킨을 끄면 적용)", expanded=False):
            _st_theme_tab_v26(plan)
    else:
        _st_theme_tab_v26(plan)

def _st_step6(plan, x):
    S = st.session_state
    _st_head("STEP 06", "출력", "SB는 기획 검토·디자이너 전달용, CMS 코드는 퍼블리셔 전달용이에요.")
    items = st_check(plan, x)
    n_e = sum(1 for r in items if r["lvl"] == "❌")
    if n_e:
        st.warning(f"검수 오류가 {n_e}개 남아 있어요. 그래도 출력할 수 있지만, STEP 05에서 먼저 확인하는 걸 권해요.")
    st.markdown(ST_OUTPUT_MD)
    fn = re.sub(r"[\\/:*?\"<>|]", "_", S.st_name or S.ed_label or "PR")
    st.download_button("SB 시트 (.html) — 표지 + 섹션별 기획 메모", ed_build_html(dict(plan, sb=True), x, export=True).encode("utf-8"),
                       file_name=f"{fn}_SB.html", mime="text/html", use_container_width=True, type="primary", key="st_o_sb")
    st.download_button("문구 원고 (.md)", ed_copy_md(plan, x).encode("utf-8"), file_name=f"{fn}_문구원고.md",
                       mime="text/markdown", use_container_width=True, key="st_o_md")
    st.download_button("미리보기 HTML", ed_build_html(plan, x, export=True).encode("utf-8"),
                       file_name=f"{fn}_미리보기.html", mime="text/html", use_container_width=True, key="st_o_html")
    st.download_button("CMS 삽입용 코드 (.txt)", ed_build_html(plan, x, export=True, img_mode="placeholder", fragment=True).encode("utf-8"),
                       file_name=f"{fn}_CMS삽입용.txt", mime="text/plain", use_container_width=True, key="st_o_cms")
    st.download_button("전달 패키지 (.zip)", ed_package_zip(plan, x), file_name=f"{fn}_전달패키지.zip",
                       mime="application/zip", use_container_width=True, key="st_o_zip")
    st.download_button("프로젝트 파일 (.json)", json.dumps(st_project_dict(), ensure_ascii=False).encode("utf-8"),
                       file_name=f"{fn}_프로젝트.json", mime="application/json", use_container_width=True, key="st_o_proj")

ST_OUTPUT_MD = """
| 파일 | 이렇게 써요 |
|---|---|
| **SB 시트** | 표지(컨셉·섹션 구성표·필요 이미지·확인할 것) + 섹션마다 오른쪽에 레이아웃·디자인 메모·확정 문구·이미지 상태 — 기획 SB 그대로 |
| **문구 원고** | 섹션별 확정 문구 — 가격·날짜·수치 최종 확인, 강사 검토 |
| **미리보기 HTML** | 이미지까지 한 파일 — 카톡·메일로 시안 공유 |
| **CMS 삽입용 코드** | 사이트 에디터 HTML 모드에 붙여넣는 본문 — 퍼블리셔 전달 (이미지는 자리표시 → 실제 주소로 교체) |
| **전달 패키지** | 위 파일 + 이미지 원본 + 적용 안내를 한 번에 |
| **프로젝트 파일** | 다음에 불러와서 이어서 편집 |
"""

V27_UI_CSS = """<style>
.ccard{display:flex;gap:12px;align-items:flex-start;border:1px solid #E3E6EC;border-radius:14px;padding:12px 14px;margin:8px 0 6px;background:#fff}
.ccard.on{border:2px solid #2E5BFF;background:#F5F8FF}
.ccard>i{flex:0 0 34px;height:34px;border-radius:10px;margin-top:2px}
.ccard b{font-size:15px;color:#111827}.ccard span{font:700 11.5px Montserrat,sans-serif;color:#6b7280;margin-left:8px}
.ccard p{margin:4px 0 0;font-size:12.5px;line-height:1.5;color:#374151}.ccard p.m{color:#6b7280;font-size:11.5px}
.stApp [data-testid="stPills"] button p{font-size:13px!important}
</style>"""

_render_studio_v26 = render_studio

def render_studio():
    st.markdown(V27_UI_CSS, unsafe_allow_html=True)
    _render_studio_v26()



# ═══════════════════════════════════════════════════════════════════════════════
# [v28] 원고 그대로 — 특장점 원고(.docx·붙여넣기)의 구조를 읽어 섹션으로 옮기기 · 히어로 비교 카드 클릭 적용 · AI 문체 줄이기
# ═══════════════════════════════════════════════════════════════════════════════
import zipfile as _zipfile
import xml.etree.ElementTree as _ET
import io, copy
from PIL import Image

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

def v28_docx_paras(data: bytes) -> list:
    """.docx → [(종류, 글)] 문서 순서대로. 종류: 'p' 문단(줄바꿈 유지) · 'row' 표의 한 줄('칸 | 칸')"""
    out = []
    with _zipfile.ZipFile(io.BytesIO(data)) as z:
        root = _ET.fromstring(z.read("word/document.xml"))
    body = root.find(f"{_W}body")
    def ptext(p):
        buf = []
        for el in p.iter():
            if el.tag == f"{_W}t":
                buf.append(el.text or "")
            elif el.tag in (f"{_W}br", f"{_W}cr"):
                buf.append("\n")
            elif el.tag == f"{_W}tab":
                buf.append(" ")
        return "".join(buf).strip()
    for el in list(body):
        if el.tag == f"{_W}p":
            t = ptext(el)
            if t:
                out.append(("p", t))
        elif el.tag == f"{_W}tbl":
            for tr in el.iter(f"{_W}tr"):
                cells = [" / ".join(ptext(p) for p in tc.iter(f"{_W}p") if ptext(p)) for tc in tr.findall(f"{_W}tc")]
                if any(cells):
                    out.append(("row", " | ".join(c.strip() for c in cells)))
    return out

def v28_text_paras(text: str) -> list:
    out = []
    for ln in str(text or "").splitlines():
        t = ln.strip()
        if not t:
            continue
        if ("\t" in ln and len([c for c in ln.split("\t") if c.strip()]) >= 2):
            out.append(("row", " | ".join(c.strip() for c in ln.split("\t") if c.strip())))
        elif re.search(r"\s\|\s", t) and not re.match(r"^\d{1,2}\s*\|", t):
            out.append(("row", t))
        else:
            out.append(("p", t))
    return out

V28_HEAD_RE = re.compile(r"^([A-Za-z][A-Za-z0-9 &'’\-]{1,32}?)\s*[/|｜]\s*(.{1,40})$")
V28_HEAD_KO_RE = re.compile(r"^[\[【■◆▶●#◼︎]+\s*([^\]】]{2,30}?)\s*[\]】]?\s*$")
V28_ITEM_RE = re.compile(r"^(?:(?:POINT|Point|포인트)\s*)?(\d{1,2})\s*[|｜.)\]:·]\s*(.{2,})$")
V28_BUL_RE = re.compile(r"^[•·\-\*▪●✓✔◦○□■]\s*(.+)$")
V28_KINDS = [("lecture", r"lecture|강의|강좌\s*특"), ("textbook", r"textbook|book|교재"), ("target", r"recommend|for you|추천|대상"),
             ("curriculum", r"curriculum|days?\b|커리큘럼|목차|일정"), ("review", r"review|후기"), ("faq", r"faq|q\s*&\s*a|질문"),
             ("event", r"event|benefit|이벤트|혜택"), ("features", r"point|feature|특징|특장점|차별")]

def v28_outline(paras: list, label: str = "") -> dict:
    """원고 문단 목록 → {'hero': {...}, 'sections': [...]} (규칙만으로, 문장은 고치지 않는다)"""
    def head_of(t):
        if "\n" in t or len(t) > 46:
            return None
        m = V28_HEAD_RE.match(t)
        if m and not re.search(r"[.!?]$", t):
            return m.group(1).strip(), m.group(2).strip()
        m = V28_HEAD_KO_RE.match(t)
        if m:
            return "", m.group(1).strip()
        return None
    hero_p, sections, cur = [], [], None
    for kind, t in paras:
        h = head_of(t) if kind == "p" else None
        if h:
            en, ko = h
            k = next((kk for kk, rx in V28_KINDS if re.search(rx, f"{en} {ko}", re.I)), "generic")
            cur = {"kind": k, "en": en, "ko": ko, "pre": [], "items": [], "bullets": [], "rows": [], "tail": [], "note": "", "flow": []}
            sections.append(cur)
            continue
        if cur is None:
            hero_p.append(t)
            continue
        if kind == "row":
            cur["rows"].append([c.strip() for c in t.split("|")])
            continue
        if t.startswith("※"):
            cur["note"] = (cur["note"] + " " + t).strip()
            continue
        m = V28_ITEM_RE.match(t)
        if m and "\n" not in t:
            cur["items"].append({"no": f"{int(m.group(1)):02d}", "title": m.group(2).strip(), "desc": ""})
            continue
        m = V28_BUL_RE.match(t)
        if m:
            cur["bullets"].append(m.group(1).strip())
            continue
        if cur["items"] and not cur["bullets"] and not cur["rows"]:
            last = cur["items"][-1]
            if not last["desc"]:
                last["desc"] = t
            else:
                cur["tail"].append(t)
            continue
        if cur["items"] or cur["bullets"] or cur["rows"]:
            cur["tail"].append(t)
            continue
        if "→" in t or "->" in t:
            cur["flow"] = [s.strip() for s in re.split(r"\s*(?:→|->)\s*", t) if s.strip()]
        else:
            cur["pre"].append(t)
    # 마지막 항목 뒤에 붙은 문단이 앞 항목 설명의 이어지는 줄이 아니라 '강조 문장'인지 정리
    for s in sections:
        if s["tail"] and s["items"] and len(s["items"]) >= 2:
            pass
        s["title"] = s["pre"][0] if s["pre"] else ""
        s["sub"] = "\n".join(s["pre"][1:])
        if s["rows"] and not re.search(r"\d", s["rows"][0][0]):
            s["row_head"] = s["rows"].pop(0)
    # 히어로: 워드마크(강좌명) 앞은 윗줄, 뒤의 짧은 문단은 슬로건, 그다음은 설명
    lab = str(label or "").strip().lower()
    wi = next((i for i, t in enumerate(hero_p) if (lab and t.strip().lower() == lab) or re.fullmatch(r"[A-Z0-9][A-Z0-9 \-&'.:]{1,26}", t.strip())), None)
    hero = {"series": "", "wordmark": "", "slogan": "", "sub": ""}
    if wi is not None:
        hero["wordmark"] = hero_p[wi].strip()
        hero["series"] = " · ".join(hero_p[:wi])
        rest = hero_p[wi + 1:]
    else:
        rest = hero_p
    if rest and len(rest[0]) <= 44 and "\n" not in rest[0]:
        hero["slogan"], rest = rest[0], rest[1:]
    hero["sub"] = "\n".join(rest)
    return {"hero": hero, "sections": sections}

def v28_outline_summary(ol: dict) -> list:
    out = []
    h = ol.get("hero") or {}
    if any(h.values()):
        out.append("히어로 문구 (" + ", ".join(k for k, v in (("윗줄", h.get("series")), ("강좌명", h.get("wordmark")), ("슬로건", h.get("slogan")), ("설명", h.get("sub"))) if v) + ")")
    nm = {"lecture": "강의 특장점", "textbook": "교재 특장점", "target": "추천 대상", "curriculum": "커리큘럼", "review": "후기", "faq": "FAQ", "event": "이벤트", "features": "특장점", "generic": "섹션"}
    for s in ol.get("sections") or []:
        bits = []
        if s["items"]:
            bits.append(f"항목 {len(s['items'])}개")
        if s["bullets"]:
            bits.append(f"목록 {len(s['bullets'])}줄")
        if s["rows"]:
            bits.append(f"표 {len(s['rows'])}행")
        if s["tail"]:
            bits.append("강조 문장")
        out.append(f"{s['ko'] or s['en'] or nm.get(s['kind'], '섹션')} — " + (" · ".join(bits) or "제목만"))
    return out

def _v28_nav(s, default):
    ko = re.sub(r"\s+", " ", str(s.get("ko") or "")).strip()
    return ko if ko and len(ko) <= 9 and not re.search(r"\d+\s*DAYS?", ko, re.I) else default

def v28_outline_blocks(ol: dict, x: dict) -> list:
    """원고 섹션 → 블록 (문장은 원고 그대로 · _src='원고')"""
    blocks = []
    A = st.session_state.get("st_assets") or []
    has_detail = any(a.get("kind") == "book_detail" for a in A) or bool(x.get("books"))
    for s in ol.get("sections") or []:
        k = s["kind"]
        base = {"_src": "원고", "_lay_manual": True}
        if k == "target" or (s["bullets"] and not s["items"] and k in ("generic", "features")):
            b = {"type": "target", "_lib": "target", "nav": _v28_nav(s, "추천 대상"), "title": s["title"] or s["ko"] or "이런 학생에게 추천합니다",
                 "sub": s["sub"], "checks": [{"title": t, "desc": ""} for t in s["bullets"]] or [{"title": it["title"], "desc": it["desc"]} for it in s["items"]],
                 "mm_layout": "list", "_head_en": s["en"] or "For you"}
            blocks.append({**b, **base})
        elif k == "curriculum" and s["rows"]:
            b = {"type": "daytable", "_lib": "daytable", "nav": _v28_nav(s, "커리큘럼"), "label": " / ".join(z for z in (s["en"] or "Curriculum", s["ko"]) if z), "pill": "",
                 "title": s["title"] or s["ko"] or "커리큘럼", "sub": s["sub"], "flow": s["flow"],
                 "head": " | ".join(s.get("row_head") or []), "rows": [{"day": r[0], "content": " · ".join(r[1:])} for r in s["rows"]], "note": s["note"]}
            blocks.append({**b, **base})
        elif k == "textbook" and s["items"] and has_detail:
            b = {"type": "book_panels", "_lib": "book_panels", "nav": _v28_nav(s, "교재 구성"), "label": s["en"] or "Textbook",
                 "title": s["title"] or s["ko"] or "교재 구성", "sub": s["sub"] or (s["ko"] if s["title"] else ""),
                 "panels": [{"no": it["no"], "title": it["title"], "desc": it["desc"], "items": []} for it in s["items"]]}
            blocks.append({**b, **base})
        elif s["items"]:
            n = len(s["items"])
            lay = "feature" if (k == "textbook" or n > 5) else "rows"
            b = {"type": "three_col", "_lib": "features", "nav": _v28_nav(s, "특장점"), "title_en": s["en"] or "Point",
                 "title_ko": s["title"] or s["ko"] or "특장점", "items": [{"no": it["no"], "small": "", "title": it["title"], "desc": it["desc"]} for it in s["items"][:5]],
                 "mm_layout": lay}
            if s["sub"]:
                b["sub"] = s["sub"]
            blocks.append({**b, **base})
        elif s["rows"]:
            b = {"type": "daytable", "_lib": "daytable", "nav": _v28_nav(s, "구성"), "label": " / ".join(z for z in (s["en"], s["ko"]) if z), "pill": "", "title": s["title"] or s["ko"],
                 "sub": s["sub"], "flow": s["flow"], "head": " | ".join(s.get("row_head") or []), "rows": [{"day": r[0], "content": " · ".join(r[1:])} for r in s["rows"]], "note": s["note"]}
            blocks.append({**b, **base})
        elif s["bullets"]:
            b = {"type": "showcase", "_lib": "showcase", "nav": _v28_nav(s, "구성"), "label": s["en"] or "Point", "title": s["title"] or s["ko"],
                 "items": [{"title": t, "desc": ""} for t in s["bullets"]], "quote": ""}
            blocks.append({**b, **base})
        elif s["title"] or s["pre"]:
            b = {"type": "statement", "_lib": "message", "nav": _v28_nav(s, "메시지"), "line": s["title"], "sub": s["sub"], "mm_layout": "mark"}
            blocks.append({**b, **base})
        for t in s["tail"]:          # 섹션 뒤에 따로 놓인 문장 → 큰 한 문장 섹션
            ls = [z.strip() for z in t.split("\n") if z.strip()]
            if not ls:
                continue
            b = {"type": "statement", "_lib": "message", "nav": "메시지", "pre": "", "line": ls[-1] if len(ls) >= 2 else ls[0],
                 "sub": "", "_pre_line": ls[0] if len(ls) >= 2 else "", "mm_layout": "mark"}
            if len(ls) >= 2:
                b["line"] = "\n".join(ls)
            blocks.append({**b, **base})
    return blocks

def v28_hero_from_outline(hb: dict, ol: dict) -> dict:
    h = ol.get("hero") or {}
    keys = []
    if h.get("series"):
        hb["kicker"] = h["series"]; keys.append("kicker")
    if h.get("slogan"):
        sl = h["slogan"].strip()
        p = re.split(r"(?<=[,，])\s*", sl, maxsplit=1)
        hb["slogan"] = f"{p[0].strip()} / {p[1].strip()}" if len(p) == 2 and p[1].strip() else sl
        keys.append("slogan")
    if h.get("sub"):
        hb["sub"] = h["sub"].replace("\n", " "); keys.append("sub")
    hb["_src_keys"] = keys
    return hb

# ── 새 섹션: DAY별 커리큘럼 표 ──
def mx_daytable(b, x):
    rows = [r for r in (b.get("rows") or []) if isinstance(r, dict) and (r.get("day") or r.get("content"))]
    if not rows:
        return ""
    flow = [f for f in (b.get("flow") or []) if str(f).strip()]
    fl = ("<div class='mx-dy-flow'>" + "<i aria-hidden='true'>→</i>".join(f"<span>{_mm_e(f)}</span>" for f in flow) + "</div>") if flow else ""
    hd = b.get("head") or []
    if isinstance(hd, str):
        hd = [z.strip() for z in hd.split("|") if z.strip()]
    two = len(rows) > 8
    half = (len(rows) + 1) // 2 if two else len(rows)
    def col(rs):
        return ("<div class='mx-dy-c'>" + (f"<p class='mx-dy-h'><b>{_mm_e(hd[0])}</b><span>{_mm_e(' · '.join(hd[1:]))}</span></p>" if len(hd) >= 2 else "")
                + "".join(f"<p class='mx-dy-r'><b>{_mm_e(r.get('day', ''))}</b><span>{_mm_rich(r.get('content', ''))}</span></p>" for r in rs) + "</div>")
    grid = f"<div class='mx-dy-g{' two' if two else ''}'>" + col(rows[:half]) + (col(rows[half:]) if two else "") + "</div>"
    pill = f"<p class='mx-dy-pill'><span>{_mm_e(b.get('pill'))}</span></p>" if b.get("pill") else ""
    note = f"<p class='mx-dy-note'>{_mm_e(b.get('note'))}</p>" if b.get("note") else ""
    return _v27_sec("mm-lt mx-dy", pill + _mm_head(b.get("label") or "Curriculum", b.get("title", ""), b.get("sub", "")) + fl + grid + note)

MM_RENDERERS["daytable"] = mx_daytable
MM_TONE_TYPE["daytable"] = "l"
ED_BLOCK_SPECS["daytable"] = ("DAY별 커리큘럼 표 (표는 원고 그대로 · 코드가 채움)", '{"type":"daytable","nav":"커리큘럼","title":"커리큘럼 제목 — 원고 문장 그대로","sub":"한 줄"}')
ED_DATA_BLOCKS.add("daytable")
ST_LIBRARY["daytable"] = ("DAY별 커리큘럼 표", "daytable", "Day 1~20 학습 내용 표 — 원고 표 그대로")
ST_TYPE_NAME.setdefault("daytable", "DAY별 커리큘럼 표")
V27_LAY_LABEL["daytable"] = "흐름 칩 + DAY 표 2열"
ED_FIELD_LABELS.update({"rows": "표 행", "day": "DAY", "content": "학습 내용", "flow": "흐름 (→)", "note": "표 아래 안내"})
_st_block_template_v27 = st_block_template

def st_block_template(lib: str) -> dict:
    if lib == "daytable":
        rows = [{"day": c[0], "content": c[1] or c[3]} for c in (_v27_cols(t, 4) for t in _v27_lines(st.session_state.get("ed_schedule")))]
        return {"type": "daytable", "_lib": "daytable", "nav": "커리큘럼", "label": "Curriculum", "pill": "", "title": "[커리큘럼 제목]", "sub": "",
                "flow": [], "head": "", "rows": rows or [{"day": "Day 1", "content": "[학습 내용]"}], "note": "", "_draft": True}
    return _st_block_template_v27(lib)

_mx_book_panels_v27 = mx_book_panels

def mx_book_panels(b, x):
    h = _mx_book_panels_v27(b, x)
    cover = (x.get("books") or [None])[0]
    if h and cover and '<div class="mx-bp' in h:
        i = h.index('<div class="mx-bp')
        h = h[:i] + f'<div class="mx-bp-cv"><img src="{cover}" alt=""></div>' + h[i:]
    return h

MM_RENDERERS["book_panels"] = mx_book_panels
_mm_stmt_mark_v27 = _mm_stmt_mark

def _mm_stmt_mark(b, x):
    """두 줄 원고 문장(줄바꿈)은 그대로 두 줄로"""
    line = str(b.get("line") or "")
    if "\n" in line:
        ls = [z.strip() for z in line.split("\n") if z.strip()]
        inner = f'<p class="mx-st2-a">{_mm_rich(ls[0])}</p>' + "".join(f'<p class="mm-stmt-l mx-st2-b"><mark>{_mm_rich(z)}</mark></p>' for z in ls[1:])
        return (f'<section class="ed-sec mm-sec mm-lt mx-st2"><div class="ed-in">{inner}'
                + (f'<p class="mm-hs">{_mm_rich(b.get("sub"))}</p>' if b.get("sub") else "") + '</div></section>')
    return _mm_stmt_mark_v27(b, x)

V28_CSS = r"""
.mx-dy-pill{margin:0 0 12px}.mx-dy-pill span{display:inline-block;background:var(--acc2);color:#fff;font:800 13px Montserrat,'Pretendard Variable',sans-serif;letter-spacing:.06em;padding:6px 16px;border-radius:99px}
.mx-dy-flow{display:flex;justify-content:center;align-items:center;gap:10px;flex-wrap:wrap;max-width:980px;margin:0 auto 30px}
.mx-dy-flow span{background:var(--tint);border:1.5px solid color-mix(in srgb,var(--acc) 35%,#E3E6EC);border-radius:12px;padding:12px 20px;font-weight:800;font-size:16px;color:var(--ink0)}
.mx-dy-flow i{font-style:normal;color:var(--acc);font-weight:900;font-size:20px}
.mx-dy-g{display:grid;gap:18px;max-width:780px;margin:0 auto;text-align:left}.mx-dy-g.two{grid-template-columns:1fr 1fr;max-width:1040px}
.mx-dy-c{background:#fff;border:1px solid #E3E6EC;border-radius:16px;overflow:hidden;--ink:var(--ink0);--sub:var(--sub0);--acc:var(--acc-l)}
.mx-dy-h{display:grid;grid-template-columns:110px 1fr;margin:0;background:var(--ink0);color:#fff;font-size:14px}.mx-dy-h b,.mx-dy-h span{padding:12px 18px}
.mx-dy-r{display:grid;grid-template-columns:110px 1fr;margin:0;border-top:1px solid #EEF0F3;font-size:15.5px;line-height:1.5}
.mx-dy-r:first-child{border-top:0}
.mx-dy-r b{padding:13px 18px;background:var(--tint);color:var(--acc);font:800 14.5px Montserrat,'Pretendard Variable',sans-serif;white-space:nowrap}
.mx-dy-r span{padding:13px 18px;color:var(--ink0);font-weight:600}
.mx-dy-note{margin:18px auto 0;max-width:1040px;font-size:13.5px;color:var(--sub);text-align:right}
.mx-bp-cv{text-align:center;margin:-6px 0 34px}.mx-bp-cv img{max-height:300px;max-width:60%;object-fit:contain;filter:drop-shadow(0 24px 36px rgba(0,0,0,.2))}
.mx-st2 .ed-in{text-align:center}.mx-st2-a{margin:0 0 10px;font-size:clamp(18px,1.9vw,24px);font-weight:700;color:var(--sub);letter-spacing:-.03em}
.mx-st2-b{margin:0}
@media(max-width:900px){.mx-dy-g.two{grid-template-columns:1fr}.mx-dy-h,.mx-dy-r{grid-template-columns:88px 1fr}.mx-dy-r b,.mx-dy-r span{padding:11px 12px}.mx-dy-flow span{font-size:14px;padding:9px 14px}}
"""
MX_CSS += V28_CSS

# ── st_ai_fill: 원고 블록은 쓰지 않고, 히어로의 원고 칸은 되돌림 · AI 문체 규칙 ──
V28_COPY_RULES = ("- [원고]에 있는 문장·표현은 그대로 가져다 쓴다. 새로 쓸 때도 원고의 단어로 쓴다.\n"
                  "- 컨셉 이름·컨셉어는 히어로와 마지막 선언에만 쓴다. 같은 단어(예: 설계·기준·여정·핵심)를 세 섹션 이상에서 반복하지 않는다.\n"
                  "- 쓰지 않는 말: '~을 설계합니다', '새로운 기준', '완벽한', '압도적', '혁신적인', '여정', '한계를 넘어', '차원이 다른', 원고에 없는 영어 조어(예: 셀프 스피킹).\n"
                  "- 제목은 학생이 실제로 하는 말이나 원고 문장처럼 담백하게. 명사를 나열한 라벨형 제목(예: 핵심 선택 · 논리 연결)은 쓰지 않는다.\n")
_st_ai_fill_v27 = st_ai_fill

def st_ai_fill(plan: dict, only_draft: bool = True) -> dict:
    """원고 블록은 AI 대상에서 빼고(문장 그대로), 히어로처럼 일부만 원고인 블록은 끝나고 원고 칸을 되돌린다"""
    S = st.session_state
    full = [i for i, b in enumerate(plan["blocks"]) if b.get("_src") == "원고"]
    saved = {i: plan["blocks"][i] for i in full}
    part = {i: {k: copy.deepcopy(b.get(k)) for k in b["_src_keys"]} for i, b in enumerate(plan["blocks"]) if b.get("_src_keys") and i not in saved}
    rest = [b for i, b in enumerate(plan["blocks"]) if i not in saved]
    S["_v28_rules"] = V28_COPY_RULES
    try:
        p2 = _st_ai_fill_v27(dict(plan, blocks=rest), only_draft)
    finally:
        S["_v28_rules"] = ""
    got = list(p2["blocks"])
    out, k = [], 0
    for i in range(len(plan["blocks"])):
        if i in saved:
            out.append(saved[i])
        elif k < len(got):
            out.append(got[k]); k += 1
    out += got[k:]
    for i, kv in part.items():
        if i < len(out):
            out[i].update(kv)
            out[i]["_src_keys"] = list(kv)
    p2["blocks"] = out
    return p2

_ed_brief_v27 = ed_brief

def ed_brief() -> str:
    S = st.session_state
    out = _ed_brief_v27()
    if S.get("_v28_rules"):
        out += "\n[문체 규칙 — 꼭 지킨다]\n" + S["_v28_rules"]
    ol = S.get("st_outline")
    if ol and S.get("st_use_outline", True) and S.get("_v28_rules"):
        h = ol.get("hero") or {}
        lines = [f"- 히어로: {h.get('series', '')} / {h.get('wordmark', '')} / {h.get('slogan', '')}"]
        for s in ol.get("sections") or []:
            lines.append(f"- {s.get('ko') or s.get('en')}: " + " / ".join([s.get("title", "")] + [it["title"] for it in s["items"]] + s["bullets"][:4] + s["tail"]))
        out += "\n[원고 구조 — 이 문장들은 페이지에 그대로 들어가 있다. 겹치지 않게, 이 말투로]\n" + "\n".join(lines)
    return out

def st_concept_text(c: dict, purpose: str = "") -> str:
    if not c:
        return ""
    ev = str(purpose or "").startswith("이벤트")
    rows = ["[이번 페이지 컨셉 — 히어로 윗줄·마지막 선언·버튼 말에만 반영한다]",
            f"- 컨셉: {c.get('name')} ({c.get('en', '')}) / 상황: {c.get('situation', '')}" + (f" / 톤: {c['tone']}" if c.get("tone") else ""),
            (f"- 히어로 윗줄 방향: {c['kicker']}" if c.get("kicker") else "") + (f" / 슬로건 방향: {c['slogan']}" if c.get("slogan") else ""),
            "- 다른 섹션은 컨셉어를 반복하지 말고 강좌 내용을 평이하게 쓴다. 사실·숫자·기간·경품·가격은 [강좌 정보]에 있는 것만.",
            f"- kit.pill 은 '{c.get('pill', '')}', kit.memos 는 컨셉에 맞는 손글씨 메모 3개 (각 3~10자)."]
    if ev:
        rows.append("- 이벤트: 참여 방법·경품·기간 안내 제목은 이 상황의 말로 바꿔 말해도 된다. " + (f"버튼 말은 '{c['cta']}' 방향." if c.get("cta") else ""))
    return "\n".join(r for r in rows if r)

# ── st_build_full: 원고 구조가 있으면 원고 섹션 + 자료 섹션으로 페이지를 짠다 ──
V28_SUPPORT = ["gift", "credentials", "stats", "video", "reviews", "product", "purchase", "benefit", "faq"]
_st_build_full_v27 = st_build_full

def st_build_full(progress=None, concept: dict = None) -> dict:
    S = st.session_state
    ol = S.get("st_outline")
    if not (ol and S.get("st_use_outline", True) and (ol.get("sections") or any((ol.get("hero") or {}).values()))):
        return _st_build_full_v27(progress, concept)
    say = progress or (lambda t: None)
    say("원고 구조를 섹션으로 옮기는 중 (문장은 원고 그대로)")
    x = _ed_ctx()
    src_blocks = v28_outline_blocks(ol, x)
    libs_all, skipped = st_auto_sections(S.st_purpose)
    have_types = {b["type"] for b in src_blocks}
    sup = [k for k in V28_SUPPORT if k in libs_all or (k in ("credentials", "stats", "video", "reviews", "faq") and k in ST_AUTO_ADD.get(S.st_purpose, ST_AUTO_ADD["_"]) and not ed_block_needs().get(ST_LIBRARY[k][1]))]
    needs = ed_block_needs()
    has = {"reviews": bool(str(S.get("ed_reviews") or "").strip()), "stats": bool(str(S.get("ed_stats") or "").strip()),
           "credentials": bool(str(S.get("ed_career") or "").strip()), "faq": "|" in str(S.get("ed_faq") or ""),
           "video": bool(re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", str(S.get("ed_video") or ""))),
           "purchase": bool(S.get("ed_pass_name") or S.get("ed_pass_price")), "benefit": bool(str(S.get("ed_benefit") or "").strip())}
    sup = [k for k in sup if has.get(k, not needs.get(ST_LIBRARY[k][1]))]
    if "product" in sup and "purchase" in sup:
        sup.remove("purchase")
    if "gift" in sup and "benefit" in sup:
        sup.remove("benefit")
    head_sup = [k for k in sup if k == "gift"]
    mid_sup = [k for k in sup if k in ("credentials", "stats", "video", "reviews")]
    end_sup = [k for k in sup if k in ("product", "purchase", "benefit", "faq")]
    hero = v28_hero_from_outline(st_block_template("hero"), ol)
    blocks = [hero] + [st_block_template(k) for k in head_sup] + src_blocks + [st_block_template(k) for k in mid_sup + end_sup] \
        + [st_block_template("cta"), st_block_template("notice")]
    old_plan = S.get("ed_plan") or {}
    plan = {"kit": {"concept_en": S.get("ed_concept", ""), "keywords": []}, "fx": True, "studio": True, "_purpose": S.st_purpose,
            "blocks": blocks, "_want_theme": False, "_from_outline": True}
    plan["theme"] = plan["pack"] = ST_THEME_BY_PURPOSE.get(S.st_purpose, "mm_ocean")
    if concept is None:
        say("원고와 지금 시기에 맞는 컨셉을 찾는 중")
        cands = st_concept_find(3)
        prev = (old_plan.get("concept") or {}).get("name")
        concept = next((c for c in cands if c["name"] != prev), cands[0]) if cands else _st_concept("시그니처", "", "signal", "", "", "course")
        plan["_concepts"] = cands
    else:
        plan["_concepts"] = old_plan.get("_concepts") or [concept]
        if concept["name"] not in [c["name"] for c in plan["_concepts"]]:
            plan["_concepts"] = [concept] + plan["_concepts"][:2]
    st_apply_concept(plan, concept)
    sk = sk_norm(plan.get("skin"))
    hero["variant"] = st_hero_pick(x, sk)
    plan["_hero_manual"] = False
    mm_assign_layouts(plan["blocks"], seed=random.randint(0, 99999))
    sk_apply_prefer(plan["blocks"], sk)
    if st_has_ai():
        say("원고에 없는 칸(히어로 영문 한 줄·마지막 선언 등)만 쓰는 중")
        S["_st_concept_txt"] = st_concept_text(concept, S.st_purpose)
        try:
            plan = st_ai_fill(plan, only_draft=False)
        finally:
            S["_st_concept_txt"] = ""
    else:
        _st_rule_copy(plan)
    plan.pop("_want_theme", None)
    for b in plan["blocks"]:
        if b.get("type") in ("faq", "reviews", "credentials", "stats", "notice", "marquee", "schedule", "versions", "product", "prizes", "daytable"):
            b.pop("_draft", None)
    mm_assign_layouts(plan["blocks"], only_missing=True)
    sk_apply_prefer(plan["blocks"], sk)
    plan["_skipped"] = []
    plan["_built_at"] = _st_now()
    plan["_asset_sig"] = "".join("1" if c else "0" for c in ((x.get("imgs") or {}).get("hero_bg"), x.get("photo"), x.get("books")))
    return plan

# ── SB: 원고 그대로 들어간 섹션 표시 ──
_sb_note_html_v27 = sb_note_html

def sb_note_html(b, x, plan, n, sk=None):
    h = _sb_note_html_v27(b, x, plan, n, sk)
    if b.get("_src") == "원고":
        h = h.replace('<p class="sbn-h">문구</p>', '<p class="sbn-h">문구 — 원고 그대로</p>', 1)
    elif b.get("_src_keys"):
        h = h.replace('<p class="sbn-h">문구</p>', '<p class="sbn-h">문구 — 윗줄·슬로건·설명은 원고 그대로</p>', 1)
    return h

# ── 검수: 같은 단어가 여러 섹션 제목에 반복되면 알림 ──
_st_check_v27 = st_check

def st_check(plan: dict, x: dict) -> list:
    out = _st_check_v27(plan, x)
    if plan.get("_from_outline"):        # 원고로 짠 페이지는 목적별 필수 섹션·원고 문장 길이 알림을 빼기
        src = {i for i, b in enumerate(plan.get("blocks") or []) if b.get("_src") == "원고"}
        out[:] = [r for r in out if "페이지에 필요한 섹션" not in r["msg"] and not (r.get("idx") in src and ("자로 길어" in r["msg"] or "줄 이상" in r["msg"]))]
    titles = []
    for i, b in enumerate(plan.get("blocks") or []):
        if b.get("hidden"):
            continue
        t = " ".join(str(b.get(k) or "") for k in ("title", "title_ko", "line", "slogan", "kicker"))
        titles.append((i, set(re.findall(r"[가-힣]{2,}", re.sub(r"\[\[|\]\]", "", t)))))
    cnt = {}
    for i, ws in titles:
        for w in ws:
            if len(w) >= 2 and w not in ("합니다", "있습니다", "입니다", "학생", "수능", "강의", "강좌", "교재"):
                cnt.setdefault(w, []).append(i)
    for w, idx in sorted(cnt.items(), key=lambda kv: -len(kv[1])):
        stem = w[:2]
        if len(idx) >= 4:
            out.append({"lvl": "⚠️", "idx": idx[1], "msg": f"'{w}'가 섹션 제목 {len(idx)}곳에 반복돼요 — AI 문체로 보이기 쉬워요. 두세 곳은 다른 말로 바꾸세요.", "step": 3, "tab": 2})
            break
    return out

# ── 히어로 탭: 새 히어로도 고를 수 있게 · 비교 화면에서 카드를 누르면 바로 적용 ──
_st_hero_reco_v27 = st_hero_reco

def st_hero_reco(x: dict) -> list:
    r = _st_hero_reco_v27(x)
    return r + [v for v in MM_HERO_ORDER if v not in r]

def _v28_small_uri(u: str, maxw: int = 1000) -> str:
    if not isinstance(u, str) or not u.startswith("data:image") or len(u) < 60000 or u.startswith("data:image/svg"):
        return u
    cache = st.session_state.setdefault("_v28_small", {})
    key = f"{len(u)}:{u[-80:]}"
    if key in cache:
        return cache[key]
    try:
        head, b64 = u.split(",", 1)
        im = Image.open(io.BytesIO(base64.b64decode(b64)))
        im.thumbnail((maxw, maxw))
        buf = io.BytesIO()
        if im.mode in ("RGBA", "LA", "P"):
            im.save(buf, "PNG"); mime = "image/png"
        else:
            im.convert("RGB").save(buf, "JPEG", quality=78); mime = "image/jpeg"
        out = f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        out = u
    cache[key] = out
    return out

def _v28_small_ctx(x: dict) -> dict:
    xs = dict(x)
    xs["photo"] = _v28_small_uri(x.get("photo"), 800)
    xs["books"] = [_v28_small_uri(u, 600) for u in (x.get("books") or [])]
    xs["imgs"] = {k: _v28_small_uri(v, 1440) for k, v in (x.get("imgs") or {}).items()}
    return xs

def st_hero_card_html(plan: dict, xs: dict, v: str) -> str:
    hero = next((b for b in plan["blocks"] if b.get("type") == "hero"), {"type": "hero"})
    p2 = dict(plan, blocks=[dict(hero, variant=v, hidden=False)], sb=False, fx=False)
    h = ed_build_html(p2, xs)
    h = re.sub(r"@media\s*\(\s*max-width\s*:\s*\d+px\s*\)", "@media(max-width:1px)", h)
    css = ("<style>html,body{margin:0!important;overflow:hidden!important;background:#fff}body{width:1440px}"
           "#dm-promo-wrap>.ed-prog,.mm-tabs,.ed-mcta,.mm-float,#dm-cg-badge,.ed-notice{display:none!important}</style>"
           "<script>function z(){document.body.style.zoom=(window.innerWidth/1440)}document.addEventListener('DOMContentLoaded',z);window.addEventListener('resize',z)</script>")
    return h.replace("</head>", css + "</head>", 1)

V28_CMP_CSS = """<style>
[class*="st-key-hcmp_"]{position:relative;border:2px solid #E3E6EC;border-radius:14px;overflow:hidden;gap:0!important;background:#fff;transition:border-color .15s}
[class*="st-key-hcmp_"]:hover{border-color:#2E5BFF;box-shadow:0 8px 22px rgba(46,91,255,.15)}
[class*="st-key-hcmp_"][class*="_on"]{border-color:#2E5BFF;box-shadow:0 0 0 3px rgba(46,91,255,.18)}
[class*="st-key-hcmp_"] .stMarkdown,[class*="st-key-hcmp_"] [data-testid="stMarkdownContainer"]{margin:0!important}
[class*="st-key-hcmp_"] [data-testid="stElementContainer"]{margin:0!important}
[class*="st-key-hcmp_"] iframe{display:block}
[class*="st-key-hcmp_"] .hcmp-t{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;font-size:13px;font-weight:800;color:#111827;border-bottom:1px solid #EEF0F3}
[class*="st-key-hcmp_"] .hcmp-t span{font-size:11.5px;font-weight:800;color:#fff;background:#2E5BFF;padding:3px 10px;border-radius:99px}
[class*="st-key-hcmp_"] .hcmp-t em{font-style:normal;font-size:11.5px;color:#6b7280;font-weight:600}
[class*="st-key-hcmpb_"]{position:absolute!important;inset:0;z-index:6;width:auto!important}
[class*="st-key-hcmpb_"] .stButton,[class*="st-key-hcmpb_"] .stButton button{width:100%!important;height:100%!important;min-height:100%}
[class*="st-key-hcmpb_"] .stButton button{background:transparent!important;border:0!important;box-shadow:none!important;display:flex;align-items:flex-end;justify-content:center;padding:0 0 14px}
[class*="st-key-hcmpb_"] .stButton button p{opacity:0;background:#2E5BFF;color:#fff;font-weight:800;font-size:13px;padding:7px 16px;border-radius:99px;transition:opacity .15s}
[class*="st-key-hcmpb_"] .stButton button:hover p{opacity:1}
</style>"""

def _st_hero_compare_cards(plan, x):
    S = st.session_state
    hero_i = next((n for n, b in enumerate(plan["blocks"]) if b.get("type") == "hero"), None)
    if hero_i is None:
        return
    hb = plan["blocks"][hero_i]
    st.markdown(V28_CMP_CSS, unsafe_allow_html=True)
    xs = _v28_small_ctx(x)
    vs = [v for v in st_hero_reco(x) if st_hero_usable(v, x)]
    cols = st.columns(2)
    for n, v in enumerate(vs):
        cur = hb.get("variant") == v
        with cols[n % 2]:
            with st.container(key=f"hcmp_{v}{'_on' if cur else ''}"):
                st.markdown(f"<div class='hcmp-t'>{MM_HERO_LABELS[v]}" + ("<span>적용됨</span>" if cur else "<em>누르면 적용</em>") + "</div>", unsafe_allow_html=True)
                _st_iframe(st_hero_card_html(plan, xs, v), 196)
                if st.button("이 형태로 적용" if not cur else "적용됨", key=f"hcmpb_{v}"):
                    if not cur:
                        hb["variant"] = v
                        plan["_hero_manual"] = True
                        S.st_sel = hero_i
                        st.toast(f"'{MM_HERO_LABELS[v]}' 적용")
                        st.rerun()

# ── 프로젝트 파일에 원고 구조도 저장 ──
_st_project_dict_v27 = st_project_dict

def st_project_dict() -> dict:
    d = _st_project_dict_v27()
    S = st.session_state
    d.setdefault("extra", {})["st_outline"] = S.get("st_outline")
    d["extra"]["st_use_outline"] = bool(S.get("st_use_outline", True))
    return d

_st_load_project_v27 = st_load_project

def st_load_project(d: dict):
    _st_load_project_v27(d)
    ex = (d or {}).get("extra") or {}
    st.session_state["st_outline"] = ex.get("st_outline")
    st.session_state["st_use_outline"] = ex.get("st_use_outline", True)


# ── [v10] 작업 모드 선택 ───────────────────────────────────
APP_MODE = st.sidebar.radio("작업 화면", ["🛠 PR 페이지 빌더 Pro (단계별)", "✨ 시안형 PR 페이지", "🖼 PR 페이지 빌더 (기존)", "📝 강좌 특징 HTML (관리자용)"],
                            key="app_mode", help="보통은 맨 위 '단계별' 화면을 쓰세요. 아래는 이전 화면입니다.")
if APP_MODE.startswith("🛠"):
    render_studio()
    st.stop()
st.sidebar.selectbox("Groq 요금제", ["무료 (분당 8천 토큰)", "Developer (카드 등록 · 사용한 만큼 결제)"], key="groq_tier",
                     help="console.groq.com → Settings → Billing 에서 카드를 등록했다면 Developer를 고르세요. "
                          "무료는 한 번에 쓸 수 있는 양이 작아서, 문구를 나눠 쓰고 한도에 걸리면 잠시 기다립니다.")
if APP_MODE.startswith("📝"):
    render_feature_mode()
    st.stop()
if APP_MODE.startswith("✨"):
    render_editorial_mode()
    st.stop()

# ══════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════
with st.sidebar:
    # ─── 강좌·교재 정보 입력 ──────────────────────────
    st.markdown('<div class="sec-hdr">📖 강좌·교재 정보 입력</div>',
                unsafe_allow_html=True)
    st.caption("직접 입력하면 AI가 소개 문구를 만들어 드립니다")

    # 강좌 정보
    course_in = st.text_area(
        "강좌 정보",
        value=st.session_state.course_info,
        height=100,
        placeholder=(
            "예시:\n"
            "강좌명: 2027 뉴런 수학1\n"
            "수강 기간: 6개월\n"
            "수준: 고3·N수 중상위권\n"
            "특징: 개념-문제 괴리 해결, 총 120강"
        ),
        label_visibility="collapsed"
    )
    st.session_state.course_info = course_in

    if st.button("✦ 강좌 소개 AI 생성", use_container_width=True,
                 key="gen_course"):
        if not course_in.strip():
            st.warning("강좌 정보를 입력해주세요")
        elif not st.session_state.api_key:
            st.warning("API 키가 필요합니다")
        else:
            with st.spinner("강좌 소개 생성 중..."):
                try:
                    r = gen_course_copy(course_in)
                    st.session_state.course_copy = r
                    if st.session_state.custom_copy is None:
                        st.session_state.custom_copy = {}
                    st.session_state.custom_copy["course_copy"] = r
                    st.success("✓ 강좌 소개 생성 완료!")
                    st.rerun()
                except Exception as e:
                    st.error(f"실패: {e}")

    st.markdown("---")

    # 교재 정보
    textbook_in = st.text_area(
        "교재 정보",
        value=st.session_state.textbook_info,
        height=120,
        placeholder=(
            "예시:\n"
            "교재명: 수분감 시리즈\n"
            "구성: 수분감 기본편, 수분감 심화편\n"
            "특징: EBS 연계 분석, 핵심 유형만 수록\n"
            "가격: 각 28,000원"
        ),
        label_visibility="collapsed"
    )
    st.session_state.textbook_info = textbook_in

    if st.button("✦ 교재 소개 AI 생성", use_container_width=True,
                 key="gen_textbook"):
        if not textbook_in.strip():
            st.warning("교재 정보를 입력해주세요")
        elif not st.session_state.api_key:
            st.warning("API 키가 필요합니다")
        else:
            with st.spinner("교재 소개 생성 중..."):
                try:
                    r = gen_textbook_copy(textbook_in)
                    st.session_state.textbook_copy = r
                    if st.session_state.custom_copy is None:
                        st.session_state.custom_copy = {}
                    st.session_state.custom_copy["textbook_copy"] = r
                    st.success("✓ 교재 소개 생성 완료!")
                    st.rerun()
                except Exception as e:
                    st.error(f"실패: {e}")

    st.divider()

    # GROQ API Key
    st.markdown('<div class="sec-hdr">🔑 GROQ API KEY</div>', unsafe_allow_html=True)
    api_in = st.text_input("API Key", type="password", value=st.session_state.api_key,
                       placeholder="gsk_...", label_visibility="collapsed")
    if api_in != st.session_state.api_key:
        st.session_state.api_key = api_in
    if st.session_state.api_key:
        st.success("✓ Groq API 키 입력됨 (완전 무료)", icon="✅")
    else:
        st.markdown('<a href="https://console.groq.com" target="_blank" style="font-size:11px;color:#5A6A8A">👆 console.groq.com → API Keys → Create</a>', unsafe_allow_html=True)

    st.markdown('<div class="sec-hdr">🖼 PIXABAY API KEY (배경 이미지)</div>', unsafe_allow_html=True)
    pix_in = st.text_input("Pixabay Key", type="password",
                            value=st.session_state.pixabay_key,
                            placeholder="pixabay.com에서 무료 발급",
                            label_visibility="collapsed")
    if pix_in != st.session_state.pixabay_key:
        st.session_state.pixabay_key = pix_in
        st.session_state.bg_cache = {}
    if st.session_state.pixabay_key:
        st.success("✓ Pixabay 배경 이미지 활성화", icon="🖼")
    else:
        st.markdown('<a href="https://pixabay.com/api/docs/" target="_blank" style="font-size:11px;color:#5A6A8A">👆 pixabay.com → 무료 API 키 발급</a>', unsafe_allow_html=True)

    st.divider()

    # 페이지 목적
    st.markdown('<div class="sec-hdr">📋 페이지 목적</div>', unsafe_allow_html=True)
    pt = st.radio("목적", list(PURPOSE_SECTIONS.keys()),
                  index=list(PURPOSE_SECTIONS.keys()).index(st.session_state.purpose_type),
                  label_visibility="collapsed")
    if pt != st.session_state.purpose_type:
        st.session_state.purpose_type = pt
        st.session_state.active_sections = PURPOSE_SECTIONS[pt].copy()
        st.session_state.custom_copy = None
        st.rerun()
    st.caption(PURPOSE_HINTS[pt])
    st.divider()

    # 컨셉
    st.markdown('<div class="sec-hdr">🎨 페이지 컨셉</div>', unsafe_allow_html=True)

    if st.button("🎲 AI 랜덤 — 매번 완전히 새 디자인!", type="primary", use_container_width=True):
        if not st.session_state.api_key:
            st.warning("API 키를 먼저 입력해주세요")
        else:
            seed = random.choice(RANDOM_SEEDS)
            while len(RANDOM_SEEDS) > 1 and seed == st.session_state.last_seed:
                seed = random.choice(RANDOM_SEEDS)
            st.session_state.last_seed = seed
            with st.spinner(f"'{seed['mood'][:22]}...' 생성 중..."):
                try:
                    r = gen_concept(seed)
                    st.session_state.custom_theme = r
                    st.session_state.concept = "custom"
                    bg = build_bg_url(seed["mood"])
                    st.session_state.bg_photo_url = bg
                    st.success(f"✓ '{r.get('name','새 컨셉')}' 생성!")
                    st.rerun()
                except Exception as e:
                    st.error(f"실패: {e}")

    mood_in = st.text_area("직접 무드 묘사:", height=75, value=st.session_state.ai_mood,
                           placeholder="예: 관중이 가득찬 야구장 밤\n예: 에시드 네온 그린 블랙\n예: 인셉션 다크 에메랄드",
                           label_visibility="visible")
    st.session_state.ai_mood = mood_in

    if st.button("✦ 이 무드로 AI 컨셉 생성", use_container_width=True):
        if not mood_in.strip():
            st.warning("무드를 입력해주세요")
        elif not st.session_state.api_key:
            st.warning("API 키를 먼저 입력해주세요")
        else:
            with st.spinner("AI 컨셉 생성 중..."):
                try:
                    r = gen_concept({"mood":mood_in.strip(),"layout":"auto","font":"auto"})
                    st.session_state.custom_theme = r
                    st.session_state.concept = "custom"
                    bg = build_bg_url(mood_in.strip())
                    st.session_state.bg_photo_url = bg
                    st.session_state.preview_key = st.session_state.get("preview_key", 0) + 1
                    st.session_state.uploaded_bg_b64 = ""
                    st.success(f"✓ '{r.get('name','새 컨셉')}' 생성됨!")
                    st.rerun()
                except Exception as e:
                    st.error(f"실패: {e}")

    # 배경 이미지 업로드
    st.markdown("**🖼 배경 이미지 업로드**")
    st.caption("원하는 이미지를 직접 올리면 히어로 배경으로 사용됩니다")
    uploaded_img = st.file_uploader("배경 이미지", type=["jpg","jpeg","png","webp"],
                                    label_visibility="collapsed", key="bg_uploader")
    
    # 💡 [수정] X 버튼을 눌러 이미지를 삭제했을 때의 처리
    if uploaded_img is None:
        if st.session_state.get("uploaded_bg_b64"):  # 기존에 업로드된 이미지가 있었다면
            st.session_state.uploaded_bg_b64 = ""    # 메모리에서 삭제
            st.session_state.bg_photo_url = ""       # URL도 초기화
            st.rerun()                               # 즉시 화면 새로고침
            
    # 새로운 이미지가 업로드 되었을 때의 처리
    else:
        from PIL import Image
        import io

        img = Image.open(uploaded_img).convert("RGB")

        if img.width > 1920:
            ratio = 1920 / img.width
            img = img.resize((1920, int(img.height * ratio)), Image.LANCZOS)

        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=80, optimize=True)
        buf.seek(0)

        b64 = base64.b64encode(buf.read()).decode()
        new_b64 = f"data:image/jpeg;base64,{b64}"
        
        # 기존에 올린 이미지와 다를 때만 업데이트하고 새로고침 (무한 로딩 방지)
        if st.session_state.get("uploaded_bg_b64") != new_b64:
            st.session_state.uploaded_bg_b64 = new_b64
            st.session_state.bg_photo_url = ""
            st.success(f"✓ '{uploaded_img.name}' 업로드됨!")
            st.rerun()

    # 영상 섹션 URL 입력 (video 섹션이 활성화된 경우)
    if "video" in st.session_state.active_sections:
        st.markdown("**🎬 OT 영상 YouTube 링크**")
        st.caption("일반 유튜브 주소(youtu.be/…, watch?v=…)를 그대로 붙여도 됩니다")
        yt_key = "yt_url_input"
        cur_yt = (st.session_state.custom_copy or {}).get("videoUrl","") if st.session_state.custom_copy else ""
        yt_in = st.text_input("YouTube embed URL", value=cur_yt,
                              placeholder="https://youtu.be/...",
                              label_visibility="collapsed", key=yt_key)
        if yt_in and yt_in != cur_yt:
            if st.session_state.custom_copy is None:
                st.session_state.custom_copy = {}
            st.session_state.custom_copy["videoUrl"] = yt_in
            st.rerun()

    # [v8] 히어로 키비주얼 (교재 표지·누끼 PNG) — 실제 PR 페이지처럼 오른쪽에 크게 배치
    st.markdown("**📘 히어로 키비주얼 (교재 표지·누끼 이미지)**")
    st.caption("배경이 투명한 PNG를 올리면 히어로가 좌우 분할 레이아웃으로 바뀝니다")
    kv_file = st.file_uploader("키비주얼", type=["png", "jpg", "jpeg", "webp"],
                               label_visibility="collapsed", key="kv_uploader")
    if kv_file is None:
        if st.session_state.get("kv_img_b64"):
            st.session_state.kv_img_b64 = ""
            st.rerun()
    else:
        from PIL import Image
        import io
        _kv = Image.open(kv_file)
        _kv = _kv.convert("RGBA") if _kv.mode in ("RGBA", "LA", "P") else _kv.convert("RGB")
        if _kv.width > 1400:
            _kv = _kv.resize((1400, int(_kv.height * 1400 / _kv.width)), Image.LANCZOS)
        _buf = io.BytesIO()
        if _kv.mode == "RGBA":
            _kv.save(_buf, format="PNG", optimize=True); _mime = "png"
        else:
            _kv.save(_buf, format="JPEG", quality=85); _mime = "jpeg"
        _new_kv = f"data:image/{_mime};base64,{base64.b64encode(_buf.getvalue()).decode()}"
        if st.session_state.get("kv_img_b64") != _new_kv:
            st.session_state.kv_img_b64 = _new_kv
            st.rerun()

    # 프리셋 테마 버튼
    st.caption("▼ 프리셋 테마 선택:")
    # 신규 테마 먼저
    new_themes = ["stadium","acid","cinematic","floral","inception","violet_pop","brutal","amber"]
    old_themes = ["sakura","fire","ocean","luxury","cosmos","winter","eco"]
    st.caption("✨ 신규 파격 테마")
    cols_n = st.columns(2)
    for i, k in enumerate(new_themes):
        t = THEMES[k]
        with cols_n[i % 2]:
            is_on = st.session_state.concept == k
            colors = THEME_PREVIEW_COLORS.get(k, [])
            dot = "".join(
                f'<span style="display:inline-block;width:8px;height:8px;'
                f'border-radius:50%;background:{c};margin-right:2px"></span>'
                for c in colors[:2]
            ) if colors else ""
            btn_label = t["label"]
            if st.button(btn_label, key=f"th_{k}",
                         type="primary" if is_on else "secondary",
                         use_container_width=True):
                st.session_state.concept = k
                st.session_state.custom_theme = None
                st.session_state.bg_photo_url = ""
                st.session_state.preview_key = st.session_state.get("preview_key", 0) + 1
                st.rerun()
    st.caption("기존 테마")
    cols_o = st.columns(2)
    for i, k in enumerate(old_themes):
        t = THEMES[k]
        with cols_o[i % 2]:
            is_on = st.session_state.concept == k
            if st.button(t["label"], key=f"th_{k}",
                         type="primary" if is_on else "secondary",
                         use_container_width=True):
                st.session_state.concept = k
                st.session_state.custom_theme = None
                st.session_state.bg_photo_url = ""
                st.rerun()

    if st.session_state.concept == "custom" and st.session_state.custom_theme:
        ct = st.session_state.custom_theme
        st.success(f"✦ AI 커스텀: {ct.get('name','?')} | {ct.get('heroStyle','?')}", icon="🎨")
        if st.session_state.bg_photo_url:
            st.caption(f"🖼 배경 이미지: {st.session_state.bg_photo_url[:50]}...")

    st.divider()

    # 강사 정보
    st.markdown('<div class="sec-hdr">🎭 카피 어조 (AI 페르소나)</div>', unsafe_allow_html=True)
    tone_options = list(COPY_TONES.keys())
    
    # 🌟 [에러 방지 안전장치] 옛날 데이터가 남아있어서 리스트에 없으면 첫 번째 값으로 초기화 🌟
    if st.session_state.copy_tone not in tone_options:
        st.session_state.copy_tone = tone_options[0]
        
    selected_tone = st.selectbox("어조 선택", tone_options,
        index=tone_options.index(st.session_state.copy_tone),
        label_visibility="collapsed")
        
    if selected_tone != st.session_state.copy_tone:
        st.session_state.copy_tone = selected_tone
        st.rerun()
        
    st.info(COPY_TONES[st.session_state.copy_tone], icon="💡")
    st.divider()
    st.markdown('<div class="sec-hdr">👤 강사 정보</div>', unsafe_allow_html=True)
    known_names = ["직접 입력"] + list(INSTRUCTOR_DB.keys())
    quick_sel = st.selectbox(
        "알려진 강사 빠른 선택",
        known_names,
        index=0,
        label_visibility="collapsed",
        key="quick_instructor"
    )
    if quick_sel != "직접 입력" and quick_sel != st.session_state.instructor_name:
        st.session_state.instructor_name = quick_sel
        info = INSTRUCTOR_DB[quick_sel]
        st.session_state.subject = info["subject"]
        st.session_state.inst_profile = info
        st.rerun()
    nm = st.text_input("강사명", value=st.session_state.instructor_name,
                   placeholder="강사명", label_visibility="collapsed")

    # ✅ 강사명 바뀌면 이전 프로필 즉시 삭제
    if nm != st.session_state.instructor_name:
        st.session_state.instructor_name = nm
        st.session_state.inst_profile = None
        st.rerun()
        st.session_state.inst_profile = None  # ← 핵심: 이전 강사 정보 초기화
        st.rerun()

    sb = st.selectbox("과목", ["영어", "수학", "국어", "사회", "과학"],
                      index=["영어","수학","국어","사회","과학"].index(st.session_state.subject),
                      label_visibility="collapsed")
    st.session_state.subject = sb

    # ✅ 추가: 강사 정보 초기화 버튼
    if st.session_state.get("inst_profile"):
        st.warning(f"⚠️ 현재 프로필: {st.session_state.inst_profile.get('bio','')[:30]}...")
        if st.button("🗑 강사 정보 초기화", use_container_width=True, key="clear_inst"):
            st.session_state.inst_profile = None
            st.session_state.instructor_name = ""
            st.rerun()

    if st.button("🔍 강사 정보 자동 검색", use_container_width=True):
        if not nm:
            st.warning("강사명을 입력해주세요")
        elif not st.session_state.api_key:
            st.warning("API 키를 입력해주세요")
        else:
            with st.spinner(f"{nm} 선생님 정보 검색 중..."):
                try:
                    p = search_instructor_improved(nm, sb)
                    st.session_state.inst_profile = p
                    if p.get("found"):
                        st.success(f"✓ {nm} 선생님 정보 검색 완료!")
                    else:
                        st.info("정보를 찾지 못했습니다.")
                except Exception as e:
                    st.error(f"검색 실패: {e}")
    st.divider()

    # 설정
    st.markdown('<div class="sec-hdr">📝 기획 방향 설정</div>', unsafe_allow_html=True)
    pl = st.text_input("브랜드명", value=st.session_state.purpose_label,
                   placeholder="강좌명 (예: 2028 KISS LOGIC)", label_visibility="collapsed")

    # ✅ 브랜드명 바뀌면 생성된 문구도 초기화 (이전 강좌 내용 방지)
    if pl != st.session_state.purpose_label:
        st.session_state.purpose_label = pl
        st.session_state.custom_copy = None  # 이전 문구 초기화
        st.rerun()
    mt = st.text_input("핵심 메타포 (선택)", value=st.session_state.get("metaphor", ""),
                       placeholder="예: Surfing, Racing, 등대, 해부학",
                       help="기획안 전체를 관통하는 비유적 표현을 입력하면 카피와 시각적 디렉션에 반영됩니다.")
    st.session_state.metaphor = mt

    # [v8] 기획 앵글 — 랜덤 문구 룰렛 대신 MD가 구조를 고름
    angle_opts = list(PAGE_ANGLES.keys())
    if st.session_state.get("page_angle") not in angle_opts:
        st.session_state.page_angle = angle_opts[0]
    st.session_state.page_angle = st.selectbox("기획 앵글", angle_opts,
        index=angle_opts.index(st.session_state.page_angle),
        help="페이지 전체의 설득 구조를 정합니다. '자동'이면 AI가 강좌 성격에 맞게 고릅니다.")

    # [v8] 기준 수능 · 시즌 — 날짜는 코드가 계산하고 AI는 지어내지 않음
    st.markdown('<div class="sec-hdr">🗓 기준 수능 · 시즌</div>', unsafe_allow_html=True)
    _auto_year = default_target_year()
    _years = sorted(set(list(SUNEUNG_SCHEDULE.keys()) + [_auto_year, _auto_year + 1]))
    if not st.session_state.get("target_year"):
        st.session_state.target_year = _auto_year
    def _yr_label(y):
        ex, est = exam_date_for(y)
        return f"{y}학년도 ({ex.year}.{ex.month:02d}.{ex.day:02d}{' 추정' if est else ''})"
    st.session_state.target_year = st.selectbox("기준 수능", _years,
        index=_years.index(st.session_state.target_year) if st.session_state.target_year in _years else 0,
        format_func=_yr_label, label_visibility="collapsed")
    _ss = get_season()
    st.caption(f"오늘 {_ss['today'].month}/{_ss['today'].day} 기준 → **{_ss['label']}** · 수능까지 {_ss['days']}일")
    if _ss["dday_possible"]:
        st.session_state.allow_dday = st.checkbox(f"문구에 D-day 숫자 사용 (D-{_ss['days']})",
                                                  value=st.session_state.get("allow_dday", False))
    else:
        st.session_state.allow_dday = False
        st.caption("D-day 숫자는 수능 100일 이내 + 공식 일정일 때만 켤 수 있습니다.")

    if st.session_state.purpose_type == "이벤트":
        st.session_state.event_info = st.text_area("이벤트 일정·조건 (AI가 이 값만 사용)",
            value=st.session_state.get("event_info", ""), height=80,
            placeholder="예: 기간 2026.12.01(화)~12.21(월) / 대상 KISSAVE 수강생 / 발표 12.28(월) 공지사항 / 경품 스타벅스 30명")

    st.markdown('<div class="sec-hdr">🎯 수강 대상</div>', unsafe_allow_html=True)
    tgt = st.radio("대상", ["고3·N수","고1·2 — 기초 완성"], horizontal=True, label_visibility="collapsed")
    st.session_state.target = tgt
    st.divider()

    # 섹션 ON/OFF
    st.markdown('<div class="sec-hdr">📑 섹션 ON/OFF</div>', unsafe_allow_html=True)
    # 섹션 순서 및 ON/OFF (체크박스 대신 멀티셀렉트 사용)
    default_secs = PURPOSE_SECTIONS[st.session_state.purpose_type]
    
    st.session_state.active_sections = st.multiselect(
        "표시할 섹션을 원하는 순서대로 고르세요",
        options=list(SEC_LABELS.keys()),
        default=default_secs,
        format_func=lambda x: SEC_LABELS.get(x, x)
    )

    st.markdown("---")
    csec_on = st.checkbox("✏️ 기타 섹션 추가", value=st.session_state.custom_section_on, key="chk_cs")
    st.session_state.custom_section_on = csec_on
    if csec_on:
        if "custom_section" not in st.session_state.active_sections:
            st.session_state.active_sections.append("custom_section")
        ct_in = st.text_input("섹션 주제", value=st.session_state.custom_section_topic,
                              placeholder="예: 수강평 이벤트, 공지사항",
                              label_visibility="collapsed", key="cs_topic")
        st.session_state.custom_section_topic = ct_in
        if st.button("✦ AI로 섹션 생성", use_container_width=True, key="gen_cs"):
            if not ct_in.strip(): st.warning("주제를 입력해주세요")
            elif not st.session_state.api_key: st.warning("API 키 필요")
            else:
                with st.spinner(f"'{ct_in}' 섹션 생성 중..."):
                    try:
                        r = gen_custom_sec(ct_in)
                        if st.session_state.custom_copy is None:
                            st.session_state.custom_copy = {}
                        st.session_state.custom_copy["custom_section_data"] = r
                        st.success(f"✓ '{r.get('title','섹션')}' 생성됨!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"실패: {e}")
    else:
        if "custom_section" in st.session_state.active_sections:
            st.session_state.active_sections.remove("custom_section")

    # [v8] 유의사항 · 표시 옵션
    with st.expander("📄 유의사항 · 표시 옵션", expanded=False):
        st.session_state.notice_text = st.text_area("유의사항 (한 줄에 한 항목)",
            value=st.session_state.get("notice_text") or DEFAULT_NOTICE, height=140)
        st.session_state.fx_on = st.checkbox("배경 효과 사용 (파티클·글리치·필름 그레인)",
            value=st.session_state.get("fx_on", False),
            help="실무 페이지에서는 끄는 것을 권장합니다. 텍스트 가독성과 로딩 속도가 좋아집니다.")

# ══════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════
# [v11] 섹션은 항상 정해진 흐름대로 정렬 (나중에 추가한 섹션이 유의사항 뒤에 붙던 문제)
SECTION_CANON = ["banner", "fest_hero", "why", "intro", "course_intro", "video", "curriculum", "target",
                 "instructor_philosophy", "reviews", "textbook_sale", "event_overview", "event_benefits",
                 "event_deadline", "fest_lineup", "fest_benefits", "faq", "custom_section", "cta", "fest_cta", "notice"]
ordered = sorted([s for s in st.session_state.active_sections if s in SECTION_CANON], key=SECTION_CANON.index)
if st.session_state.custom_section_on and "custom_section" not in ordered:
    if st.session_state.custom_copy and st.session_state.custom_copy.get("custom_section_data"):
        ordered.append("custom_section")

final_html = build_html(ordered)
T_now = get_theme()

L, R = st.columns([1, 3], gap="large")

with L:
    st.markdown("### ✍️ AI 문구 생성")
    st.caption(PURPOSE_HINTS[st.session_state.purpose_type])
    ph_map = {
        "신규 커리큘럼": "예: 2028 신규 런칭. 독해 논리 기본서. 개념→기출→적용 4단계, 노베이스~3등급 대상. 교재 2권 구성. 문장을 '번역'하던 습관을 '논리'로 바꾸는 게 핵심.",
        "이벤트":       "예: 6월 모의고사 대비 특강. 3주 한정 수강료 할인.",
        "기획전":       "예: 2026 영어 기획전. 독해·EBS·어법·파이널 4인 강사 통합.",
    }
    ctx = st.text_area("페이지 맥락", height=100,
                       placeholder=ph_map.get(st.session_state.purpose_type,"맥락 입력"),
                       help="강사 정보 검색 후 생성하면 더 정확한 문구가 나옵니다.")

    if st.button(f"✦ {st.session_state.purpose_type} 문구 AI 생성",
                 type="primary", use_container_width=True):
        if not ctx.strip():
            st.warning("페이지 맥락을 입력해주세요")
        elif not st.session_state.api_key:
            st.warning("API 키를 먼저 입력해주세요")
        else:
            # 활성 섹션 수에 따라 진행 표시
            active = st.session_state.active_sections
            ptype  = st.session_state.purpose_type

            # 목적별로 gen_copy가 커버하는 섹션과 개별 생성할 섹션 구분
            COPY_COVERS = {
                "신규 커리큘럼": ["banner","intro","why","curriculum","target","reviews","faq","cta","video"],
                "이벤트":       ["banner","event_overview","event_benefits","event_deadline","reviews","cta"],
                "기획전":       ["fest_hero","fest_lineup","fest_benefits","fest_cta"],
            }
            covered     = set(COPY_COVERS.get(ptype, []))
            NO_AI = {"custom_section", "notice", "course_intro", "textbook_sale", "instructor_philosophy"}  # 입력 기반/AI 불필요
            extra_secs  = [s for s in active if s not in covered and s not in NO_AI]
            total_steps = 1 + len(extra_secs)

            prog   = st.progress(0)
            status = st.empty()

            try:
                # 1단계: gen_copy로 메인 문구 생성 (톤+맥락 반영)
                status.info(f"✍️ 전체 문구 생성 중... (1/{total_steps})")
                st.session_state["_last_ctx"] = ctx
                r = gen_copy(ctx, ptype,
                             st.session_state.target, st.session_state.purpose_label)
                st.session_state.custom_copy = r
                prog.progress(int(1 / total_steps * 100))

                # 2단계: gen_copy가 커버 못 하는 활성 섹션 개별 생성
                for i, sid in enumerate(extra_secs):
                    label = SEC_LABELS.get(sid, sid)
                    status.info(f"✍️ {label} 섹션 생성 중... ({i+2}/{total_steps})")
                    try:
                        sec_r = gen_section(sid)
                        st.session_state.custom_copy.update(sec_r)
                    except Exception:
                        pass
                    prog.progress(int((i + 2) / total_steps * 100))

                prog.progress(100)
                status.empty()
                prog.empty()
                st.session_state.preview_key = st.session_state.get("preview_key", 0) + 1
                import copy, datetime
                snapshot = {
                    "time": datetime.datetime.now().strftime("%H:%M"),
                    "tone": st.session_state.copy_tone,
                    "concept": st.session_state.concept,
                    "copy": copy.deepcopy(st.session_state.custom_copy),
                    "label": st.session_state.purpose_label[:10],
                }
                hist = st.session_state.history or []
                hist.insert(0, snapshot)
                st.session_state.history = hist[:5]
                st.success(f"✓ 전체 {len(active)}개 섹션 문구 생성 완료!")
                warns = validate_copy(st.session_state.custom_copy)
                for w in warns:
                    st.warning(w)
                st.rerun() # <--- 화면을 즉시 새로고침하는 마법의 주문!

            except Exception as e:
                prog.empty()
                status.empty()
                st.error(f"생성 실패: {e}")

    if st.session_state.custom_copy:
        st.success("✓ AI 문구 적용됨", icon="✅")
        if st.session_state.get("_last_model"):
            _model_quality_note()
            if st.session_state.get("_last_model_errors"):
                with st.expander("앞 순위 모델이 실패한 이유", expanded=False):
                    for _e in st.session_state["_last_model_errors"]:
                        st.caption(_e)
        if st.button("✕ 문구 초기화", use_container_width=True):
            st.session_state.custom_copy = None
            st.rerun()

    st.divider()

    st.markdown("### 🎲 섹션별 문구 재생성")
    st.caption("클릭 시 해당 섹션 문구만 새롭게 교체됩니다")

    SEC_SHORT = {
    'banner':'배너', 'intro':'강좌소개', 'why':'수강이유', 'curriculum':'커리큘럼',
    'target':'수강대상', 'reviews':'수강평', 'faq':'FAQ', 'cta':'신청버튼',
    'video':'영상', 'before_after':'전후비교', 'method':'학습법', 'package':'구성안내',
    'event_overview':'이벤트개요', 'event_benefits':'이벤트혜택', 'event_deadline':'마감안내',
    'fest_hero':'기획전히어로', 'fest_lineup':'강사라인업', 'fest_benefits':'기획전혜택',
    'fest_cta':'기획전신청',
    'grade_stats':'학습효과', 'instructor_philosophy':'강사철학',
    'course_intro':'강좌소개2', 'textbook_sale':'교재소개',
}
    regen_secs = [s for s in ordered if s in SEC_LABELS and s not in ('custom_section', 'notice')]
    if regen_secs and st.session_state.api_key:
        # [v12] 버튼 4열 → 글자가 잘리던 문제. 섹션 선택 + 버튼 1개 방식으로 변경
        rc1, rc2 = st.columns([3, 2])
        sid = rc1.selectbox("다시 쓸 섹션", regen_secs, format_func=lambda x: SEC_LABELS.get(x, x),
                            label_visibility="collapsed", key="regen_pick")
        if rc2.button("↺ 다시 쓰기", key="regen_go", use_container_width=True):
            label = SEC_SHORT.get(sid, sid)
            with st.spinner(f"{label} 재생성..."):
                try:
                    r = gen_section(sid)
                    if st.session_state.custom_copy is None:
                        st.session_state.custom_copy = {}
                    st.session_state.custom_copy.update(r)
                    st.session_state.preview_key = st.session_state.get("preview_key", 0) + 1
                    st.rerun()
                except Exception as e:
                    st.error(f"실패: {e}")
    elif not st.session_state.api_key:
        st.caption("API 키를 입력하면 활성화됩니다.")
    st.divider()

    # 문구 직접 편집 — 섹션별 개별 필드 즉시 반영
    st.markdown("### ✏️ 문구 직접 편집")
    if st.session_state.custom_copy:
        cp = st.session_state.custom_copy

        # 편집 가능한 섹션 목록 동적 구성
        edit_sections = []
        pt = st.session_state.purpose_type
        if pt == "신규 커리큘럼":
            edit_sections = [
                ("🏠 배너", [
                    ("text_input","상단 라벨","bannerSub"),
                    ("text_input","킥커 (워드마크 위 한 줄)","bannerKicker"),
                    ("text_input","워드마크 (강좌명)","bannerTitle"),
                    ("text_area","설명","bannerLead"),
                    ("text_input","버튼 텍스트","ctaCopy"),
                    ("text_input","영문 슬로건","brandTagline"),
                ]),
                ("💡 문제 제기", [
                    ("text_input","eyebrow","whyEyebrow"),
                    ("text_input","헤드라인","whyTitle"),
                    ("text_input","서브카피","whySub"),
                ]),
                ("📖 강좌의 정체", [
                    ("text_input","eyebrow","introEyebrow"),
                    ("text_input","선언 문장","introTitle"),
                    ("text_area","설명","introDesc"),
                    ("text_input","한 줄 포지션","introBio"),
                ]),
                ("📚 커리큘럼", [
                    ("text_input","헤드라인","curriculumTitle"),
                    ("text_input","서브카피","curriculumSub"),
                ]),
                ("📣 CTA", [
                    ("text_input","헤드라인","ctaTitle"),
                    ("text_input","서브카피","ctaSub"),
                    ("text_input","버튼 텍스트","ctaCopy"),
                    ("text_input","라벨","ctaBadge"),
                ]),
            ]
        elif pt == "이벤트":
            edit_sections = [
                ("🏠 배너", [
                    ("text_input","메인 제목","bannerTitle"),
                    ("text_area","리드 문구","bannerLead"),
                ]),
                ("📅 이벤트 개요", [
                    ("text_input","이벤트 제목","eventTitle"),
                    ("text_area","이벤트 설명","eventDesc"),
                ]),
                ("⏰ 마감 안내", [
                    ("text_input","마감 제목","deadlineTitle"),
                    ("text_area","마감 메시지","deadlineMsg"),
                ]),
                ("📣 CTA", [
                    ("text_input","버튼 텍스트","ctaCopy"),
                ]),
            ]
        elif pt == "기획전":
            edit_sections = [
                ("🏆 히어로", [
                    ("text_input","히어로 제목","festHeroTitle"),
                    ("text_input","서브 카피","festHeroCopy"),
                    ("text_area","설명","festHeroSub"),
                ]),
                ("📣 기획전 CTA", [
                    ("text_input","CTA 제목","festCtaTitle"),
                    ("text_area","서브문구","festCtaSub"),
                ]),
            ]

        st.caption("💡 헤드라인에서 [[단어]]처럼 감싸면 그 단어만 포인트 컬러로 강조됩니다.")
        for sec_label, fields in edit_sections:
            with st.expander(sec_label, expanded=False):
                changed = {}
                for ftype, flabel, fkey in fields:
                    cur_val = cp.get(fkey,"")
                    wkey = f"ed_{fkey}"
                    if ftype == "text_area":
                        val = st.text_area(flabel, value=cur_val, height=72, key=f"ed_{sec_label}_{fkey}")
                    else:
                        val = st.text_input(flabel, value=cur_val, key=f"ed_{sec_label}_{fkey}")
                    if val != cur_val:
                        changed[fkey] = val
                if changed:
                    if st.button("✓ 적용", key=f"apply_{sec_label}_btn"):
                        st.session_state.custom_copy.update(changed)
                        st.rerun()
        # [v8] 수강평은 반드시 실제 후기로 교체 (AI 예시 후기를 그대로 게시하지 않도록)
        with st.expander("⭐ 수강평 (실제 후기로 교체)", expanded=bool(cp.get("_reviews_sample"))):
            st.caption("한 줄에 하나씩 `후기 내용 | 이름(마스킹) | 뱃지` 형식으로 붙여넣으세요.")
            cur_rv = "\n".join(" | ".join(str(x) for x in (list(r) + ["", ""])[:3])
                                for r in (cp.get("reviews") or []) if isinstance(r, (list, tuple)))
            new_rv = st.text_area("수강평", value=cur_rv, height=140, label_visibility="collapsed", key="ed_reviews")
            if st.button("✓ 실제 후기로 적용", key="apply_reviews"):
                rows = []
                for line in new_rv.splitlines():
                    if line.strip():
                        p = [x.strip() for x in line.split("|")] + ["", ""]
                        rows.append(p[:3])
                st.session_state.custom_copy["reviews"] = rows
                st.session_state.custom_copy["_reviews_sample"] = False
                st.rerun()
    else:
        st.caption("💡 AI로 문구를 먼저 생성하면 여기서 항목별로 수정할 수 있습니다.")

    st.divider()

    # HTML 내보내기
    if st.session_state.history:
        st.markdown("### 🕐 생성 히스토리")
        st.caption("클릭하면 해당 버전으로 복원됩니다")
        for i, snap in enumerate(st.session_state.history):
            col_h, col_btn = st.columns([3, 1])
            with col_h:
                st.markdown(f"**{snap['time']}** · {snap['tone']} · `{snap['label']}`")
            with col_btn:
                if st.button("복원", key=f"hist_{i}", use_container_width=True):
                    st.session_state.custom_copy = snap["copy"]
                    st.session_state.copy_tone   = snap["tone"]
                    st.session_state.concept     = snap["concept"]
                    st.session_state.preview_key = st.session_state.get("preview_key", 0) + 1
                    st.rerun()
        st.divider()
        st.markdown("### 📋 SB 텍스트 & 디렉션 추출")
    st.caption("스토리보드에 복사/붙여넣기 편하도록 텍스트만 모아 보여줍니다.")
    if st.session_state.custom_copy:
        with st.expander("📝 SB 데이터 전체 보기 및 복사", expanded=False):
            st.info("💡 팁: 아래 텍스트 블록 우측 상단의 '복사' 아이콘을 누르면 전체 내용을 SB로 가져갈 수 있습니다.")
            
            # JSON을 기획자가 읽기 편한 텍스트로 변환하여 출력
            sb_text = ""
            cp_data = st.session_state.custom_copy
            
            if "bannerTitle" in cp_data:
                sb_text += f"[메인 배너 (Hero)]\n"
                sb_text += f"• 서브: {cp_data.get('bannerSub', '')}\n"
                sb_text += f"• 메인 카피: {cp_data.get('bannerTitle', '')}\n"
                sb_text += f"• 리드 카피: {cp_data.get('bannerLead', '')}\n"
                if cp_data.get('bannerVisual'):
                    sb_text += f"🎥 Visual Directing: {cp_data.get('bannerVisual')}\n"
                sb_text += "\n"
                
            if "introTitle" in cp_data:
                sb_text += f"[강사 소개 (Intro)]\n"
                sb_text += f"• 제목: {cp_data.get('introTitle', '')}\n"
                sb_text += f"• 본문: {cp_data.get('introDesc', '')}\n"
                if cp_data.get('introVisual'):
                    sb_text += f"🎥 Visual Directing: {cp_data.get('introVisual')}\n"
                sb_text += "\n"
                
            if "whyReasons" in cp_data:
                sb_text += f"[수강 이유 (Why)]\n"
                sb_text += f"• 제목: {cp_data.get('whyTitle', '')} / {cp_data.get('whySub', '')}\n"
                if cp_data.get('whyVisual'):
                    sb_text += f"🎥 Visual Directing: {cp_data.get('whyVisual')}\n"
                for r in cp_data.get("whyReasons", []):
                    if len(r) >= 3:
                        sb_text += f"  - [{r[0]}] {r[1]}: {r[2]}\n"
                sb_text += "\n"
                
            # 나머지 데이터는 그대로 출력
            sb_text += "[기타 데이터]\n"
            import json
            other_data = {k:v for k,v in cp_data.items() if k not in ["bannerTitle","bannerSub","bannerLead","bannerVisual","introTitle","introDesc","introVisual","whyTitle","whySub","whyReasons","whyVisual"]}
            sb_text += json.dumps(other_data, ensure_ascii=False, indent=2)

            st.code(sb_text, language="markdown")
    # SB 시트 출력
    st.markdown("### 📋 SB 시트 출력")
    if st.session_state.custom_copy and ordered:
        if st.button("📋 SB 시트 생성", use_container_width=True, key="gen_sb_sheet"):
            sb_md = generate_sb_sheet(st.session_state.custom_copy, ordered)
            st.session_state["_sb_sheet"] = sb_md

        if st.session_state.get("_sb_sheet"):
            st.download_button(
                "📥 SB 마크다운 다운로드",
                data=st.session_state["_sb_sheet"].encode("utf-8"),
                file_name=f"SB_{st.session_state.purpose_label or '페이지'}.md",
                mime="text/markdown",
                use_container_width=True,
                key="dl_sb"
            )
            with st.expander("미리보기", expanded=False):
                st.markdown(st.session_state["_sb_sheet"])
    else:
        st.caption("AI 문구 생성 후 활성화됩니다")

    st.divider()
    
    st.markdown("### 📥 HTML 내보내기")
    cn = (st.session_state.custom_theme.get("name","custom")
          if st.session_state.concept=="custom" and st.session_state.custom_theme
          else st.session_state.concept)
    st.download_button(
        "📥 HTML 파일 다운로드",
        data=build_html(ordered, exporting=True).encode("utf-8"),
        file_name=f"{st.session_state.instructor_name or 'page'}_{st.session_state.subject}_{cn}.html",
        mime="text/html",
        use_container_width=True,
    )

    # ── 실무 활용 팁 ──────────────────────────────
    with st.expander("💡 실무 활용 & 추가 기능 안내", expanded=False):
        st.markdown("""
**지금 바로 쓸 수 있는 팁**

🔗 **URL 배포**: HTML 다운로드 → Notion / Carrd / GitHub Pages에 업로드하면 바로 공유 가능

📱 **카카오톡 공유**: 대성마이맥 수강 신청 링크를 `href="#"` 부분에 실제 URL로 교체

🖼 **배경 이미지 교체**: '배경 이미지 업로드' 기능으로 실제 강의 사진 사용 권장

✏️ **문구 직접 편집**: 배너·소개 섹션은 아래 '문구 직접 편집' 패널에서 수동 수정 가능

---

**추가하면 좋을 기능 (요청 시 구현 가능)**

| 기능 | 설명 |
|------|------|
| 📊 A/B 테스트 모드 | 2개 버전 문구를 동시 생성해 비교 |
| 🌐 OG 태그 자동 생성 | SNS 공유 시 미리보기 이미지·제목 자동 세팅 |
| 📅 마감일 직접 입력 | 카운트다운 타이머 날짜 수동 설정 |
| 🎞 영상 히어로 | 배경을 MP4/YouTube 영상으로 교체 |
| 🔔 네이버폼 연동 | 수강신청 폼을 CTA 버튼에 직접 임베드 |
| 💬 카카오 채널 위젯 | 우하단 플로팅 카카오 문의 버튼 삽입 |
| 📈 Google Analytics | UA/GA4 트래킹 코드 자동 삽입 |
""")


with R:
    st.markdown("### 👁 실시간 미리보기")
    
    # 모바일/PC 전환 토글 버튼 만들기
    view_mode = st.radio("화면 크기", ["💻 PC 화면", "📱 모바일 화면"], horizontal=True)
    
    preview_width = 400 if view_mode == "📱 모바일 화면" else None

    td = (st.session_state.custom_theme.get("name", "AI 커스텀")
          if st.session_state.concept == "custom" and st.session_state.custom_theme
          else THEMES.get(st.session_state.concept, {}).get("label", ""))

    col_info1, col_info2, col_info3, col_ref = st.columns([2, 2, 2, 1])
    with col_info1: st.metric("컨셉", td)
    with col_info2: st.metric("히어로", T_now.get("heroStyle", "—"))
    with col_info3: st.metric("섹션 수", len(ordered))
    with col_ref:
        if st.button("🔄", key="refresh_preview", help="미리보기 새로고침"):
            st.session_state.preview_key = st.session_state.get("preview_key", 0) + 1
            st.rerun()

    if "preview_large" not in st.session_state:
        st.session_state.preview_large = False

    if st.button("🔍 미리보기 크게/작게 전환", use_container_width=True):
        st.session_state.preview_large = not st.session_state.preview_large
        st.rerun()

    preview_height = 1400 if st.session_state.preview_large else 700
    # [v8] Streamlit 최신 버전은 components.html이 폐기 예정 → st.iframe 우선 사용
    if hasattr(st, "iframe"):
        st.iframe(final_html, height=preview_height, width=preview_width or "stretch")
    else:
        import streamlit.components.v1 as components
        components.html(final_html, height=preview_height, width=preview_width, scrolling=True)
