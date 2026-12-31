import random
from urllib.parse import quote
import streamlit as st

st.set_page_config(page_title="오늘 뭐 먹지?", page_icon="🍱")
st.title("🍱 오늘 뭐 먹지?")

menus = {  # 우리 학교 메뉴로 바꿔 보세요
    "한식": ["제육볶음", "김치찌개", "비빔밥"],
    "중식": ["짜장면", "짬뽕", "마라탕"],
    "일식": ["돈카츠", "라멘", "우동"],
    "분식": ["떡볶이", "김밥", "라볶이"],
}

if "pick" not in st.session_state:
    st.session_state.pick = None      # 마지막으로 뽑힌 메뉴
    st.session_state.history = []     # 지금까지 뽑힌 메뉴

kind = st.selectbox("종류", ["전체", *menus])

if st.button("🎲 메뉴 뽑기", type="primary"):
    pool = sum(menus.values(), []) if kind == "전체" else menus[kind]
    # 방금 나온 메뉴는 빼고 뽑기
    pool = [m for m in pool if m != st.session_state.pick] or pool
    st.session_state.pick = random.choice(pool)
    st.session_state.history.append(st.session_state.pick)
    st.balloons()

if st.session_state.pick:
    st.header(f"오늘은 {st.session_state.pick}!")
    url = "https://map.naver.com/p/search/" + quote(st.session_state.pick)
    st.link_button("🗺️ 네이버 지도에서 찾기", url)
    st.caption("지금까지: " + " → ".join(st.session_state.history))
