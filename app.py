import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# 设置页面配置
st.set_page_config(
    page_title="我的第一个 AI 作品",
    page_icon="💱",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 侧边栏说明
with st.sidebar:
    st.title("📚 项目说明")
    st.markdown("---")
    st.markdown("""
    ### 🎯 项目简介
    这是一个 **AI 实战练习项目**，用于学习和实践 Streamlit 网页应用开发。
    
    ### ✨ 功能特点
    - 💰 人民币转美元
    - 💶 人民币转欧元
    - 💴 人民币转日元
    - 🎨 简洁美观的界面
    - ⚡ 实时转换计算
    
    ### 📖 技术栈
    - **Python 3.x**
    - **Streamlit** - 网页界面框架
    
    ### 💡 使用说明
    在输入框中输入人民币金额，系统会自动计算并显示对应的美元、欧元和日元金额。
    
    ---
    **注意**: 当前使用的是固定汇率，实际汇率可能有所不同。
    """)
    st.markdown("---")
    st.subheader("⚙️ 转换设置")
    cny_amount = st.number_input(
        "请输入人民币金额 (CNY)",
        min_value=0.0,
        value=100.0,
        step=0.01,
        format="%.2f",
        help="输入要转换的人民币金额"
    )

# 主界面
st.title("💱 我的第一个 AI 作品")

# 实时更新时间显示
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
st.markdown(f"<div style='text-align: right; color: #666; font-size: 0.9em;'>🕐 实时更新时间: {current_time}</div>", unsafe_allow_html=True)

st.markdown("---")

# 汇率设置（可以根据实际情况调整）
USD_RATE = 0.14  # 1 CNY = 0.14 USD (约 7.14 CNY = 1 USD)
EUR_RATE = 0.13  # 1 CNY = 0.13 EUR (约 7.69 CNY = 1 EUR)
JPY_RATE = 20.0  # 1 CNY = 20.0 JPY (约 0.05 CNY = 1 JPY)

# 显示当前汇率
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("💵 美元汇率", f"1 CNY = {USD_RATE:.4f} USD")
with col2:
    st.metric("💶 欧元汇率", f"1 CNY = {EUR_RATE:.4f} EUR")
with col3:
    st.metric("💴 日元汇率", f"1 CNY = {JPY_RATE:.2f} JPY")

st.markdown("---")

# 转换按钮
if st.button("🔄 转换", type="primary", use_container_width=True):
    if cny_amount > 0:
        # 计算转换结果
        usd_amount = cny_amount * USD_RATE
        eur_amount = cny_amount * EUR_RATE
        jpy_amount = cny_amount * JPY_RATE
        
        # 显示结果
        st.markdown("### 📊 转换结果")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.success(f"""
            **美元 (USD)**
            
            💵 **{usd_amount:,.2f} USD**
            """)
        
        with col2:
            st.info(f"""
            **欧元 (EUR)**
            
            💶 **{eur_amount:,.2f} EUR**
            """)
        
        with col3:
            st.warning(f"""
            **日元 (JPY)**
            
            💴 **{jpy_amount:,.2f} JPY**
            """)
        
        # 显示详细信息
        st.markdown("---")
        with st.expander("📋 详细计算过程"):
            st.write(f"**输入金额**: {cny_amount:,.2f} CNY")
            st.write(f"**美元转换**: {cny_amount:,.2f} × {USD_RATE:.4f} = {usd_amount:,.2f} USD")
            st.write(f"**欧元转换**: {cny_amount:,.2f} × {EUR_RATE:.4f} = {eur_amount:,.2f} EUR")
            st.write(f"**日元转换**: {cny_amount:,.2f} × {JPY_RATE:.2f} = {jpy_amount:,.2f} JPY")
    else:
        st.warning("⚠️ 请输入大于 0 的金额")

# 自动转换（当输入值改变时）
if cny_amount > 0:
    usd_amount = cny_amount * USD_RATE
    eur_amount = cny_amount * EUR_RATE
    jpy_amount = cny_amount * JPY_RATE
    
    st.markdown("---")
    st.markdown("### 📊 实时转换结果")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("美元 (USD)", f"{usd_amount:,.2f}", delta=None)
    
    with col2:
        st.metric("欧元 (EUR)", f"{eur_amount:,.2f}", delta=None)
    
    with col3:
        st.metric("日元 (JPY)", f"{jpy_amount:,.2f}", delta=None)

# 汇率走势（模拟数据）
mock_usd_cny = [7.12, 7.10, 7.15, 7.18, 7.14, 7.16, 7.20]
dates = [
    (datetime.now() - timedelta(days=i)).strftime("%m-%d")
    for i in range(6, -1, -1)
]
trend_df = pd.DataFrame({
    "日期": dates,
    "USD/CNY": mock_usd_cny
})

st.markdown("---")
st.markdown("### 📈 过去 7 天人民币兑美元汇率走势（模拟数据）")
st.line_chart(trend_df.set_index("日期"))

# 页脚
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #888;'>"
    "💡 这是一个 AI 实战练习项目 | 使用 Streamlit 构建<br/>"
    "✨ 由 AI 驱动的智能金融助手"
    "</div>",
    unsafe_allow_html=True
)
