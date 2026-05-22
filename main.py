import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="8云AI报价平台", layout="wide", page_icon="☁️")

st.markdown("""
<style>
.metric-card {
    background: linear-gradient(90deg, #f8f9fa, #ffffff);
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e0e0e0;
    text-align: center;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("☁️ 8云AI报价平台")
    page = st.radio("导航", ["📊 概览", "🔍 多云价格对比"])

if page == "📊 概览":
    st.title("🎯 系统概览")
    st.success("✅ Demo 已成功部署！")
    st.balloons()
    
    cols = st.columns(4)
    with cols[0]: st.metric("云平台", "8", "支持")
    with cols[1]: st.metric("报价单", "24", "+5")
    with cols[2]: st.metric("平均节省", "31%", "ROI")
    with cols[3]: st.metric("模式", "单人", "架构师")

elif page == "🔍 多云价格对比":
    st.title("🔍 多云价格对比 & 报价")
    
    st.caption(f"数据更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    # 价格卡片
    cols = st.columns(5)
    clouds = ["阿里云 ACK", "腾讯云 TKE", "华为云 CCE", "AWS EKS", "Azure AKS"]
    prices = [0.462, 0.485, 0.501, 0.592, 0.607]
    monthly = [3326.40, 3492.00, 3607.20, 4262.40, 4370.40]

    for i, col in enumerate(cols):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h4>{clouds[i]}</h4>
                <h2>¥{prices[i]:.3f} /小时</h2>
                <p>¥{monthly[i]:,.2f} /月</p>
            </div>
            """, unsafe_allow_html=True)

    st.success("**推荐方案：阿里云 ACK**  3年预计节省 ¥5,142（33.51%）")
