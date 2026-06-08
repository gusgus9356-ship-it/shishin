import streamlit as st

st.set_page_config(
    page_title="신한은행 면접 스터디",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 사이드바 네비게이션 직접 구성
with st.sidebar:
    st.markdown("# 🏦 신한은행 스터디")
    st.divider()
    page = st.radio(
        "페이지 선택",
        ["🏠 홈", "🏦 핵심 은행업", "📱 디지털·플랫폼", "⚡ 강점·SWOT"],
        label_visibility="collapsed"
    )

if page == "🏠 홈":
    st.markdown("# 🏦 신한은행 면접 스터디")
    st.markdown("##### 사업 분류 · 강점 · 면접 전략 — 2026 상반기 채용 대비")
    st.divider()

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
            st.metric(lbl, val, sub)

    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**🏦 핵심 은행업**\n\n수신·여신·외환·전자금융\n\n← 사이드바에서 선택")
    with col2:
        st.info("**📱 디지털·플랫폼**\n\nSOL앱·AI브랜치·BaaS·땡겨요\n\n← 사이드바에서 선택")
    with col3:
        st.info("**⚡ 강점·SWOT**\n\nSWOT 분석·핵심수치·면접 전략\n\n← 사이드바에서 선택")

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

elif page == "🏦 핵심 은행업":
    from data import CORE_BANKING

    st.markdown("# 🏦 핵심 은행업 (Core Banking)")
    st.markdown("수신 · 여신 · 외환 · 전자금융 — 신한은행 본업 사업 전체")
    st.divider()

    def render_card_detail(card, prefix):
        st.markdown(f"### {card['icon']} {card['title']}")
        st.info(card["desc"])
        if card.get("stats"):
            cols = st.columns(len(card["stats"]))
            for i, (k, v) in enumerate(card["stats"].items()):
                cols[i].metric(k, v)
        st.markdown("---")
        for section in card["sections"]:
            st.markdown(f"**📌 {section['title']}**")
            for item in section["items"]:
                st.markdown(f"- {item}")
            st.markdown("")
        if st.button("✕ 닫기", key=f"close_{prefix}"):
            del st.session_state[f"open_{prefix}"]
            st.rerun()

    for cat_name, cat_data in CORE_BANKING.items():
        st.markdown(f"## {cat_data['icon']} {cat_name}")
        cols = st.columns(len(cat_data["cards"]))
        for i, card in enumerate(cat_data["cards"]):
            key = f"open_{cat_name}_{i}"
            with cols[i]:
                with st.container(border=True):
                    st.markdown(f"**{card['icon']} {card['title']}**")
                    st.caption(card["summary"])
                    if st.button("자세히 보기 →", key=f"btn_{cat_name}_{i}"):
                        for k in list(st.session_state.keys()):
                            if k.startswith("open_"):
                                del st.session_state[k]
                        st.session_state[key] = True
                        st.rerun()

        for i, card in enumerate(cat_data["cards"]):
            key = f"open_{cat_name}_{i}"
            if st.session_state.get(key):
                with st.container(border=True):
                    render_card_detail(card, key)
        st.divider()

elif page == "📱 디지털·플랫폼":
    from data import DIGITAL_PLATFORM

    st.markdown("# 📱 디지털·플랫폼 사업")
    st.markdown("SOL 앱 생태계 · AI 브랜치 · BaaS · 땡겨요 · 디지털 자산")
    st.divider()

    def render_card_detail(card, prefix):
        st.markdown(f"### {card['icon']} {card['title']}")
        st.info(card["desc"])
        if card.get("stats"):
            cols = st.columns(len(card["stats"]))
            for i, (k, v) in enumerate(card["stats"].items()):
                cols[i].metric(k, v)
        st.markdown("---")
        for section in card["sections"]:
            st.markdown(f"**📌 {section['title']}**")
            for item in section["items"]:
                st.markdown(f"- {item}")
            st.markdown("")
        if st.button("✕ 닫기", key=f"close_{prefix}"):
            del st.session_state[f"open_{prefix}"]
            st.rerun()

    for cat_name, cat_data in DIGITAL_PLATFORM.items():
        st.markdown(f"## 📌 {cat_name}")
        cards = cat_data["cards"]
        cols = st.columns(len(cards))
        for i, card in enumerate(cards):
            key = f"open_{cat_name}_{i}"
            with cols[i]:
                with st.container(border=True):
                    st.markdown(f"**{card['icon']} {card['title']}**")
                    st.caption(card["summary"])
                    if st.button("자세히 보기 →", key=f"dbtn_{cat_name}_{i}"):
                        for k in list(st.session_state.keys()):
                            if k.startswith("open_"):
                                del st.session_state[k]
                        st.session_state[key] = True
                        st.rerun()

        for i, card in enumerate(cards):
            key = f"open_{cat_name}_{i}"
            if st.session_state.get(key):
                with st.container(border=True):
                    render_card_detail(card, key)
        st.divider()

elif page == "⚡ 강점·SWOT":
    from data import SWOT, KEY_NUMBERS

    st.markdown("# ⚡ 강점·SWOT 분석")
    st.markdown("면접 차별화 포인트 · 핵심 수치 암기")
    st.divider()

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
    st.markdown("## 🔢 반드시 외워야 할 핵심 수치")
    rows = [KEY_NUMBERS[i:i+4] for i in range(0, len(KEY_NUMBERS), 4)]
    for row in rows:
        cols = st.columns(4)
        for j, num in enumerate(row):
            with cols[j]:
                with st.container(border=True):
                    st.metric(num["label"], num["value"])
                    st.caption(num["desc"])

    st.divider()
    st.markdown("## 🎯 면접 차별화 포인트")
    with st.container(border=True):
        st.markdown("### ✈️ 에어부산 경험 → 신한은행 연결 전략")
        strategies = [
            ("고객 접점 경험", "공항서비스 최전선 고객 응대 → 신한의 '더 쉽고 편안한 은행' 비전과 직결"),
            ("돌발상황 대응", "지연·결항 상황 즉각 처리 = 은행 민원·이슈 처리 역량으로 연결"),
            ("다국적 고객 응대", "외국인 탑승객 응대 → 신한 외국인 고객 스쿼드·글로벌 전략 연결"),
            ("디지털 서비스 이해", "항공 앱·체크인 시스템 → SOL앱·디지로그 브랜치 이해도 연결"),
        ]
        for title, desc in strategies:
            col_a, col_b = st.columns([1, 3])
            col_a.markdown(f"**🔗 {title}**")
            col_b.markdown(desc)
            st.markdown("---")

    with st.container(border=True):
        st.markdown("### 💡 차별화 답변 원칙")
        tips = [
            ('❌ "신한은행은 좋은 은행이다"', '✅ SOL 2,100만명, BaaS +622% 등 구체 수치 언급'),
            ('❌ "열심히 하겠다"', '✅ 바르게·빠르게·다르게 핵심가치와 본인 경험 연결'),
            ('❌ 약점 그냥 말하기', '✅ 약점 인지 → 대응 전략 → 긍정 전망으로 마무리'),
            ('❌ "AI가 중요하다"', '✅ AI브랜치·CBDC 한강·BaaS 구체 사례 직접 언급'),
        ]
        for bad, good in tips:
            col_a, col_b = st.columns(2)
            col_a.error(bad)
            col_b.success(good)

    st.divider()
    st.markdown("## 📝 면접 예상 Q&A")
    qnas = [
        ("신한은행에 지원한 이유는?",
         "단순 '1등 은행'이 아닌 구체 사례 연결\n\n"
         "예) '땡겨요·BaaS 등 비금융 플랫폼으로 사업 영역을 확장하며 금융으로 세상을 이롭게 한다는 미션을 실현하는 유일한 은행입니다. "
         "에어부산에서 고객 접점의 중요성을 체감했고, 신한의 디지로그 브랜치처럼 디지털과 아날로그를 융합한 고객 경험을 만들고 싶습니다.'"),
        ("핵심가치(바르게·빠르게·다르게) 중 본인과 가장 맞는 것은?",
         "에어부산 경험으로 구체화\n\n"
         "• 바르게 → 규정과 안전을 기준으로 판단했던 경험\n"
         "• 빠르게 → 지연·탑승 이슈 즉각 대응 경험\n"
         "• 다르게 → 고객 불만을 창의적으로 해결했던 경험"),
        ("신한은행의 약점을 알고 있나요?",
         "약점 인지 → 대응 전략 → 긍정 전망\n\n"
         "예) 'NIM이 4대 은행 중 상대적으로 낮고 이자수익 의존도가 높다는 점은 약점입니다. "
         "그러나 BaaS를 1년 만에 97개사로 622% 성장시키고, 땡겨요·더존비즈온 합작법인으로 비이자수익을 적극 다각화하고 있어 "
         "이 약점을 가장 빠르게 극복하고 있는 은행이라 생각합니다.'"),
        ("10년 후 어떤 전문가로 성장하고 싶나요?",
         "구체적 직무 방향 + 역량 개발 계획\n\n"
         "예) '고객과의 신뢰 구축에 흥미를 느껴 PB로 성장하고 싶습니다. "
         "신한 Premier의 1:1 포트폴리오 관리를 활용해 종합자산관리 전문가로 성장하겠습니다.'"),
    ]
    for q, a in qnas:
        with st.expander(f"Q. {q}"):
            st.markdown(a)
