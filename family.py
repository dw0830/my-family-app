import streamlit as st
import pandas as pd
from datetime import datetime

# 1. 화면 설정
st.set_page_config(page_title="🌈 가족 스타보드", layout="wide")

# 2. 사이드바 설정 (다크모드 & 배경음악)
st.sidebar.title("⚙️ 앱 설정")
dark_mode = st.sidebar.toggle("🌙 다크 모드 스위치")
bgm_on = st.sidebar.checkbox("🎵 배경음악 켜기", value=False)

if bgm_on:
    # 동우가 좋아하는 MP3 링크가 있으면 이 주소를 바꿔도 돼!
    st.sidebar.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3", format="audio/mp3", loop=True)

# 3. 디자인 CSS
bg_style = "linear-gradient(135deg, #1f2937 0%, #111827 100%)" if dark_mode else "linear-gradient(135deg, #e0f2fe 0%, #fbcfe8 100%)"
text_col = "white" if dark_mode else "#1e40af"
card_bg = "rgba(255, 255, 255, 0.1)" if dark_mode else "rgba(255, 255, 255, 0.8)"

st.markdown(f"""
    <style>
    .stApp {{ background: {bg_style}; color: {text_col}; }}
    .stTabs [data-baseweb="tab"] {{ font-size: 22px !important; font-weight: bold !important; width: 25% !important; color: {text_col} !important; }}
    .my-profile {{ background-color: {card_bg}; border-radius: 20px; padding: 20px; margin-bottom: 25px; display: flex; align-items: center; box-shadow: 0px 8px 20px rgba(0,0,0,0.2); }}
    .avatar {{ font-size: 60px; background: #eee; border-radius: 50%; width: 100px; height: 100px; display: flex; justify-content: center; align-items: center; margin-right: 30px; border: 4px solid #60a5fa; }}
    </style>
    """, unsafe_allow_html=True)

# 4. 데이터 초기화
if 'data' not in st.session_state:
    st.session_state.data = {
        "김욱": {"pw": "0317", "score": 0, "birth": "1971/3/17", "feat": "우리집 대장님", "gender": "남", "weekly": [0]*7},
        "이미자": {"pw": "0207", "score": 0, "birth": "1980/2/7", "feat": "요리 천재 엄마", "gender": "여", "weekly": [0]*7},
        "김범수": {"pw": "0820", "score": 0, "birth": "2004/8/20", "feat": "듬직한 큰형", "gender": "남", "weekly": [0]*7},
        "김연수": {"pw": "0310", "score": 0, "birth": "2007/3/10", "feat": "공부 열정 누나", "gender": "여", "weekly": [0]*7},
        "김동우": {"pw": "0830", "score": 0, "birth": "2009/8/30", "feat": "천재 개발자 동우", "gender": "남", "weekly": [0]*7},
        "김건우": {"pw": "0922", "score": 0, "birth": "2011/9/22", "feat": "귀염둥이 막내", "gender": "남", "weekly": [0]*7}
    }
if 'login_user' not in st.session_state: st.session_state.login_user = None
if 'history' not in st.session_state: st.session_state.history = []

# 5. 로그인 섹션
st.sidebar.divider()
sel = st.sidebar.selectbox("👤 누구신가요?", ["선택"] + list(st.session_state.data.keys()))
if sel != "선택":
    pw_in = st.sidebar.text_input("비밀번호", type="password")
    if st.sidebar.button("로그인"):
        if pw_in == st.session_state.data[sel]["pw"]:
            st.session_state.login_user = sel
            st.rerun()
        else: st.sidebar.error("비밀번호가 틀렸습니다!")
if st.sidebar.button("로그아웃"):
    st.session_state.login_user = None
    st.rerun()

# 6. 메인 화면
if st.session_state.login_user:
    user = st.session_state.login_user
    u_info = st.session_state.data[user]
    icon = "👦" if u_info["gender"] == "남" else "👧"

    # 상단 프로필 영역
    st.markdown(f'<div class="my-profile"><div class="avatar">{icon}</div><div><h2 style="margin:0;">{user}님</h2><b>⭐ {u_info["score"]}점</b> | 🎂 {u_info["birth"]} | 📝 {u_info["feat"]}</div></div>', unsafe_allow_html=True)

    t1, t2, t3, t4 = st.tabs(["🏠 홈", "🎯 미션 인증", "🏆 랭킹", "📜 기록"])
    
    with t1:
        st.header("🏠 우리 가족")
        cols = st.columns(3)
        for i, (name, info) in enumerate(st.session_state.data.items()):
            with cols[i%3]:
                with st.expander(f"{name}", expanded=True):
                    st.write(f"⭐ {info['score']}점")

    with t2:
        st.header("🎯 미션 수행 (강아지 패드 추가!)")
        m_list = {
            "🐶 강아지 패드 갈기(10)":10, "한약 먹기(10)":10, "물 1컵(5)":5, "이불 정리(5)":5, 
            "양치하기(10)":10, "세수하기(5)":5, "방 환기(5)":5, "설거지(10)":10, 
            "책상 정리(8)":8, "심부름(10)":10, "샤워(15)":15, "청소기 돌리기(15)":15, 
            "영단어 20개(20)":20, "운동 10분(20)":20, "코딩 15분(25)":25, 
            "냉장고 정리(25)":25, "빨래 개기(20)":20, "운동 30분(40)":40, 
            "폰 2시간 이하(50)":50, "집안일 찾기(40)":40, "공부 1시간(50)":50, 
            "군것질 참기(40)":40, "게임 안 하기(60)":60, "가족 대화(30)":30
        }
        m_n = st.selectbox("수행한 미션", list(m_list.keys()))
        img = st.file_uploader("📸 증거 사진")
        if st.button("미션 완료!"):
            if img:
                now = datetime.now()
                pts = m_list[m_n]
                st.session_state.data[user]["score"] += pts
                st.session_state.data[user]["weekly"][now.weekday()] += pts
                st.session_state.history.insert(0, {"시간": now.strftime("%m-%d %H:%M"), "이름": user, "미션": m_n, "점수": f"+{pts}"})
                st.balloons()
                st.rerun()
            else: st.error("사진을 찍어주세요!")

    with t3:
        st.header("🏆 주간 랭킹")
        days = ["월", "화", "수", "목", "금", "토", "일"]
        chart_data = pd.DataFrame({n: info["weekly"] for n, info in st.session_state.data.items()}, index=days)
        st.bar_chart(chart_data)
        rank_df = pd.DataFrame([{"이름": n, "총점": i["score"]} for n, i in st.session_state.data.items()])
        st.table(rank_df.sort_values("총점", ascending=False).reset_index(drop=True))

    with t4:
        st.header("📜 활동 기록")
        if st.session_state.history:
            st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)
        else: st.write("아직 기록이 없어요!")
else:
    st.title("💖 즐거운 우리집 스타보드")
    st.info("왼쪽에서 로그인 해주세요!")