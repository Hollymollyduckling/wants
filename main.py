import streamlit as st

# 1. 페이지 설정
st.set_page_config(
    page_title="지구를 지키는 우리들의 이야기",
    page_icon="🌱",
    layout="centered"
)

# 2. 타이틀 및 헤더
st.title("🌱 하나뿐인 지구, 우리 함께 지켜요")
st.markdown("현재 우리는 기후 변화와 환경 오염이라는 거대한 도전에 직면해 있습니다. 지금 우리의 작은 실천이 지구의 내일을 바꿉니다.")

st.image("https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=800", caption="우리가 보호해야 할 아름다운 자연")

st.divider()

# 3. 환경보호가 왜 중요할까요? (중요성 섹션)
st.header("❓ 환경보호가 왜 중요할까요?")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌡️ 기후 위기 대응")
    st.write(
        "이산화탄소 배출 증가로 지구의 온도가 빠르게 상승하고 있습니다. "
        "이로 인해 극단적인 폭염, 홍수, 가뭄 등 기상이변이 전 세계적으로 발생하고 있으며, "
        "이를 막기 위한 골든타임이 얼마 남지 않았습니다."
    )

with col2:
    st.subheader("🐾 생태계 및 생물 다양성 보존")
    st.write(
        "무분별한 개발과 오염으로 매일 수많은 생물 종이 멸종 위기에 처해 있습니다. "
        "생태계의 균형이 무너지면 결국 인간의 식량 안보와 생존도 위협받게 됩니다."
    )

st.markdown("""
> **💡 알고 계셨나요?** > 전 세계 플라스틱 재활용률은 생각보다 매우 낮으며, 매년 수백만 톤의 플라스틱 쓰레기가 바다로 흘러 들어가 해양 생태계를 파괴하고 있습니다. 이는 미세 플라스틱이 되어 결국 우리의 식탁으로 되돌아옵니다.
""")

st.divider()

# 4. 우리가 할 수 있는 일 (실천 가이드)
st.header("🏃‍♂️ 우리가 지금 당장 할 수 있는 일")
st.markdown("거창한 계획이 아니어도 괜찮습니다. 일상 속 작은 습관 변화가 모이면 큰 기적을 만듭니다.")

# 인터랙티브 체크리스트 구현
st.subheader("✅ 나의 오늘 환경보호 실천 체크리스트")
st.markdown("*오늘 실천한 항목을 체크해 보세요!*")

c1 = st.checkbox("텀블러나 머그잔 사용하고 일회용 컵 거절하기")
c2 = st.checkbox("가까운 거리는 걷거나 자전거, 대중교통 이용하기")
c3 = st.checkbox("안 쓰는 플러그 뽑고 불필요한 조명 끄기")
c4 = st.checkbox("올바른 분리배출 실천하기 (비우고, 헹구고, 분리하기)")
c5 = st.checkbox("음식물 쓰레기 남기지 않기")

# 체크한 개수에 따라 게이지 채우기
score = sum([c1, c2, c3, c4, c5])
progress_percentage = score / 5

st.subheader("📊 오늘의 환경 사랑 지수")
st.progress(progress_percentage)
st.success(f"5개 중 **{score}개**를 실천하셨습니다! 당신의 노력으로 지구가 조금 더 숨을 쉴 수 있게 되었습니다. ✨")

# 5. 마무리 메시지
st.divider()
st.info("✉️ **함께하는 실천:** 주변 친구나 가족들에게 이 페이지를 공유하고, 오늘 어떤 실천을 했는지 서로 이야기해 보세요!")
st.caption("© 2026 지구 지키기 프로젝트 - Streamlit & GitHub로 제작됨")
