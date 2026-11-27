
import streamlit as st
import pandas as pd
from datetime import datetime

# =========================
# 1. 網頁設定
# =========================

st.set_page_config(
    page_title="班級飲料團購統計 App",
    page_icon="🥤",
    layout="wide"
)

# =========================
# 2. 飲料菜單
# =========================

menu = {
    "珍珠奶茶": 60,
    "四季春茶": 35,
    "茉莉綠茶": 35,
    "多多綠茶": 50,
    "紅茶拿鐵": 60,
    "冬瓜檸檬": 50,
    "百香果綠茶": 55,
    "烏龍奶茶": 55,
    "檸檬紅茶": 45,
    "蜂蜜綠茶": 50
}

# =========================
# 3. 初始化訂單資料
# =========================

if "orders" not in st.session_state:
    st.session_state.orders = []

# =========================
# 4. 網頁標題
# =========================

st.title("🥤 班級飲料團購統計系統")

st.write(
    "歡迎使用班級飲料團購系統！"
    "選擇喜歡的飲料，讓我們一起完成班級團購。"
)

st.divider()

# =========================
# 5. 側邊欄
# =========================

page = st.sidebar.radio(
    "📌 功能選單",
    [
        "🏠 首頁",
        "📝 我要訂購",
        "📋 訂單總覽",
        "📊 團購統計"
    ]
)

# =========================
# 6. 首頁
# =========================

if page == "🏠 首頁":

    st.header("🏠 班級飲料團購首頁")

    st.info("請到左側功能選單選擇要使用的功能。")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "訂購人數",
        len(set(
            order["姓名"]
            for order in st.session_state.orders
        ))
    )

    col2.metric(
        "訂購總杯數",
        sum(
            order["數量"]
            for order in st.session_state.orders
        )
    )

    total_money = sum(
        order["總金額"]
        for order in st.session_state.orders
    )

    col3.metric(
        "團購總金額",
        f"${total_money}"
    )

    st.subheader("🥤 今日飲料菜單")

    menu_df = pd.DataFrame(
        [
            {"飲料名稱": name, "價格": f"${price}"}
            for name, price in menu.items()
        ]
    )

    st.dataframe(
        menu_df,
        use_container_width=True,
        hide_index=True
    )

# =========================
# 7. 我要訂購
# =========================

elif page == "📝 我要訂購":

    st.header("📝 飲料訂購表單")

    with st.form("order_form"):

        name = st.text_input(
            "請輸入姓名",
            placeholder="例如：王小明"
        )

        drink = st.selectbox(
            "請選擇飲料",
            list(menu.keys())
        )

        price = menu[drink]

        st.write(f"飲料價格：**${price}**")

        sugar = st.selectbox(
            "甜度",
            ["正常糖", "少糖", "半糖", "微糖", "無糖"]
        )

        ice = st.selectbox(
            "冰塊",
            ["正常冰", "少冰", "微冰", "去冰", "常溫", "熱飲"]
        )

        quantity = st.number_input(
            "購買數量",
            min_value=1,
            max_value=20,
            value=1,
            step=1
        )

        note = st.text_input(
            "備註（選填）",
            placeholder="例如：珍珠另外放"
        )

        submitted = st.form_submit_button(
            "🛒 確認送出訂單",
            use_container_width=True
        )

        if submitted:

            if name.strip() == "":
                st.error("請先輸入姓名！")

            else:

                total = price * quantity

                order = {
                    "姓名": name.strip(),
                    "飲料": drink,
                    "單價": price,
                    "甜度": sugar,
                    "冰塊": ice,
                    "數量": int(quantity),
                    "總金額": total,
                    "備註": note,
                    "訂購時間": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                }

                st.session_state.orders.append(order)

                st.success(
                    f"訂購成功！{name} 訂購 {drink} {quantity} 杯，"
                    f"總金額 ${total} 元。"
                )

# =========================
# 8. 訂單總覽
# =========================

elif page == "📋 訂單總覽":

    st.header("📋 全班訂單總覽")

    if len(st.session_state.orders) == 0:

        st.warning("目前還沒有任何訂單。")

    else:

        df = pd.DataFrame(st.session_state.orders)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("🔍 查詢訂單")

        search_name = st.text_input(
            "輸入姓名查詢"
        )

        if search_name:

            result = df[
                df["姓名"].str.contains(
                    search_name,
                    case=False,
                    na=False
                )
            ]

            st.dataframe(
                result,
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        if st.button("🗑️ 清空所有訂單"):

            st.session_state.orders = []

            st.rerun()

# =========================
# 9. 團購統計
# =========================

elif page == "📊 團購統計":

    st.header("📊 班級飲料團購統計")

    if len(st.session_state.orders) == 0:

        st.warning("目前沒有訂單，無法統計。")

    else:

        df = pd.DataFrame(st.session_state.orders)

        # 總訂購杯數
        total_quantity = df["數量"].sum()

        # 總金額
        total_money = df["總金額"].sum()

        # 訂購人數
        people = df["姓名"].nunique()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "訂購人數",
            f"{people} 人"
        )

        col2.metric(
            "總訂購杯數",
            f"{total_quantity} 杯"
        )

        col3.metric(
            "總金額",
            f"${total_money} 元"
        )

        st.divider()

        # 各飲料數量統計
        st.subheader("🥤 各飲料訂購數量")

        drink_count = (
            df.groupby("飲料")["數量"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(drink_count)

        # 各飲料統計表
        st.subheader("📋 飲料統計明細")

        drink_table = (
            df.groupby("飲料")
            .agg(
                訂購杯數=("數量", "sum"),
                總金額=("總金額", "sum")
            )
            .reset_index()
        )

        st.dataframe(
            drink_table,
            use_container_width=True,
            hide_index=True
        )

        # 各人金額
        st.subheader("💰 每位同學應付金額")

        personal_total = (
            df.groupby("姓名")["總金額"]
            .sum()
            .reset_index()
        )

        personal_total.columns = [
            "姓名",
            "應付金額"
        ]

        st.dataframe(
            personal_total,
            use_container_width=True,
            hide_index=True
        )

        # 下載 CSV
        st.subheader("📥 下載訂單資料")

        csv = df.to_csv(
            index=False,
            encoding="utf-8-sig"
        )

        st.download_button(
            label="下載全班訂單 CSV",
            data=csv,
            file_name="class_drink_orders.csv",
            mime="text/csv"
        )

# =========================
# 10. 頁尾
# =========================

st.divider()

st.caption(
    "🥤 班級飲料團購統計 App | "
    "使用 Python、Streamlit、Pandas 製作"
)
