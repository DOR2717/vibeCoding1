import streamlit as st
import pandas as pd
import datetime

# ------------------------------------------------------------------
# [디자인 & 힐링 테마 설정] - 조건 3: 힐링이 되는 디자인
# ------------------------------------------------------------------
st.set_page_config(
    page_title="아부다비의 황금빛 행운 - 힐링 통합 케어 플랫폼",
    page_icon="✨",
    layout="wide"
)

st.markdown("""
    <style>
    .main { background-color: #f7f9f6; }
    h1 { color: #2e5a44; font-family: 'Helvetica Neue', sans-serif; }
    h2 { color: #4a7c59; }
    .stButton>button { background-color: #68a357; color: white; border-radius: 10px; }
    .reportview-container .main .block-container{ padding-top: 2rem; }
    </style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------
# 데이터베이스 및 음악 재생 상태 초기화
# ------------------------------------------------------------------
# 실시간 음악 변경을 위한 세션 변수 생성
if 'current_track_title' not in st.session_state:
    st.session_state['current_track_title'] = "선택된 음악 없음 (환자 카드의 재생 버튼을 눌러주세요)"
if 'current_track_url' not in st.session_state:
    st.session_state['current_track_url'] = None

if 'patient_db' not in st.session_state:
    st.session_state['patient_db'] = pd.DataFrame([
        {
            "코드명": "P001", "성명": "김태형", "소속": "재활운동샵(필라테스)", 
            "통증부위": "목(수술)", "인바디상태": "체지방률 표준, 근육량 부족",
            "관절각도": "경추 굴곡 30도 (제한됨)", "실시간 상태": "통증으로 인한 예민도 🚨 높음 (집중 케어 필요)",
            "바로 실시 운동": "수건을 이용한 등척성 목 주변부 스트레칭", "피해야 하는 운동": "과도한 목 뒤로 젖히기(신전)",
            "가정에서 해줘야 하는 동작": "벽에 등 대고 턱 당기기 (10초 유지, 5회)", 
            "추천 음악": "🌿 새소리가 섞인 자연 치유 라이브 사운드",
            "음악URL": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"
        },
        {
            "코드명": "P002", "성명": "이이지", "소속": "재활병원", 
            "통증부위": "허리(비수술)", "인바디상태": "복부비만, 코어 근육 저하",
            "관절각도": "요추 굴곡 45도 (통증 유발)", "실시간 상태": "기분 양호 😊 안정적",
            "바로 실시 운동": "매트 위에서 진행하는 젠틀 요가 (고양이-소 자세 제한적 수행)", "피해야 하는 운동": "허리 숙여 발끝 닿기, 윗몸 일으키기",
            "가정에서 해줘야 하는 동작": "누워서 무릎 가슴으로 당기기 (골반 이완)", 
            "추천 음악": "🧘 깊은 마음의 안정을 돕는 싱잉볼 명상 음악",
            "음악URL": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3"
        },
        {
            "코드명": "P003", "성명": "박서준", "소속": "관공서(민원)", 
            "통증부위": "무릎(수술)", "인바디상태": "좌우 하지 불균형 심함",
            "관절각도": "슬관절 굴곡 90도 (제한)", "실시간 상태": "만성 통증으로 인한 우울감 😢 심리 안정 필요",
            "바로 실시 운동": "자이로토닉 스툴을 활용한 골반 및 대퇴사두근 가동성 운동", "피해야 하는 운동": "깊은 스쿼트, 계단 뛰어오르기",
            "가정에서 해줘야 하는 동작": "의자에 앉아 다리 펴고 버티기 (대퇴사두근 강화)", 
            "추천 음악": "🎹 마음을 차분하게 만드는 클래식 피아노 연주곡",
            "음악URL": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3"
        },
        {
            "코드명": "P004", "성명": "최유리", "소속": "재활병원", 
            "통증부위": "허리(수술)", "인바디상태": "척추 기립근 약화, 표준 체중",
            "관절각도": "요추 신전 10도 (심한 가동성 저하)", "실시간 상태": "통증 급증으로 인해 날카로움 ⚡ 예민도 최고조",
            "바로 실시 운동": "안티그래비티(무중력) 기기를 활용한 척추 견인 및 가벼운 헬스 머신 이완", "피해야 하는 운동": "바벨 데드리프트, 무거운 스쿼트",
            "가정에서 해줘야 하는 동작": "엎드려서 상체 살짝 들기 (맥켄지 운동 소극적 시행)", 
            "추천 음악": "🌊 마음을 씻어내는 잔잔한 파도 소리 힐링 ASMR",
            "음악URL": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3"
        },
        {
            "코드명": "P005", "성명": "정해인", "소속": "재활운동샵(헬스)", 
            "통증부위": "목(비수술)", "인바디상태": "상체 근육 긴장도 높음, 거북목 심함",
            "관절각도": "경추 회전 좌우 45도 (비대칭)", "실시간 상태": "불안증세 호소 ⚠️ 스트레스 지수 높음",
            "바로 실시 운동": "폼롤러를 이용한 흉추 가동성 확장 및 어깨 이완 헬스 루틴", "피해야 하는 운동": "턱걸이(풀업), 밀리터리 프레스",
            "가정에서 해줘야 하는 동작": "소흉근(가슴 앞쪽) 스트레칭 및 폼롤러 마사지", 
            "추천 음악": "☕ 평온한 오후의 따뜻한 감성 로파이(Lo-Fi) 비트",
            "음악URL": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3"
        }
    ])

if 'alerts' not in st.session_state:
    st.session_state['alerts'] = [
        "🚨 [알림] P001(김태형) 환자 통증 수치 상승으로 인한 예민도 급증 -> 소속 부서 케어 요청",
        "🚨 [알림] P004(최유리) 환자 관공서 민원 상담 중 통증 호소 -> 정신건강 전문 요원 매칭 완료"
    ]

# ------------------------------------------------------------------
# 메인 타이틀
# ------------------------------------------------------------------
st.title("✨ 재활병원·범죄관공서 실시간 상태추적 통합 플랫폼")
st.caption("AI 프롬프트와 바이브 코딩 기반 — 통증으로 인한 예민성을 다스려 사회적 문제를 예방하는 착한 앱")
st.markdown("---")

# ------------------------------------------------------------------
# 사이드바: 실시간 통합 뮤직 플레이어 센터 (1대1 맞춤 연동)
# ------------------------------------------------------------------
st.sidebar.header("🏥 기관 연동 네트워크 센터")
st.sidebar.info("본 플랫폼은 **운동샵, 재활병원, 관공서**가 실시간으로 연결되어 운영됩니다.")

# [핵심 수정 부분] 대시보드와 실시간 연동되는 1:1 맞춤 오디오 플레이어
st.sidebar.markdown("---")
st.sidebar.subheader("🎵 1대1 환자 맞춤형 실시간 음악 재생")
st.sidebar.success(f"🎧 현재 선택된 오디오:\n**{st.session_state['current_track_title']}**")

if st.session_state['current_track_url']:
    st.sidebar.audio(st.session_state['current_track_url'])
else:
    st.sidebar.caption("💡 우측 환자 카드에서 [🎵 음악 재생] 버튼을 누르면 환자별 전용 힐링 음악이 이곳에 원격 로드됩니다.")

# 범죄예방 알림 시스템
st.sidebar.markdown("---")
st.sidebar.subheader("📩 실시간 범죄예방 통합 알림")
for alert in st.session_state['alerts']:
    st.sidebar.warning(alert)

if st.sidebar.button("🔔 새로운 안전 알림 시뮬레이션"):
    st.session_state['alerts'].append(f"🚨 [경보] {datetime.datetime.now().strftime('%H:%M:%S')} 특정 대상자 통증 수치 위험 감지, 관공서 합동 모니터링 가동.")
    st.rerun()


# ------------------------------------------------------------------
# 메인 화면 구성 - 입력부분과 조회부분 분리
# ------------------------------------------------------------------
tab_view, tab_input = st.tabs(["🔍 1. 실시간 상태 조회 및 차트 대시보드", "✍️ 2. 신규 환자/민원 정보 입력 폼"])

# ==========================================
# TAB 1: 조회 부분 (1대1 음악 재생 버튼 추가)
# ==========================================
with tab_view:
    st.subheader("📊 실시간 모니터링 및 재활 의학 데이터")
    
    display_df = st.session_state['patient_db'][[
        "코드명", "성명", "소속", "통증부위", "관절각도", 
        "실시간 상태", "바로 실시 운동", "피해야 하는 운동", "가정에서 해줘야 하는 동작", "추천 음악"
    ]]
    st.dataframe(display_df, use_container_width=True)
    
    st.markdown("---")
    st.subheader("🎵 환자별 맞춤형 힐링 처방 카드 (1대1 오디오 연동)")
    
    cols = st.columns(2)
    for idx, row in st.session_state['patient_db'].iterrows():
        with cols[idx % 2]:
            # 테두리와 카드 디자인
            st.markdown(f"""
            <div style="background-color: #ffffff; padding: 20px; border-radius: 15px; border-left: 5px solid #68a357; margin-bottom: 5px; box-shadow: 1px 1px 5px rgba(0,0,0,0.05);">
                <h4 style="margin:0; color:#2e5a44;">✨ [{row['코드명']}] {row['성명']} 회원님 ({row['소속']})</h4>
                <p style="margin:4px 0;"><b>🩺 통증:</b> {row['통증부위']} | <b>📐 관절 각도:</b> <span style="color:red; font-weight:bold;">{row['관절각도']}</span></p>
                <p style="margin:4px 0;"><b>🧠 실시간 상태:</b> {row['실시간 상태']}</p>
                <p style="margin:4px 0; color:#2e5a44;"><b>🟢 추천 운동:</b> {row['바로 실시 운동']}</p>
                <p style="margin:4px 0; color:#cc3333;"><b>🔴 금지 운동:</b> {row['피해야 하는 운동']}</p>
                <p style="margin:4px 0; color:#4a7c59;"><b>🏡 홈트레이닝:</b> {row['가정에서 해줘야 하는 동작']}</p>
                <p style="margin:4px 0; font-size: 0.9em; color: #555;"><b>🎧 고유 지정 음악:</b> {row['추천 음악']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # [핵심] 각 환자 카드 바로 밑에 고유 음악 재생 매칭 버튼 배치
            if st.button(f"🎵 {row['성명']} 전용 음악 선택 및 재생", key=f"btn_{row['코드명']}"):
                st.session_state['current_track_title'] = f"{row['성명']} 님 처방 - {row['추천 음악']}"
                st.session_state['current_track_url'] = row['음악URL']
                st.rerun() # 화면을 즉시 새로고침하여 사이드바 오디오 플레이어 변경 반영
            st.markdown("<br>", unsafe_allow_html=True)


# ==========================================
# TAB 2: 입력 부분 (새 환자 추가 시 음악 주소도 같이 매칭 가능)
# ==========================================
with tab_input:
    st.subheader("📝 신규 대상자 등록 및 실시간 데이터베이스 연동")
    
    with st.form("patient_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            code = st.text_input("코드명 (예: P006)", value=f"P00{len(st.session_state['patient_db'])+1}")
            name = st.text_input("성명")
            belong = st.selectbox("연결 부서/기관 선택", ["재활운동샵(필라테스)", "재활운동샵(요가)", "재활운동샵(자이로토닉)", "재활운동샵(헬스)", "재활병원", "관공서(범죄예방/민원)"])
            inbody = st.text_input("인바디 측정 기준 데이터")
            pain_part = st.selectbox("통증 부위", ["목", "허리", "무릎"])
            surgery_status = st.radio("수술 여부 분리", ["수술자", "비수술자"])
            
        with col2:
            rom_angle = st.text_input("재활 의학적 관절 각도 측정치")
            condition_status = st.selectbox("현재 실시간 심리/통증 상태", [
                "😊 안정적이고 기분 양호",
                "⚠️ 만성통증으로 인한 피로 및 불안 호소",
                "🚨 통증으로 인한 예민도 높음",
                "😢 극심한 통증으로 통제력 저하 상태"
            ])
            exercise_type = st.text_area("바로 실시 운동")
            avoid_exercise = st.text_area("지금 하면 안 되는 운동 및 주의사항")
            home_exercise = st.text_area("가정에서 해줘야 하는 동작")
            
            # 신규 등록시 음악 종류 선택
            music_pref = st.selectbox("처방 힐링 음악 선택", [
                "🌿 새소리가 섞인 자연 치유 라이브 사운드", 
                "🧘 깊은 마음의 안정을 돕는 싱잉볼 명상 음악", 
                "🎹 마음을 차분하게 만드는 클래식 피아노 연주곡", 
                "🌊 마음을 씻어내는 잔잔한 파도 소리 힐링 ASMR",
                "☕ 평온한 오후의 따뜻한 감성 로파이(Lo-Fi) 비트"
            ])
            
        submit_button = st.form_submit_button("💾 데이터 실시간 등록 및 연동 네트워크 전송")
        
        if submit_button:
            # 선택한 음악에 대응하는 오디오 파일 링크 매칭 (샘플 주소 1~5번 순환 고정)
            music_url_dict = {
                "🌿 새소리가 섞인 자연 치유 라이브 사운드": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
                "🧘 깊은 마음의 안정을 돕는 싱잉볼 명상 음악": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
                "🎹 마음을 차분하게 만드는 클래식 피아노 연주곡": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3",
                "🌊 마음을 씻어내는 잔잔한 파도 소리 힐링 ASMR": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3",
                "☕ 평온한 오후의 따뜻한 감성 로파이(Lo-Fi) 비트": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3"
            }
            
            new_data = {
                "코드명": code, "성명": name, "소속": belong, 
                "통증부위": f"{pain_part}({surgery_status})", "인바디상태": inbody,
                "관절각도": rom_angle, "실시간 상태": condition_status,
                "바로 실시 운동": exercise_type, "피해야 하는 운동": avoid_exercise,
                "가정에서 해줘야 하는 동작": home_exercise, 
                "추천 음악": music_pref,
                "음악URL": music_url_dict[music_pref]
            }
            
            st.session_state['patient_db'] = pd.concat([st.session_state['patient_db'], pd.DataFrame([new_data])], ignore_index=True)
            
            if "🚨" in condition_status or "⚠️" in condition_status:
                st.session_state['alerts'].append(f"🚨 [긴급 연동] {belong}에서 {name}({code}) 환자의 예민성 감지.")
            
            st.success(f"🎉 {name}님의 데이터와 지정 음악이 실시간으로 반영되었습니다!")
            st.rerun()