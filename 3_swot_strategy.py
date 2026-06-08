import streamlit as st
from data import SWOT, KEY_NUMBERS

st.set_page_config(page_title="강점·SWOT | 신한은행 스터디", page_icon="⚡", layout="wide")

st.markdown("# ⚡ 강점·SWOT 분석")
st.markdown("면접 차별화 포인트 · 핵심 수치 암기")
st.divider()

# SWOT
st.markdown("## 📊 SWOT 분석")
col1, col2 = st.columns(2)
with col1:
    with st.container(border=True):
        st.markdown("### 💪 Strengths (강점)")
        for item in SWOT["strengths"]:
            st.markdown(f"✅ {item}")
with col2:
    with st.container(border=True):
        st.markdown("### ⚠️ Weaknesses (약점)")
        for item in SWOT["weaknesses"]:
            st.markdown(f"❗ {item}")

col3, col4 = st.columns(2)
with col3:
    with st.container(border=True):
        st.markdown("### 🌟 Opportunities (기회)")
        for item in SWOT["opportunities"]:
            st.markdown(f"🚀 {item}")
with col4:
    with st.container(border=True):
        st.markdown("### 🔥 Threats (위협)")
        for item in SWOT["threats"]:
            st.markdown(f"⚡ {item}")

st.divider()

# 핵심 수치
st.markdown("## 🔢 반드시 외워야 할 핵심 수치")
st.caption("면접에서 수치를 언급하면 바로 차별화됩니다")
rows = [KEY_NUMBERS[i:i+4] for i in range(0, len(KEY_NUMBERS), 4)]
for row in rows:
    cols = st.columns(4)
    for j, num in enumerate(row):
        with cols[j]:
            with st.container(border=True):
                st.metric(num["label"], num["value"])
                st.caption(num["desc"])

st.divider()

# 면접 전략
st.markdown("## 🎯 면접 차별화 포인트")

with st.container(border=True):
    st.markdown("### ✈️ 에어부산 경험 → 신한은행 연결 전략")
    strategies = [
        ("고객 접점 경험", "공항서비스 최전선 고객 응대 → 신한의 '더 쉽고 편안한 은행' 비전과 직결"),
        ("돌발상황 대응", "지연·결항 상황 즉각 처리 = 은행 업무 민원·이슈 처리 역량으로 연결"),
        ("다국적 고객 응대", "외국인 탑승객 응대 경험 → 신한 '외국인 고객 스쿼드', 글로벌 전략 연결"),
        ("디지털 서비스 이해", "항공 앱·체크인 시스템 경험 → SOL앱, 디지로그 브랜치 이해도 연결"),
    ]
    for title, desc in strategies:
        col_a, col_b = st.columns([1, 3])
        with col_a:
            st.markdown(f"**🔗 {title}**")
        with col_b:
            st.markdown(desc)
        st.markdown("---")

with st.container(border=True):
    st.markdown("### 💡 다른 지원자와 차별화되는 답변 원칙")
    tips = [
        ('❌ "신한은행은 좋은 은행이다"', '✅ SOL 2,100만명, BaaS +622% 등 구체적 수치로 말하기'),
        ('❌ "열심히 하겠다"', '✅ 신한 3대 핵심가치(바르게·빠르게·다르게)와 본인 경험 연결'),
        ('❌ 약점을 그냥 말하기', '✅ 약점 인지 → 현재 대응 전략 언급 → 긍정적 전망으로 마무리'),
        ('❌ "AI가 중요하다"', '✅ AI브랜치·CBDC 프로젝트 한강·BaaS 구체 사례 직접 언급'),
        ('❌ "디지털화가 중요하다"', '✅ The NEXT 프로젝트 3,000억 투자·응답속도 6배 향상 언급'),
    ]
    for bad, good in tips:
        col_a, col_b = st.columns(2)
        col_a.error(bad)
        col_b.success(good)

st.divider()
st.markdown("## 📝 면접 예상 Q&A")
qnas = [
    (
        "신한은행에 지원한 이유는?",
        "단순 '1등 은행'이 아닌 구체적 사례 연결\n\n"
        "예) '땡겨요·BaaS 등 비금융 플랫폼으로 사업 영역을 확장하며 금융으로 세상을 이롭게 한다는 미션을 실현하는 유일한 은행입니다. "
        "에어부산 공항서비스에서 고객 접점의 중요성을 체감했고, 신한의 디지로그 브랜치처럼 디지털과 아날로그를 융합한 고객 경험을 만들고 싶습니다.'"
    ),
    (
        "신한은행 핵심가치(바르게·빠르게·다르게) 중 본인과 가장 맞는 것은?",
        "에어부산 경험으로 구체화\n\n"
        "• 바르게 → 항공 서비스 현장에서 규정과 안전을 기준으로 판단했던 경험\n"
        "• 빠르게 → 돌발상황(지연·탑승 이슈) 시 즉각 대응했던 경험\n"
        "• 다르게 → 고객 불만을 창의적 방식으로 해결했던 경험"
    ),
    (
        "신한은행의 약점을 알고 있나요?",
        "약점 인지 → 대응 전략 → 긍정 전망 순서로\n\n"
        "예) 'NIM이 4대 은행 중 상대적으로 낮고 이자수익 의존도가 높다는 점은 약점입니다. "
        "그러나 BaaS를 1년 만에 97개사로 622% 성장시키고, 땡겨요·더존비즈온 합작법인으로 비이자수익을 적극 다각화하고 있어 "
        "이 약점을 가장 빠르게 극복하고 있는 은행이라고 생각합니다.'"
    ),
    (
        "10년 후 어떤 전문가로 성장하고 싶나요?",
        "구체적 직무 방향 + 입사 후 역량 개발 계획\n\n"
        "예) '고객과의 신뢰 구축에 흥미를 느껴 PB(Private Banker)로 성장하고 싶습니다. "
        "신한 Premier의 1:1 포트폴리오 관리 시스템을 활용해 고객 종합자산관리 전문가로 성장하겠습니다. "
        "이를 위해 입사 후 WM 역량과 디지털 금융 이해도를 단계적으로 개발할 계획입니다.'"
    ),
]
for q, a in qnas:
    with st.expander(f"Q. {q}"):
        st.markdown(a)
