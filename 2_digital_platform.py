import streamlit as st
from data import DIGITAL_PLATFORM

st.set_page_config(page_title="디지털·플랫폼 | 신한은행 스터디", page_icon="📱", layout="wide")

st.markdown("# 📱 디지털·플랫폼 사업")
st.markdown("SOL 앱 생태계 · AI 브랜치 · BaaS · 땡겨요 · 디지털 자산")
st.divider()

def render_card_detail(card):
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
    if st.button("✕ 닫기", key=f"close_btn_{card['title']}"):
        for k in list(st.session_state.keys()):
            if k.startswith("dopen_"):
                del st.session_state[k]
        st.rerun()

for cat_name, cat_data in DIGITAL_PLATFORM.items():
    st.markdown(f"## 📌 {cat_name}")
    cards = cat_data["cards"]
    cols = st.columns(len(cards))
    for i, card in enumerate(cards):
        key = f"dopen_{cat_name}_{i}"
        with cols[i]:
            with st.container(border=True):
                st.markdown(f"**{card['icon']} {card['title']}**")
                st.caption(card["summary"])
                if st.button("자세히 보기 →", key=f"dbtn_{cat_name}_{i}"):
                    for k in list(st.session_state.keys()):
                        if k.startswith("dopen_"):
                            del st.session_state[k]
                    st.session_state[key] = True
                    st.rerun()

    for i, card in enumerate(cards):
        key = f"dopen_{cat_name}_{i}"
        if st.session_state.get(key):
            with st.container(border=True):
                render_card_detail(card)

    st.divider()
