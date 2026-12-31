import random
import streamlit as st

st.set_page_config(page_title="업다운 게임", page_icon="🔢")
st.title("🔢 업다운 게임")

MAX_TRIES = 7
ss = st.session_state


def new_game():
    ss.answer = random.randint(1, 100)
    ss.log = []            # 지금까지 입력한 숫자와 힌트
    ss.result = None       # None, "win", "lose"


if "answer" not in ss:
    ss.best = None         # 최고 기록(가장 적은 횟수)
    new_game()

st.write(f"1부터 100 사이의 숫자를 {MAX_TRIES}번 안에 맞혀 보세요.")

if ss.result is None:
    with st.form("guess", clear_on_submit=True):
        guess = st.number_input("숫자", 1, 100, 50)
        sent = st.form_submit_button("확인")
    if sent:
        if guess == ss.answer:
            ss.log.append(f"{guess} 정답")
            ss.result = "win"
            ss.best = min(ss.best or MAX_TRIES, len(ss.log))
            st.balloons()
        else:
            ss.log.append(f"{guess} {'UP ⬆️' if guess < ss.answer else 'DOWN ⬇️'}")
            if len(ss.log) >= MAX_TRIES:
                ss.result = "lose"

if ss.result == "win":
    st.success(f"정답! {len(ss.log)}번 만에 맞혔습니다.")
elif ss.result == "lose":
    st.error(f"아쉬워요. 정답은 {ss.answer}이었습니다.")
if ss.result:
    st.button("다시 하기", on_click=new_game)

st.write("기록: " + (", ".join(ss.log) or "아직 없음"))
if ss.best:
    st.caption(f"최고 기록: {ss.best}번")
