from pathlib import Path
import streamlit as st

HERE = Path(__file__).parent          # app.py가 있는 폴더

st.set_page_config(page_title="나의 디지털 명함", page_icon="📇", layout="wide")
st.title("👋 반갑습니다! 저를 소개합니다")
st.write("새로운 기술을 배우고 생활에 적용하는 것을 즐깁니다.")

# 1. 내가 만든 앱: 파일 이름, 아이콘, 제목, 한 줄 설명
apps = [
    ("menu.py", "🍱", "오늘 뭐 먹지?", "점심 메뉴를 대신 골라 줍니다."),
    ("updown.py", "🔢", "업다운 게임", "7번 안에 숫자를 맞혀 보세요."),
    ("my_app.py", "💸", "용돈 기록장", "남은 돈을 한눈에 보여 줍니다."),
]

st.header("🛠️ 내가 만든 앱")
for column, (file, icon, title, text) in zip(st.columns(len(apps)), apps):
    with column.container(border=True):
        st.markdown(f"#### {icon} {title}")
        st.write(text)
        if (HERE / "pages" / file).exists():
            st.page_link(f"pages/{file}", label="앱 열기", icon="🚀")
        else:
            st.warning(f"pages 폴더에 넣어 주세요: {file}")

# 2. 내가 만든 영상
st.header("🎬 내가 만든 영상")
video = HERE / "my_video.mp4"
if video.exists():
    st.video(str(video))
    st.caption("AI(Google Flow)로 만든 영상입니다.")
else:
    st.info("my_video.mp4를 app.py와 같은 폴더에 넣어 주세요.")
