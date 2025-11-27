import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------------
st.set_page_config(
    page_title="Tumaini Foundation Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------------
# TITLE
# --------------------------------------------------------
st.title("🎯 Tumaini Foundation - Training Program Dashboard")
st.markdown("---")

# --------------------------------------------------------
# LOAD REAL DATA
# --------------------------------------------------------
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("tumaini_data.csv")

        # Convert numeric columns
        numeric_cols = [
            "Age", "Children_Count", "Training_Duration_Weeks", "Attendance_Rate",
            "Training_Cost_KSh", "Income_Before_KSh", "Income_After_6Months_KSh",
            "Income_After_12Months_KSh", "Confidence_Improvement",
            "Skill_Improvement", "Overall_Satisfaction",
            "Customers_Served_Monthly", "Income_Increase_6Months_KSh",
            "Income_Increase_12Months_KSh", "Income_Increase_Percentage"
        ]
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        # Convert boolean-like columns
        bool_cols = ["Training_Completion", "Business_Started", "Sustained_Improvement"]
        for col in bool_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.upper().map({"TRUE": True, "FALSE": False})

        return df

    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        return pd.DataFrame()

df = load_data()

# --------------------------------------------------------
# SUCCESS MESSAGE
# --------------------------------------------------------
st.success(f"✅ Data loaded successfully! {len(df)} participant records found.")

# --------------------------------------------------------
# KPIs
# --------------------------------------------------------
st.subheader("📈 Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Participants", len(df))

with col2:
    comp_rate = df["Training_Completion"].mean() * 100
    st.metric("Completion Rate", f"{comp_rate:.1f}%")

with col3:
    avg_inc = df["Income_Increase_12Months_KSh"].mean()
    st.metric("Avg Income Increase (12 Months)", f"KSh {avg_inc:,.0f}")

with col4:
    biz_rate = df["Business_Started"].mean() * 100
    st.metric("Business Start Rate", f"{biz_rate:.1f}%")

st.markdown("---")

# --------------------------------------------------------
# CHART 1: Income Increase by Program
# --------------------------------------------------------
st.subheader("💰 Income Increase by Program")

program_income = df.groupby("Program")["Income_Increase_12Months_KSh"].mean().sort_values()

fig1 = px.bar(
    x=program_income.values,
    y=program_income.index,
    orientation="h",
    title="Average Income Increase After 12 Months",
    labels={"x": "Income Increase (KSh)", "y": "Program"},
    color=program_income.values,
    color_continuous_scale="Blues"
)
st.plotly_chart(fig1, use_container_width=True)

with st.expander("📘 Summary Analysis: Income Increase by Program"):
    st.write("""
    - This chart shows which training programs lead to the highest income improvements after 12 months.
    - Programs such as **Entrepreneurship**, **Basic Computing**, and **Tailoring** generally show strong income growth.
    - This suggests that practical and skills-based courses have the highest long-term financial impact.
    """)

# --------------------------------------------------------
# CHART 2: Completion Rates
# --------------------------------------------------------
st.subheader("✅ Training Completion Rates")

completion_rates = (df.groupby("Program")["Training_Completion"].mean() * 100).sort_values()

fig2 = px.bar(
    x=completion_rates.values,
    y=completion_rates.index,
    orientation="h",
    title="Program Completion Rates",
    labels={"x": "Completion Rate (%)", "y": "Program"},
    color=completion_rates.values,
    color_continuous_scale="Greens"
)
st.plotly_chart(fig2, use_container_width=True)

with st.expander("📘 Summary Analysis: Completion Rates"):
    st.write("""
    - Completion rates indicate how many participants finish each program successfully.
    - The majority of programs show **strong completion levels**, indicating effective training and commitment by participants.
    - Higher completion rates often correlate with better employment and income outcomes.
    """)

# --------------------------------------------------------
# CHART 3: Employment Transformation
# --------------------------------------------------------
st.subheader("👥 Employment Status Transformation")

colA, colB = st.columns(2)

with colA:
    before = df["Employment_Status_Before"].value_counts()
    fig_before = px.pie(
        values=before.values,
        names=before.index,
        title="Employment Status Before Training",
        color_discrete_sequence=px.colors.sequential.Reds
    )
    st.plotly_chart(fig_before, use_container_width=True)

with colB:
    after = df["Employment_Status_After"].value_counts()
    fig_after = px.pie(
        values=after.values,
        names=after.index,
        title="Employment Status After Training",
        color_discrete_sequence=px.colors.sequential.Greens
    )
    st.plotly_chart(fig_after, use_container_width=True)

with st.expander("📘 Summary Analysis: Employment Transformation"):
    st.write("""
    - This comparison clearly shows a shift from **unemployment and casual labor** to **employment and self-employment**.
    - The training programs have a measurable impact on participants' employability.
    - More participants moved into stable income-generating opportunities after completing their training.
    """)

# --------------------------------------------------------
# CHART 4: Business Startup Success
# --------------------------------------------------------
st.subheader("🚀 Business Startup Success")

business_success = (df.groupby("Program")["Business_Started"].mean() * 100).sort_values()

fig4 = px.bar(
    x=business_success.values,
    y=business_success.index,
    orientation="h",
    title="Business Startup Rates by Program",
    labels={"x": "Business Start Rate (%)", "y": "Program"},
    color=business_success.values,
    color_continuous_scale="Oranges"
)
st.plotly_chart(fig4, use_container_width=True)

with st.expander("📘 Summary Analysis: Business Startup Performance"):
    st.write("""
    - This visualization highlights how many participants launched businesses after training.
    - Entrepreneurship-based programs show the strongest business formation outcomes.
    - High business start-up success shows the program’s impact on financial independence.
    """)

st.markdown("---")

# --------------------------------------------------------
# KEY INSIGHTS SECTION
# --------------------------------------------------------
st.header("💡 Key Insights & Findings")

# Insight 1
st.subheader("🎯 Insight 1: Income Growth Performance")
colX, colY = st.columns(2)

with colX:
    best_prog = df.groupby("Program")["Income_Increase_Percentage"].mean().idxmax()
    best_growth = df.groupby("Program")["Income_Increase_Percentage"].mean().max()
    st.info(f"📌 **Highest Income Growth:** {best_prog} ({best_growth:.1f}%)")

with colY:
    low_prog = df.groupby("Program")["Income_Increase_Percentage"].mean().idxmin()
    low_growth = df.groupby("Program")["Income_Increase_Percentage"].mean().min()
    st.warning(f"📌 **Lowest Income Growth:** {low_prog} ({low_growth:.1f}%)")

# Insight 2
st.subheader("📊 Insight 2: Employment Impact")
employment_change = (
    (df["Employment_Status_After"] != "Unemployed").mean() -
    (df["Employment_Status_Before"] != "Unemployed").mean()
)
st.success(f"✔ **Employment Improvement:** {employment_change:.1%} increase in participants gaining employment")

# Insight 3
st.subheader("💼 Insight 3: Entrepreneurship Outcomes")
biz_df = df[df["Business_Started"] == True]
if len(biz_df) > 0:
    avg_biz_gain = biz_df["Income_Increase_Percentage"].mean()
    st.info(f"✔ Participants who started businesses achieved **{avg_biz_gain:.1f}%** income growth on average")

# Insight 4
st.subheader("🎓 Insight 4: Training Completion Impact")
comp = df[df["Training_Completion"] == True]
ncomp = df[df["Training_Completion"] == False]
if len(comp) > 0 and len(ncomp) > 0:
    diff = comp["Income_Increase_Percentage"].mean() - ncomp["Income_Increase_Percentage"].mean()
    st.success(f"✔ Completing the program leads to **{diff:.1f}% higher income growth**")

# Insight 5
st.subheader("📍 Insight 5: Program Effectiveness Overview")
program_effectiveness = df.groupby("Program").agg({
    "Income_Increase_Percentage": "mean",
    "Training_Completion": "mean",
    "Business_Started": "mean"
}).round(2)

st.dataframe(program_effectiveness)

st.markdown("---")

# --------------------------------------------------------
# RAW DATA (OPTIONAL)
# --------------------------------------------------------
st.header("📋 Data Explorer")
if st.checkbox("Show raw data"):
    st.dataframe(df, use_container_width=True)

st.markdown("---")

# --------------------------------------------------------
# FOOTER WITH YOUR NAME
# --------------------------------------------------------
st.markdown(
    """
    <div style='text-align: center'>
        <p><strong>Developed by: Sharifa Mbuche</strong></p>
        <p>Tumaini Foundation Analytics Dashboard</p>
    </div>
    """,
    unsafe_allow_html=True
)
