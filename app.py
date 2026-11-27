import random
import time
import streamlit as st

# ==========================================
# 核心概念 1：页面配置与基础标题
# ==========================================
st.set_page_config(
    page_title="SG 校园食堂大转盘",
    page_icon="🍜",
    layout="centered",
)

# 预设新加坡高校食堂档口数据（静态 Seed Data，保证打开即用）
DEFAULT_STALLS = [
    {
        "campus": "NUS",
        "canteen": "The Deck (Arts)",
        "stall": "酿豆腐 Yong Tau Foo",
        "dish": "干捞面 + 6 样配菜",
        "price": 5.2,
        "ac": False,
        "halal": False,
        "veg": True,
        "note": "下课人多但出餐超快，性价比之王。",
    },
    {
        "campus": "NUS",
        "canteen": "Frontier (Science)",
        "stall": "台湾卤肉饭 / 鸡排饭",
        "dish": "香酥鸡排饭 + 半熟蛋",
        "price": 5.8,
        "ac": True,
        "halal": False,
        "veg": False,
        "note": "有冷气救命，赶完 Lab 来一份瞬间回血。",
    },
    {
        "campus": "NUS",
        "canteen": "Fine Food (UTown)",
        "stall": "麻辣香锅 Mala Hotpot",
        "dish": "中辣五花肉 + 藕片 + 宽粉",
        "price": 8.5,
        "ac": True,
        "halal": False,
        "veg": False,
        "note": "黑客松熬夜前聚餐首选，注意别拿太重超预算！",
    },
    {
        "campus": "NUS",
        "canteen": "Techno Edge (Engineering)",
        "stall": "Western Grill 西餐",
        "dish": "黑椒鸡扒配薯条与玉米",
        "price": 6.5,
        "ac": False,
        "halal": True,
        "veg": False,
        "note": "分量实在，工科男工科女的快乐老家。",
    },
    {
        "campus": "NUS",
        "canteen": "PGP Aircon Canteen",
        "stall": "川味面馆",
        "dish": "红烧牛肉面 / 酸辣粉",
        "price": 6.0,
        "ac": True,
        "halal": False,
        "veg": False,
        "note": "住宿舍不想走远时的温暖慰藉。",
    },
    {
        "campus": "NTU",
        "canteen": "North Spine Koufu",
        "stall": "韩式石锅拌饭 / 部队锅",
        "dish": "泡菜牛肉石锅拌饭",
        "price": 6.8,
        "ac": True,
        "halal": False,
        "veg": False,
        "note": "课间 15 分钟冲刺吃一口刚好，冷气足。",
    },
    {
        "campus": "NTU",
        "canteen": "Canteen 2",
        "stall": "Ayam Penyet 印尼炸鸡",
        "dish": "脆皮炸鸡配特制辣椒酱",
        "price": 5.5,
        "ac": False,
        "halal": True,
        "veg": False,
        "note": "NTU 传说级排队档口，外酥里嫩。",
    },
    {
        "campus": "NTU",
        "canteen": "North Spine Koufu",
        "stall": "杂菜饭 Cai Fan",
        "dish": "两肉一菜 + 淋咖喱汁",
        "price": 4.5,
        "ac": True,
        "halal": False,
        "veg": True,
        "note": "月底省钱救星，五块钱以内稳稳吃饱。",
    },
    {
        "campus": "NTU",
        "canteen": "Canteen 11",
        "stall": "四川麻辣烫 / 砂锅菜",
        "dish": "番茄肥牛砂锅配米饭",
        "price": 6.2,
        "ac": False,
        "halal": False,
        "veg": False,
        "note": "雨天走去吃一碗热汤特别治愈。",
    },
    {
        "campus": "NTU",
        "canteen": "Crespion Canteen",
        "stall": "Japenese Food and Salad",
        "dish": "Curry Udon",
        "price": 5.8,
        "ac": False,
        "halal": False,
        "veg": False,
        "note": "下午还要上课怕犯困？吃点清爽的不容易 Food Coma。",
    },
]

# ==========================================
# 核心概念 2：使用 st.session_state 记住页面状态
# （网页每次点击按钮都会重新运行 Python 脚本，
#   存在 session_state 里的变量才不会丢失）
# ==========================================
if "current_pick" not in st.session_state:
    st.session_state.current_pick = None
if "history" not in st.session_state:
    st.session_state.history = []
if "custom_stalls" not in st.session_state:
    st.session_state.custom_stalls = []

st.title("🍜 今天去哪个 Canteen 吃什么？")
st.caption("新加坡大学生防选择困难神器 · 第 1 周 Streamlit 实战小网页")

# ==========================================
# 核心概念 3：容器与多列布局（适配电脑和手机）
# ==========================================
with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        campus_filter = st.selectbox(
            "📍 选择校区",
            ["全部校区 (NUS + NTU)", "NUS", "NTU"],
        )
    with col2:
        max_budget = st.slider(
            "💰 最高预算 (SGD)",
            min_value=4.0,
            max_value=12.0,
            value=8.5,
            step=0.5,
            format="$%.1f",
        )

    c1, c2, c3 = st.columns(3)
    with c1:
        need_ac = st.checkbox("❄️ 只要有冷气")
    with c2:
        need_halal = st.checkbox("🌙 Halal")
    with c3:
        need_veg = st.checkbox("🥬 可选素食")

# 合并预设档口和用户自己新增的档口
all_stalls = DEFAULT_STALLS + st.session_state.custom_stalls

# 按条件过滤候选档口
candidates = []
for item in all_stalls:
    if campus_filter != "全部校区 (NUS + NTU)" and item["campus"] != campus_filter:
        continue
    if item["price"] > max_budget:
        continue
    if need_ac and not item["ac"]:
        continue
    if need_halal and not item["halal"]:
        continue
    if need_veg and not item["veg"]:
        continue
    candidates.append(item)

st.caption(f"当前符合条件的候选档口：**{len(candidates)}** 家")

# ==========================================
# 核心操作：点击按钮触发“转盘滚动”效果
# ==========================================
spin_clicked = st.button(
    "🎲 帮我转一下！决定今天吃啥",
    type="primary",
    width="stretch",
    disabled=(len(candidates) == 0),
)

if len(candidates) == 0:
    st.warning("没有完全符合条件的档口啦，试试把预算调高一点或取消部分筛选条件。")

# 占位容器：用来在抽奖瞬间做文字滚动动画
roller_slot = st.empty()

if spin_clicked and candidates:
    for _ in range(8):
        preview = random.choice(candidates)
        roller_slot.info(f"🎡 正在转动命运的餐盘... **{preview['canteen']} · {preview['stall']}**")
        time.sleep(0.08)

    chosen = random.choice(candidates)
    roller_slot.empty()
    st.session_state.current_pick = chosen
    st.session_state.history.append(chosen)
    st.balloons()
    st.toast(f"就决定是你了：{chosen['stall']}！", icon="🎉")

# ==========================================
# 核心概念 4：条件渲染与循环列表展示
# ==========================================
st.divider()

if st.session_state.current_pick is None:
    st.info("👆 选好校区和预算，点上面的绿色/红色大按钮，马上帮你决定今天吃什么！")
else:
    pick = st.session_state.current_pick
    with st.container(border=True):
        st.subheader(f"🏆 今日天选：{pick['stall']}")
        m1, m2, m3 = st.columns(3)
        m1.metric("校区", pick["campus"])
        m2.metric("食堂", pick["canteen"])
        m3.metric("参考价", f"S${pick['price']:.2f}")

        st.markdown(f"**推荐菜品**：{pick['dish']}")
        st.markdown(f"**为什么选它**：{pick['note']}")

        tags = []
        if pick["ac"]:
            tags.append("❄️ 有冷气")
        if pick["halal"]:
            tags.append("🌙 Halal")
        if pick["veg"]:
            tags.append("🥬 有素食")
        if tags:
            st.caption("标签：" + " · ".join(tags))

# 允许用户自定义添加新档口
with st.expander("➕ 想加入你最常吃的私藏档口？（点我展开）"):
    with st.form("add_stall_form", clear_on_submit=True):
        f1, f2 = st.columns(2)
        with f1:
            new_campus = st.selectbox("校区", ["NUS", "NTU"], key="new_campus")
            new_canteen = st.text_input("食堂名称", placeholder="例如：Frontier / Canteen 1")
            new_stall = st.text_input("档口名称", placeholder="例如：阿婆板面")
        with f2:
            new_dish = st.text_input("推荐菜", placeholder="例如：干拌板面加蛋")
            new_price = st.number_input("参考价格 (SGD)", min_value=2.0, max_value=20.0, value=5.0, step=0.5)
            new_ac = st.checkbox("有冷气", value=False)
        submitted = st.form_submit_button("加入转盘列表")
        if submitted:
            if not new_canteen.strip() or not new_stall.strip():
                st.error("请至少填写「食堂名称」和「档口名称」哦！")
            else:
                st.session_state.custom_stalls.append(
                    {
                        "campus": new_campus,
                        "canteen": new_canteen.strip(),
                        "stall": new_stall.strip(),
                        "dish": new_dish.strip() or "招牌套餐",
                        "price": float(new_price),
                        "ac": new_ac,
                        "halal": False,
                        "veg": False,
                        "note": "你自己加进转盘的私藏好店！",
                    }
                )
                st.success(f"已将「{new_stall.strip()}」加入候选转盘！")
                st.rerun()

# 用 for 循环展示历史记录
if st.session_state.history:
    h_col1, h_col2 = st.columns([3, 1])
    with h_col1:
        st.subheader(f"📜 本次抽签记录（共 {len(st.session_state.history)} 次）")
    with h_col2:
        if st.button("🗑️ 清空记录", width="stretch"):
            st.session_state.history = []
            st.session_state.current_pick = None
            st.rerun()

    for idx, record in enumerate(reversed(st.session_state.history), start=1):
        st.write(
            f"{idx}. **{record['campus']} · {record['canteen']}** — "
            f"{record['stall']}（S${record['price']:.2f}）"
        )
