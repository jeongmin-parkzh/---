import streamlit as st

st.set_page_config(
    page_title="세탁물 분류 및 세탁 가이드",
    page_icon="🧺",
    layout="wide",
    initial_sidebar_state="expanded"
)

MAX_QUANTITY = 30
COURSES = ["표준 코스", "섬세 코스", "울/손세탁 코스", "기능성/섬세 코스"]

# -------------------- 디자인 --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}
.stApp {
    background: #F5F6F8;
    color: #202A35;
}
.block-container {
    max-width: 1360px;
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

/* 사이드바 */
section[data-testid="stSidebar"] {
    background: #1B2836;
    border-right: 1px solid #2A3B4D;
}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] p {
    color: #F1F5F9 !important;
}

/* 사이드바 메뉴 라디오 버튼 */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 10px;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #243447;
    padding: 11px 14px;
    border-radius: 10px;
    border: 1px solid #33475E;
    cursor: pointer;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 16px !important;
    font-weight: 700 !important;
    color: #FFFFFF !important;
}

/* 사이드바 입력 폼 */
section[data-testid="stSidebar"] div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 14px;
    padding: 16px;
}
section[data-testid="stSidebar"] div[data-testid="stForm"] label,
section[data-testid="stSidebar"] div[data-testid="stForm"] label p {
    color: #1E293B !important;
    font-weight: 600 !important;
    font-size: 13.5px !important;
}
section[data-testid="stSidebar"] div[data-testid="stForm"] input,
section[data-testid="stSidebar"] div[data-testid="stForm"] div[data-baseweb="select"] * {
    color: #0F172A !important;
}
section[data-testid="stSidebar"] .stButton > button {
    background: #334155;
    color: #FFFFFF !important;
    border: 1px solid #475569;
    border-radius: 10px;
    font-weight: 700;
}
section[data-testid="stSidebar"] div[data-testid="stFormSubmitButton"] > button {
    background: #2563EB !important;
    color: #FFFFFF !important;
    border: 0 !important;
}
section[data-testid="stSidebar"] div[data-testid="stForm"] div[data-testid="stAlert"],
section[data-testid="stSidebar"] div[data-testid="stForm"] div[data-testid="stAlert"] * {
    color: #DC2626 !important;
    font-weight: 700 !important;
}

/* 메인 헤더 및 카드 */
h1, h2, h3 {
    letter-spacing: -0.03em;
}
.hero {
    background: linear-gradient(120deg, #1E293B 0%, #334155 100%);
    padding: 24px 28px;
    border-radius: 16px;
    color: white;
    margin-bottom: 20px;
}
.hero-title {
    font-size: 26px;
    font-weight: 800;
    line-height: 1.3;
    margin: 0 0 6px 0;
}
.hero-desc {
    color: #CBD5E1;
    font-size: 14px;
    margin: 0;
}
.panel {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 12px;
}
.metric-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 16px 18px;
    min-height: 100px;
}
.metric-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
}
.metric-value {
    color: #0F172A;
    font-size: 26px;
    font-weight: 800;
    margin-top: 6px;
}
.metric-sub {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 2px;
}
.item-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 8px;
}
.item-name {
    color: #0F172A;
    font-weight: 700;
    font-size: 15px;
}
.item-meta {
    color: #64748B;
    font-size: 13px;
    margin-top: 4px;
}
.pill {
    display: inline-block;
    background: #EFF6FF;
    color: #1D4ED8;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}
.stButton > button, .stFormSubmitButton > button {
    border-radius: 10px;
    min-height: 40px;
    font-weight: 700;
}
div[data-testid="stExpander"] {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# -------------------- 세탁 기준 데이터 --------------------
KIND_GUIDES = {
    "티셔츠": {"course": "표준 코스", "wash": "유색 분리 세탁 · 프린팅 뒤집기", "dry": "자연 건조 권장"},
    "셔츠": {"course": "섬세 코스", "wash": "단추 풀고 뒤집기 · 얇은 옷 세탁망", "dry": "옷걸이 건조"},
    "니트": {"course": "울/손세탁 코스", "wash": "울 코스·손세탁 · 세탁망·중성세제", "dry": "뉘어서 그늘 건조"},
    "청바지": {"course": "표준 코스", "wash": "지퍼·단추 잠그고 뒤집기 · 초기 단독 세탁", "dry": "자연 건조 권장"},
    "후드티": {"course": "표준 코스", "wash": "끈 정리·지퍼 잠그고 뒤집기", "dry": "자연 건조 권장"},
    "운동복": {"course": "기능성/섬세 코스", "wash": "뒤집어서 세탁 · 유연제 주의", "dry": "자연 건조 권장"},
    "속옷": {"course": "섬세 코스", "wash": "세탁망 사용 · 섬세 코스", "dry": "자연 건조 권장"},
    "수건": {"course": "표준 코스", "wash": "단독·분리 세탁 · 유연제 과다 주의", "dry": "세탁 표시 확인 후 건조"},
    "기타": {"course": "섬세 코스", "wash": "의류 세탁 표시 우선 확인", "dry": "의류 세탁 표시 우선 확인"},
}

MATERIAL_DETAILS = {
    "면": {"temp": "냉수~40℃ (라벨 확인)", "method": "세탁 표시 확인", "softener": "사용 가능", "bleach": "라벨·색상 확인", "net": "프린팅·장식 시 권장", "dryer": "표시 허용 시 가능"},
    "폴리에스터": {"temp": "냉수~30℃ (라벨 확인)", "method": "세탁 표시 확인", "softener": "소량 사용", "bleach": "라벨 확인", "net": "마찰·변형 우려 시 권장", "dryer": "표시 허용 시 가능"},
    "울": {"temp": "냉수~30℃ 이하", "method": "울 코스·손세탁", "softener": "중성세제·라벨 확인", "bleach": "사용 금지", "net": "세탁망 필수", "dryer": "사용 금지 (수축 주의)"},
    "데님": {"temp": "찬물 권장", "method": "뒤집어서 색상별 세탁", "softener": "과다 사용 주의", "bleach": "사용 금지", "net": "지퍼·단추 잠금 후 선택", "dryer": "사용 금지 (수축·탈색 주의)"},
    "나일론": {"temp": "냉수~30℃ 이하", "method": "섬세·기능성 코스", "softener": "사용 주의", "bleach": "사용 금지", "net": "마찰 시 권장", "dryer": "사용 금지"},
    "기타": {"temp": "라벨 확인", "method": "라벨 확인", "softener": "라벨 확인", "bleach": "라벨 확인", "net": "불확실 시 권장", "dryer": "표시 허용 시 가능"},
}

DETERGENT_TABLE = [
    {"구분": "소량 (세탁기 1/2 이하)", "액체세제": "약 20ml", "캡슐세제": "1개", "섬유유연제": "약 17ml"},
    {"구분": "보통 (세탁기 1/2 정도)", "액체세제": "약 40ml", "캡슐세제": "1개", "섬유유연제": "약 25ml"},
    {"구분": "대량 (세탁기 70~80%)", "액체세제": "약 50ml", "캡슐세제": "1~2개", "섬유유연제": "약 33~50ml"},
]


# -------------------- 기능 함수 --------------------
def get_item_course(kind: str, material: str) -> str:
    if material == "울" or kind == "니트":
        return "울/손세탁 코스"
    if kind == "운동복" or material == "나일론":
        return "기능성/섬세 코스"
    return KIND_GUIDES.get(kind, KIND_GUIDES["기타"])["course"]


def add_or_merge_laundry(basket: list, new_item: dict) -> tuple[str, str]:
    for existing in basket:
        same_spec = all(
            existing[k] == new_item[k]
            for k in ["종류", "색상", "소재", "오염 여부", "메모"]
        )
        if same_spec:
            if existing["수량"] + new_item["수량"] > MAX_QUANTITY:
                return "warning", f"동일 항목은 최대 {MAX_QUANTITY}개까지 가능합니다."
            existing["수량"] += new_item["수량"]
            return "success", f"기존 항목에 수량을 합산했습니다. 총 {existing['수량']}개입니다."
    basket.append(new_item)
    return "success", "목록에 추가되었습니다."


def analyze_conflicts(basket: list) -> list[dict]:
    if not basket:
        return []
    conflicts = []
    has_white = any(i["색상"] == "흰색" for i in basket)
    has_dark = any(i["색상"] == "어두운색" or i["소재"] == "데님" for i in basket)
    has_wool = any(i["소재"] == "울" or i["종류"] == "니트" for i in basket)
    has_towel = any(i["종류"] == "수건" for i in basket)
    has_func = any(i["종류"] == "운동복" or i["소재"] == "나일론" for i in basket)
    has_stain = any(i["오염 여부"] == "얼룩 있음" for i in basket)

    if has_white and has_dark:
        conflicts.append({
            "level": "error",
            "title": "색상 이염 가능성",
            "reason": "어두운색·데님 염료가 흰색 의류에 옮겨갈 수 있습니다.",
            "action": "흰색과 어두운색·데님을 분리해서 세탁하세요."
        })
    if has_wool and len(basket) > 1:
        conflicts.append({
            "level": "warning",
            "title": "울·니트 손상 주의",
            "reason": "다른 의류와의 마찰·온도·회전으로 수축하거나 보풀이 생길 수 있습니다.",
            "action": "세탁망에 넣어 울 코스 또는 손세탁으로 분리하세요."
        })
    if has_towel and len(basket) > 1:
        conflicts.append({
            "level": "info",
            "title": "수건 분리 세탁 권장",
            "reason": "보풀이 다른 옷에 붙고, 유연제 과다 시 흡수력이 떨어질 수 있습니다.",
            "action": "수건끼리 모아 세탁하세요."
        })
    if has_func:
        conflicts.append({
            "level": "info",
            "title": "기능성 원단 주의",
            "reason": "유연제·고온 세탁 시 기능성 원단 성능이 저하될 수 있습니다.",
            "action": "세탁 표시를 확인하고 유연제 사용을 피하세요."
        })
    if has_stain:
        conflicts.append({
            "level": "warning",
            "title": "얼룩 사전 처리 필요",
            "reason": "얼룩이 굳어 잘 지워지지 않을 수 있습니다.",
            "action": "세탁 전 부분 얼룩을 먼저 제거하세요."
        })
    return conflicts


def get_groups(basket: list) -> dict:
    groups = {
        "흰색 의류": [],
        "어두운색·데님": [],
        "울·니트": [],
        "수건": [],
        "기타 의류": [],
    }
    for item in basket:
        if item["종류"] == "수건":
            groups["수건"].append(item)
        elif item["소재"] == "울" or item["종류"] == "니트":
            groups["울·니트"].append(item)
        elif item["색상"] == "흰색":
            groups["흰색 의류"].append(item)
        elif item["색상"] == "어두운색" or item["소재"] == "데님":
            groups["어두운색·데님"].append(item)
        else:
            groups["기타 의류"].append(item)
    return {k: v for k, v in groups.items() if v}


# -------------------- 세션 상태 --------------------
if "laundry_list" not in st.session_state:
    st.session_state.laundry_list = []
if "confirm_reset" not in st.session_state:
    st.session_state.confirm_reset = False

basket = st.session_state.laundry_list
total_qty = sum(i["수량"] for i in basket)
conflicts = analyze_conflicts(basket)
groups = get_groups(basket)

# -------------------- 사이드바 --------------------
with st.sidebar:
    st.markdown("## 메뉴")
    page = st.radio(
        "메뉴 선택",
        ["대시보드", "세탁물 관리", "충돌 진단", "세탁 가이드"],
        label_visibility="collapsed"
    )
    st.divider()
    st.markdown("### 세탁물 추가")
    with st.form("laundry_form", clear_on_submit=True):
        kind = st.selectbox("종류", ["선택하세요"] + list(KIND_GUIDES.keys()))
        color = st.selectbox("색상", ["선택하세요", "흰색", "밝은색", "어두운색", "기타"])
        material = st.selectbox("소재", ["선택하세요", "면", "폴리에스터", "울", "데님", "나일론", "기타"])
        stain = st.selectbox("오염 상태", ["오염 없음", "얼룩 있음"])
        quantity = st.number_input("수량", min_value=1, max_value=MAX_QUANTITY, value=1, step=1)
        note = st.text_input("메모 (선택)", placeholder="예: 프린팅 있음")
        submitted = st.form_submit_button("목록에 추가", use_container_width=True, type="primary")

        if submitted:
            if "선택하세요" in (kind, color, material):
                st.error("종류, 색상, 소재를 모두 선택해 주세요.")
            else:
                new_item = {
                    "종류": kind,
                    "색상": color,
                    "소재": material,
                    "오염 여부": stain,
                    "수량": int(quantity),
                    "추천 코스": get_item_course(kind, material),
                    "메모": note.strip() if note.strip() else "-",
                }
                status, msg = add_or_merge_laundry(basket, new_item)
                if status == "success":
                    st.success(msg)
                else:
                    st.warning(msg)
                st.rerun()

    if not st.session_state.confirm_reset:
        if st.button("전체 목록 초기화", use_container_width=True):
            if basket:
                st.session_state.confirm_reset = True
                st.rerun()
    else:
        st.caption("전체 목록을 비울까요?")
        r1, r2 = st.columns(2)
        with r1:
            if st.button("확인", use_container_width=True, type="primary"):
                st.session_state.laundry_list = []
                st.session_state.confirm_reset = False
                st.rerun()
        with r2:
            if st.button("취소", use_container_width=True):
                st.session_state.confirm_reset = False
                st.rerun()


# -------------------- 공통 화면 함수 --------------------
def metric_card(label, value, sub):
    st.markdown(f"""
    <div class="metric-card">
      <div class="metric-label">{label}</div>
      <div class="metric-value">{value}</div>
      <div class="metric-sub">{sub}</div>
    </div>
    """, unsafe_allow_html=True)


def show_item_list(items, allow_edit=True):
    if not items:
        st.info("표시할 세탁물이 없습니다.")
        return

    for item in items:
        original_idx = basket.index(item)
        memo_part = f" · 메모: {item['메모']}" if item["메모"] != "-" else ""

        if allow_edit:
            left, qty_col, minus_col, plus_col, del_col = st.columns([5.0, 1.0, 0.9, 0.9, 1.1])
        else:
            left, qty_col = st.columns([6.3, 1.2])

        with left:
            st.markdown(f"""
            <div class="item-card">
              <div class="item-name">{item['종류']}</div>
              <div class="item-meta">{item['색상']} · {item['소재']} · {item['오염 여부']}{memo_part}</div>
              <div style="margin-top:8px"><span class="pill">{item['추천 코스']}</span></div>
            </div>
            """, unsafe_allow_html=True)

        with qty_col:
            st.markdown(f"<div style='padding-top:22px;font-weight:700'>{item['수량']}개</div>", unsafe_allow_html=True)

        if allow_edit:
            with minus_col:
                st.markdown("<div style='padding-top:14px;'></div>", unsafe_allow_html=True)
                if st.button("-1", key=f"minus_{original_idx}", use_container_width=True):
                    if item["수량"] > 1:
                        item["수량"] -= 1
                    else:
                        basket.pop(original_idx)
                    st.rerun()
            with plus_col:
                st.markdown("<div style='padding-top:14px;'></div>", unsafe_allow_html=True)
                if st.button("+1", key=f"plus_{original_idx}", use_container_width=True):
                    if item["수량"] < MAX_QUANTITY:
                        item["수량"] += 1
                    st.rerun()
            with del_col:
                st.markdown("<div style='padding-top:14px;'></div>", unsafe_allow_html=True)
                if st.button("삭제", key=f"delete_{original_idx}", use_container_width=True):
                    basket.pop(original_idx)
                    st.rerun()


# -------------------- 상단 헤더 --------------------
st.markdown("""
<div class="hero">
  <div class="hero-title">세탁물 분류 및 세탁 가이드</div>
  <p class="hero-desc">세탁물을 등록해 이염·손상 충돌 여부를 확인하고 코스 및 관리 방법을 안내받습니다.</p>
</div>
""", unsafe_allow_html=True)


# -------------------- 페이지별 화면 --------------------
if page == "대시보드":
    st.subheader("세탁 현황")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("등록 항목", f"{len(basket)}건", "등록된 세탁물 종류")
    with c2:
        metric_card("전체 수량", f"{total_qty}개", "총 세탁물 개수")
    with c3:
        metric_card("분류 그룹", f"{len(groups)}개", "추천 분리 그룹 수")
    with c4:
        metric_card("주의 사항", f"{len(conflicts)}건", "확인할 충돌·관리 항목")

    st.markdown("### 세탁물 등록 현황")
    if basket:
        col_a, col_b = st.columns([1.15, 1])
        with col_a:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown("**최근 등록 목록**")
            show_item_list(basket[-4:], allow_edit=False)
            st.markdown('</div>', unsafe_allow_html=True)
        with col_b:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown("**분류 그룹 현황**")
            for group_name, items in groups.items():
                qty = sum(i["수량"] for i in items)
                st.write(f"**{group_name}**")
                st.progress(min(qty / max(total_qty, 1), 1.0), text=f"{qty}개")
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("### 먼저 확인할 사항")
        if conflicts:
            for conflict in conflicts[:3]:
                msg = f"**{conflict['title']}** · {conflict['action']}"
                if conflict["level"] == "error":
                    st.error(msg)
                elif conflict["level"] == "warning":
                    st.warning(msg)
                else:
                    st.info(msg)
        else:
            st.success("현재 등록된 세탁물에서 주요 주의 사항이 없습니다.")
    else:
        st.markdown("""
        <div class="panel" style="text-align:center;padding:36px 20px">
          <h3>등록된 세탁물이 없습니다</h3>
          <p style="color:#64748B">왼쪽 사이드바에서 세탁물을 추가하면 이곳에 현황이 표시됩니다.</p>
        </div>
        """, unsafe_allow_html=True)

elif page == "세탁물 관리":
    st.subheader("등록된 세탁물")
    st.caption("등록한 항목의 수량을 조절하거나 삭제할 수 있습니다.")
    if basket:
        search = st.text_input("세탁물 검색", placeholder="종류, 색상, 소재, 메모로 검색")
        filtered = [
            i for i in basket
            if search.lower() in f"{i['종류']} {i['색상']} {i['소재']} {i['메모']}".lower()
        ]
        show_item_list(filtered, allow_edit=True)
        st.caption(f"검색 결과 {len(filtered)}건 · 전체 {len(basket)}건")
    else:
        st.info("왼쪽 사이드바에서 세탁물을 먼저 등록해 주세요.")

elif page == "충돌 진단":
    st.subheader("세탁 조합 진단")
    st.caption("등록된 세탁물의 색상, 소재, 종류를 기준으로 분리 세탁 여부를 확인합니다.")
    if not basket:
        st.info("세탁물을 등록하면 조합 분석 결과가 표시됩니다.")
    else:
        if conflicts:
            st.markdown(f"**총 {len(conflicts)}개의 확인 사항이 있습니다.**")
            for conflict in conflicts:
                body = f"### {conflict['title']}\n\n**원인**  \n{conflict['reason']}\n\n**권장 조치**  \n{conflict['action']}"
                if conflict["level"] == "error":
                    st.error(body)
                elif conflict["level"] == "warning":
                    st.warning(body)
                else:
                    st.info(body)
        else:
            st.success("현재 등록된 조합에서 주요 주의 사항이 감지되지 않았습니다.")

        st.markdown("### 추천 분류 그룹")
        for group_name, items in groups.items():
            with st.expander(f"{group_name} · {sum(i['수량'] for i in items)}개", expanded=True):
                for item in items:
                    st.write(f"- {item['종류']} / {item['색상']} / {item['소재']} · {item['수량']}개")

elif page == "세탁 가이드":
    st.subheader("코스별 세탁물 추천")
    if not basket:
        st.info("세탁물을 등록하면 코스별 추천과 상세 가이드를 확인할 수 있습니다.")
    else:
        selected_course = st.selectbox("확인할 세탁 코스", COURSES)
        matched = [item for item in basket if item["추천 코스"] == selected_course]
        if matched:
            st.success(f"{selected_course}에 해당하는 세탁물: {sum(i['수량'] for i in matched)}개")
            for item in matched:
                st.write(f"- **{item['종류']}** ({item['색상']} · {item['소재']}) / {item['수량']}개")
        else:
            st.info(f"현재 목록에 {selected_course}로 분류된 세탁물이 없습니다.")

    st.divider()
    st.subheader("세탁물별 상세 관리 방법")
    if basket:
        for idx, item in enumerate(basket, 1):
            mat = MATERIAL_DETAILS.get(item["소재"], MATERIAL_DETAILS["기타"])
            kind_info = KIND_GUIDES.get(item["종류"], KIND_GUIDES["기타"])
            with st.expander(f"{idx}. {item['종류']} · {item['색상']} · {item['소재']} · {item['수량']}개"):
                a, b = st.columns(2)
                with a:
                    st.markdown("**세탁 전 확인**")
                    st.write(f"세탁 방식: {mat['method']}")
                    st.write(f"물 온도: {mat['temp']}")
                    st.write(f"세탁망: {mat['net']}")
                    st.write(f"종류 기준: {kind_info['wash']}")
                with b:
                    st.markdown("**세탁 후 관리**")
                    st.write(f"건조기: {mat['dryer']}")
                    st.write(f"건조 기준: {kind_info['dry']}")
                    st.write(f"섬유유연제: {mat['softener']}")
                    st.write(f"표백제: {mat['bleach']}")
                if item["오염 여부"] == "얼룩 있음":
                    st.warning("얼룩이 체크되어 있습니다. 세탁 전 부분 처리를 확인하세요.")
                if item["메모"] != "-":
                    st.caption(f"메모: {item['메모']}")
    else:
        st.info("세탁물을 등록하면 개별 관리 방법이 표시됩니다.")

    st.divider()
    st.subheader("세제·유연제 권장량 기준")
    st.caption("LG전자 안내 및 다우니 표준 사용량 참고 기준 (제품·세탁기 용량에 따라 다를 수 있음)")
    st.table(DETERGENT_TABLE)

st.divider()
st.caption("본 안내는 입력 정보를 바탕으로 한 참고용입니다. 실제 세탁 전에는 의류에 부착된 세탁 표시를 우선 확인하세요.")