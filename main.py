import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="8云AI报价平台", layout="wide", page_icon="☁️")

# 全局样式
st.markdown("""
<style>
    .metric-card {background: linear-gradient(90deg, #f8f9fa, #ffffff); padding: 18px; border-radius: 12px; 
                  border: 1px solid #e0e0e0; text-align: center; box-shadow: 0 4px 12px rgba(0,0,0,0.1);}
    .main-header {font-size: 28px; font-weight: bold; color: #1E3A8A;}
</style>
""", unsafe_allow_html=True)

# 侧边栏导航（符合原型图）
with st.sidebar:
    st.title("☁️ 多云管理平台")
    st.markdown("---")
    page = st.radio("核心模块", [
        "📊 概览",
        "🔍 多云价格对比",
        "🏗️ Landing Zone",
        "🔄 迁移服务",
        "📦 大数据模块",
        "📜 IaC设计",
        "🤖 AI SOW生成"
    ])

# ==================== 概览页 ====================
if page == "📊 概览":
    st.markdown('<p class="main-header">系统总览</p>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("总报价 (万元)", "¥142.8", "↑12.5%")
    with col2:
        st.metric("总人天", "86", "↓5")
    with col3:
        st.metric("推荐云平台", "阿里云", "性价比最高")
    with col4:
        st.metric("项目数量", "7", "本月")

    st.subheader("云平台概览")
    cloud_cols = st.columns(8)
    clouds = ["AWS", "Azure", "GCP", "阿里云", "腾讯云", "火山", "华为云", "其他"]
    for i, c in enumerate(cloud_cols):
        with c:
            st.metric(clouds[i], f"{10+i}方案", f"{15+2*i}报价")

# ==================== 多云价格对比 (核心) ====================
elif page == "🔍 多云价格对比":
    st.title("多云价格对比 & 报价")
    
    col1, col2, col3 = st.columns([7, 3, 2])
    with col1:
        st.caption(f"数据更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    with col2:
        st.button("🔄 刷新最新价格", type="primary")
    with col3:
        st.button("📤 导出报告", type="secondary")

    # 价格卡片
    st.subheader("实时报价")
    price_cols = st.columns(5)
    clouds = ["阿里云 ACK", "腾讯云 TKE", "华为云 CCE", "AWS EKS", "Azure AKS"]
    prices = [0.462, 0.485, 0.501, 0.592, 0.607]
    monthly = [3326.40, 3492.00, 3607.20, 4262.40, 4370.40]

    for i, col in enumerate(price_cols):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h4>{clouds[i]}</h4>
                <h2>¥{prices[i]:.3f} /小时</h2>
                <p>¥{monthly[i]:,.2f} /月</p>
            </div>
            """, unsafe_allow_html=True)

    # 配置面板
    st.subheader("对比配置")
    c1, c2 = st.columns(2)
    with c1:
        region = st.selectbox("地域", ["华东1（杭州）", "广州", "华东-上海一", "香港"])
        spec = st.selectbox("实例规格", ["4 vCPU 16 GiB", "8 vCPU 32 GiB"])
    with c2:
        disk = st.selectbox("系统盘", ["40~50 GiB"])
        nodes = st.number_input("节点数量", value=1)

    # 成本明细表
    st.subheader("成本明细（按月）")
    cost_data = pd.DataFrame({
        "成本项": ["计算费用", "存储费用", "网络费用", "其他费用", "总成本"],
        "阿里云 ACK": [298.8, 56, 45.6, 26, 426.4],
        "腾讯云 TKE": [312, 60, 48, 28, 448],
        "华为云 CCE": [322.2, 58, 46, 28, 454.2],
        "AWS EKS": [380.2, 64, 56, 42, 542.2],
        "Azure AKS": [401.2, 68, 58, 42, 569.2]
    })
    st.dataframe(cost_data, use_container_width=True, hide_index=True)

    # ROI
    st.subheader("ROI分析（3年）")
    r1, r2 = st.columns(2)
    with r1:
        st.metric("最低成本方案", "阿里云 ACK", "¥11,977")
    with r2:
        st.metric("预计节省", "¥5,142", "33.51%")

# ==================== Landing Zone ====================
elif page == "🏗️ Landing Zone":
    st.title("Landing Zone 报价模块")
    st.subheader("配置参数")
    accounts = st.slider("账号数量", 1, 10, 1)
    vpcs = st.slider("每个账号VPC数量", 1, 10, 3)
    
    col1, col2 = st.columns(2)
    with col1:
        st.checkbox("IAM策略", value=True)
        st.checkbox("安全基线", value=True)
    with col2:
        st.checkbox("监控告警", value=True)
        st.checkbox("合规模板", value=True)
    
    st.success(f"预计人天：{accounts*8 + vpcs*5} 人天 | 总报价：¥{(accounts*8 + vpcs*5)*1200:,} 元")

# ==================== 其他模块（按PRD扩展） ====================
elif page == "🔄 迁移服务":
    st.title("迁移服务报价")
    st.info("支持VM、数据库、存储迁移...（开发中）")

elif page == "📦 大数据模块":
    st.title("大数据模块报价")
    st.info("集群配置、任务量、SLA...（开发中）")

elif page == "📜 IaC设计":
    st.title("IaC设计交付")
    st.info("Terraform/OpenTofu脚本生成...（开发中）")

elif page == "🤖 AI SOW生成":
    st.title("AI SOW 生成")
    project_desc = st.text_area("请输入项目描述", "客户计划使用阿里云构建Landing Zone，包含网络、安全、监控模块...")
    if st.button("🚀 生成SOW文档"):
        with st.spinner("AI正在生成专业SOW..."):
            st.success("生成完成！")
            st.markdown("""
            **项目SOW（工作说明书）**

            1. 项目背景  
            2. 技术架构设计  
            3. 实施计划与人天估算  
            4. 交付物清单  
            5. 时间计划与验收标准
            """)

# 页脚
st.caption("8云AI报价平台 v1.0 | 单人可操作 | 轻量级部署")
