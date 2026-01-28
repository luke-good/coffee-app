import streamlit as st
import pandas as pd

# 앱 환경 설정
st.set_page_config(page_title="커피박 수거 플랫폼", page_icon="☕")

st.title("☕ 커피박 수거 관리 시스템")
st.write("커피박 세계에 오신 것을 환영합니다.")

# 데이터 임시 저장 (세션이 유지되는 동안)
if 'db' not in st.session_state:
    st.session_state.db = pd.DataFrame(columns=["카페명", "연락처", "수량(kg)", "상태"])

# 사이드바에서 메뉴 선택
menu = st.sidebar.selectbox("메뉴", ["수거 요청하기", "수거 현황판"])

if menu == "수거 요청하기":
    st.header("📥 수거 요청")
    with st.form("request_form"):
        name = st.text_input("카페 이름")
        phone = st.text_input("연락처")
        amount = st.number_input("커피박 양(kg)", min_value=1)
        btn = st.form_submit_button("요청 제출")
        
        if btn:
            new_data = {"카페명": name, "연락처": phone, "수량(kg)": amount, "상태": "대기"}
            st.session_state.db = pd.concat([st.session_state.db, pd.DataFrame([new_data])], ignore_index=True)
            st.success("수거 요청이 성공적으로 접수되었습니다!")

elif menu == "수거 현황판":
    st.header("📊 실시간 수거 현황")
    if st.session_state.db.empty:
        st.info("현재 접수된 요청이 없습니다.")
    else:
        st.table(st.session_state.db)
        # 간단한 통계
        total_kg = st.session_state.db["수량(kg)"].sum()
        st.metric("오늘의 총 수거 목표량", f"{total_kg} kg")
