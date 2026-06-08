import streamlit as st
from data import CORE_BANKING

st.set_page_config(page_title="핵심 은행업 | 신한은행 스터디", page_icon="🏦", layout="wide")

st.markdown("# 🏦 핵심 은행업 (Core Banking)")
st.markdown("수신 · 여신 · 외환 · 전자금융 — 신한은행 본업 사업 전체")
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
            if k.startswith("open_"):
                del st.session_state[k]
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
                    # 다른 카드 닫고 현재 카드만 열기
                    for k in list(st.session_state.keys()):
                        if k.startswith("open_"):
                            del st.session_state[k]
                    st.session_state[key] = True
                    st.rerun()

    # 선택된 카드 상세보기
    for i, card in enumerate(cat_data["cards"]):
        key = f"open_{cat_name}_{i}"
        if st.session_state.get(key):
            with st.container(border=True):
                render_card_detail(card)

    st.divider()
