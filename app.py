import streamlit as st
import time

# ── 페이지 기본 설정 ──────────────────────────────────────────
st.set_page_config(
    page_title="AI 비즈니스 인사이트 요약 도구",
    page_icon="📊",
    layout="wide",
)

# ── 커스텀 CSS ────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&family=Space+Mono:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}

/* 배경 */
.stApp {
    background: #0d0f14;
    color: #e8eaf0;
}

/* 헤더 영역 */
.hero-header {
    text-align: center;
    padding: 2.5rem 0 1.5rem;
    border-bottom: 1px solid #1e2230;
    margin-bottom: 2rem;
}
.hero-header h1 {
    font-family: 'Space Mono', monospace;
    font-size: 1.8rem;
    color: #7cf0c8;
    letter-spacing: -0.5px;
    margin-bottom: 0.3rem;
}
.hero-header p {
    color: #6b7280;
    font-size: 0.9rem;
    font-weight: 300;
}

/* 입력 레이블 */
.input-label {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: #7cf0c8;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}

/* 텍스트 입력 박스 */
.stTextInput > div > div > input,
.stTextArea textarea {
    background: #141720 !important;
    border: 1px solid #1e2230 !important;
    border-radius: 8px !important;
    color: #e8eaf0 !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-size: 0.92rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus,
.stTextArea textarea:focus {
    border-color: #7cf0c8 !important;
    box-shadow: 0 0 0 2px rgba(124, 240, 200, 0.08) !important;
}

/* 분석하기 버튼 */
div.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #7cf0c8 0%, #38c9a0 100%);
    color: #0d0f14;
    font-family: 'Space Mono', monospace;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: 1px;
    border: none;
    border-radius: 8px;
    padding: 0.75rem 2rem;
    cursor: pointer;
    transition: opacity 0.2s, transform 0.1s;
    margin-top: 0.5rem;
}
div.stButton > button:hover {
    opacity: 0.88;
    transform: translateY(-1px);
}
div.stButton > button:active {
    transform: translateY(0);
}

/* 결과 카드 공통 */
.result-card {
    background: #141720;
    border: 1px solid #1e2230;
    border-radius: 12px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 3px; height: 100%;
    border-radius: 12px 0 0 12px;
}
.card-summary::before   { background: #7cf0c8; }
.card-keywords::before  { background: #7eb8f7; }
.card-insights::before  { background: #c9a7f5; }

.card-title {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 2px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 1rem;
}
.card-summary   .card-title { color: #7cf0c8; }
.card-keywords  .card-title { color: #7eb8f7; }
.card-insights  .card-title { color: #c9a7f5; }

/* 요약 줄 */
.summary-line {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    margin-bottom: 0.65rem;
    font-size: 0.93rem;
    line-height: 1.6;
    color: #cdd0dc;
}
.summary-num {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    color: #7cf0c8;
    background: rgba(124,240,200,0.1);
    border-radius: 4px;
    padding: 1px 6px;
    flex-shrink: 0;
    margin-top: 3px;
}

/* 키워드 뱃지 */
.keyword-wrap { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.keyword-badge {
    background: rgba(126, 184, 247, 0.12);
    color: #7eb8f7;
    border: 1px solid rgba(126, 184, 247, 0.25);
    border-radius: 20px;
    padding: 0.3rem 0.85rem;
    font-size: 0.83rem;
    font-weight: 500;
}

/* 시사점 항목 */
.insight-item {
    background: rgba(201,167,245,0.06);
    border-left: 2px solid #c9a7f5;
    padding: 0.6rem 0.9rem;
    border-radius: 0 6px 6px 0;
    margin-bottom: 0.6rem;
    font-size: 0.9rem;
    color: #cdd0dc;
    line-height: 1.6;
}

/* 스피너 오버라이드 */
.stSpinner > div { border-top-color: #7cf0c8 !important; }

/* Streamlit 기본 여백 제거 */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0 !important; }

/* API 키 입력 토글 */
.api-section {
    background: #141720;
    border: 1px solid #1e2230;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-bottom: 1.5rem;
}
</style>
""", unsafe_allow_html=True)


# ── 헤더 ─────────────────────────────────────────────────────
st.markdown("""
<div class="hero-header">
    <h1>📊 AI BUSINESS INSIGHT</h1>
    <p>AX 컨설턴트를 위한 기사 분석 · 인사이트 요약 도구</p>
</div>
""", unsafe_allow_html=True)


# ── 더미 데이터 ───────────────────────────────────────────────
DUMMY_RESULT = {
    "summary": [
        "삼성전자는 AI 반도체 수요 급증에 대응하기 위해 국내 평택 캠퍼스에 2조 원 규모의 신규 생산 라인 증설을 공식 발표하였다.",
        "이번 투자는 HBM(고대역폭 메모리) 및 온디바이스 AI 칩 생산 역량을 2026년까지 현재 대비 40% 확대하는 것을 목표로 한다.",
        "글로벌 AI 인프라 경쟁이 심화되는 가운데, 삼성전자는 엔비디아·AMD 등 주요 고객사와의 장기 공급 계약 체결을 병행 추진 중이다.",
    ],
    "keywords": [
        "AI 반도체", "HBM", "설비 투자(CAPEX)", "온디바이스 AI",
        "공급망 다변화", "파운드리 경쟁력", "전략적 제휴",
    ],
    "insights": [
        "국내 AI 반도체 생태계 강화 기회 — 삼성전자의 대규모 투자는 소재·장비·설계 분야 협력사에 동반 성장 기회를 제공하므로, 벨류체인 내 포지셔닝 재점검이 필요합니다.",
        "HBM 시장 선점 전략 수립 시급 — SK하이닉스가 선도하는 HBM 시장에서 삼성의 추격이 가시화됨에 따라, 고객사는 공급 다변화 협상력을 활용한 단가 최적화 전략을 검토해야 합니다.",
        "온디바이스 AI 전환 로드맵 조기 수립 권고 — 엣지 디바이스용 AI 칩 공급이 확대되면 클라우드 의존도를 낮춘 온프레미스 AI 도입 비용이 하락하므로, AX 전환 계획에 이를 반영한 단계별 시나리오 설계가 필요합니다.",
    ],
}


# ── LLM 분석 함수 (더미 모드) ─────────────────────────────────
def analyze_article(title: str, body: str) -> dict:
    """
    [더미 모드] 실제 API 호출 없이 하드코딩된 결과를 반환합니다.
    실제 연동 시 아래 주석 처리된 OpenAI 코드를 활성화하세요.

    --- OpenAI 연동 코드 (예시) ---
    from openai import OpenAI
    import json

    client = OpenAI(api_key=api_key)
    system_prompt = "..."  # 프롬프트 작성
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": f"제목: {title}\n본문: {body}"},
        ],
        temperature=0.4,
        max_tokens=1000,
    )
    raw = response.choices[0].message.content.strip()
    return json.loads(raw)
    """
    time.sleep(1.2)  # 실제 API 호출 딜레이 시뮬레이션
    return DUMMY_RESULT


def render_results(result: dict):
    """분석 결과를 카드 UI로 렌더링합니다."""

    # ① 핵심 요약
    summary_lines = "".join([
        f'<div class="summary-line"><span class="summary-num">0{i+1}</span><span>{line}</span></div>'
        for i, line in enumerate(result.get("summary", []))
    ])
    st.markdown(f"""
    <div class="result-card card-summary">
        <div class="card-title">📝 핵심 요약</div>
        {summary_lines}
    </div>
    """, unsafe_allow_html=True)

    # ② 주요 비즈니스 키워드
    badges = "".join([
        f'<span class="keyword-badge">{kw}</span>'
        for kw in result.get("keywords", [])
    ])
    st.markdown(f"""
    <div class="result-card card-keywords">
        <div class="card-title">🔑 주요 비즈니스 키워드</div>
        <div class="keyword-wrap">{badges}</div>
    </div>
    """, unsafe_allow_html=True)

    # ③ 시사점 및 제언
    insight_items = "".join([
        f'<div class="insight-item">{item}</div>'
        for item in result.get("insights", [])
    ])
    st.markdown(f"""
    <div class="result-card card-insights">
        <div class="card-title">💡 시사점 및 제언 (컨설턴트 관점)</div>
        {insight_items}
    </div>
    """, unsafe_allow_html=True)


# ── 사이드바 ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ 설정")
    st.info("🧪 **더미 모드 실행 중**\nAPI 키 없이 하드코딩된 샘플 데이터로 동작합니다.")
    st.markdown("---")
    st.markdown("""
    **사용 방법**
    1. 기사 제목 / 본문 입력
    2. **분석하기** 버튼 클릭

    ---
    **분석 항목**
    - 📝 핵심 요약 (3줄)
    - 🔑 비즈니스 키워드
    - 💡 컨설턴트 시사점

    ---
    **실제 LLM 연동 시**
    `analyze_article()` 함수 내
    주석 처리된 OpenAI 코드를
    활성화하세요.
    """)


# ── 메인 입력 영역 ────────────────────────────────────────────
col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown('<div class="input-label">기사 제목</div>', unsafe_allow_html=True)
    title = st.text_input(
        label="기사 제목",
        placeholder="예) 삼성전자, AI 반도체 신규 라인 2조 투자 발표",
        label_visibility="collapsed",
        key="title_input",
    )

    st.markdown('<div class="input-label" style="margin-top:1rem">기사 본문</div>', unsafe_allow_html=True)
    body = st.text_area(
        label="기사 본문",
        placeholder="분석할 기사 본문을 여기에 붙여넣으세요...",
        height=320,
        label_visibility="collapsed",
        key="body_input",
    )

    analyze_btn = st.button("🔍  분석하기", use_container_width=True)

with col_right:
    st.markdown('<div class="input-label">분석 결과</div>', unsafe_allow_html=True)

    if analyze_btn:
        # 유효성 검사
        if not title.strip():
            st.warning("기사 제목을 입력해주세요.")
        elif not body.strip():
            st.warning("기사 본문을 입력해주세요.")
        else:
            with st.spinner("AI가 기사를 분석하는 중입니다..."):
                try:
                    result = analyze_article(title.strip(), body.strip())
                    st.session_state["last_result"] = result
                except Exception as e:
                    st.error(f"분석 중 오류가 발생했습니다: {e}")

    # 이전 결과 유지 출력
    if "last_result" in st.session_state:
        render_results(st.session_state["last_result"])
    elif not analyze_btn:
        st.markdown("""
        <div style="
            height: 320px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: #3a4055;
            border: 1px dashed #1e2230;
            border-radius: 12px;
            font-size: 0.85rem;
            letter-spacing: 0.5px;
        ">
            <div style="font-size:2rem;margin-bottom:0.8rem">📋</div>
            분석 결과가 여기에 표시됩니다
        </div>
        """, unsafe_allow_html=True)
