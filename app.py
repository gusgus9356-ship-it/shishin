import streamlit as st

st.set_page_config(
    page_title="신한은행 면접 스터디",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.metric-card {
    background: #f8f9fa;
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    border: 1px solid #e9ecef;
}
.metric-val {
    font-size: 1.6rem;
    font-weight: 700;
    color: #0B3D91;
}
.metric-lbl {
    font-size: 0.85rem;
    color: #666;
    margin-top: 4px;
}
.metric-sub {
    font-size: 0.75rem;
    color: #999;
    margin-top: 2px;
}
.menu-card {
    background: #f0f4ff;
    border-radius: 12px;
    padding: 1.2rem;
    border: 1px solid #d0deff;
    height: 100%;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 🏦 신한은행 면접 스터디")
st.markdown("##### 사업 분류 · 강점 · 면접 전략 — 2026 상반기 채용 대비")
st.divider()

# KPI
c1, c2, c3, c4, c5, c6 = st.columns(6)
kpis = [
    ("총자산", "597조원", "2025년 기준"),
    ("당기순이익", "3.7조원", "2024 사상 최대"),
    ("SOL 이용자", "2,100만명", "슈퍼앱"),
    ("글로벌 네트워크", "163개", "20개국"),
    ("IRP 적립금", "46조원", "업계 1위"),
    ("BaaS 성장률", "+622%", "3사→97사"),
]
for col, (lbl, val, sub) in zip([c1,c2,c3,c4,c5,c6], kpis):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{val}</div>
            <div class="metric-lbl">{lbl}</div>
            <div class="metric-sub">{sub}</div>
        </div>
        """, unsafe_allow_html=True)

st.divider()
st.markdown("### 📚 학습 메뉴 — 사이드바에서 페이지를 선택하세요")

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**🏦 핵심 은행업**\n\n수신·여신·외환·전자금융\n\n카드 클릭 → 세부 내용 팝업")
with col2:
    st.info("**📱 디지털·플랫폼**\n\nSOL앱·AI브랜치·BaaS·땡겨요\n\n카드 클릭 → 세부 내용 팝업")
with col3:
    st.info("**⚡ 강점·SWOT**\n\nSWOT 분석·핵심수치·면접 전략\n\n차별화 포인트 정리")

st.divider()
st.markdown("### 🎯 미션·비전·핵심가치")
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.success("**미션**\n\n금융으로 세상을 이롭게 한다")
with c2:
    st.success("**비전**\n\n더 쉽고 편안한, 더 새로운 은행")
with c3:
    st.success("**핵심가치**\n\n바르게 · 빠르게 · 다르게")
with c4:
    st.success("**인재상**\n\n따뜻한 가슴 · 창의적 · 열정가")
