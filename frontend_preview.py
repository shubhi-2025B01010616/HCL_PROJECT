
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="THE RETAIL EDITION",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- SAMPLE DATA --------------------

monthly_data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Revenue": [120, 145, 138, 175, 190, 210,
                195, 230, 245, 260, 290, 325],
    "Profit": [28, 35, 32, 42, 48, 53,
               49, 58, 62, 67, 74, 82]
}).set_index("Month")

category_data = pd.DataFrame({
    "Category": ["Technology", "Furniture", "Office Supplies", "Accessories", "Clothing"],
    "Sales": [245, 190, 165, 140, 110]
}).set_index("Category")

region_data = pd.DataFrame({
    "Region": ["West", "East", "Central", "South"],
    "Revenue": [320, 250, 190, 280]
}).set_index("Region")

product_data = pd.DataFrame({
    "Product": ["Laptop Pro", "Office Chair", "Smart Watch",
                "Desk Lamp", "Wireless Mouse"],
    "Revenue": [185000, 142000, 118000, 95000, 72000],
    "Profit": [42000, 36000, 29000, 21000, 16000]
})

# -------------------- DESIGN --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background: #F4F0E8;
    color: #29271F;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    padding: 2.2rem 3.5rem;
    max-width: 1600px;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.brand {
    font-family: 'Playfair Display', serif;
    font-size: 43px;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: #29271F;
}

.subtitle {
    color: #827968;
    font-size: 10px;
    letter-spacing: 4px;
    margin-top: 5px;
}

.topline {
    border-bottom: 1px solid #D9D0C3;
    margin: 25px 0 35px 0;
}

.eyebrow {
    color: #8B806E;
    font-size: 11px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.page-heading {
    font-family: 'Playfair Display', serif;
    font-size: 32px;
    color: #29271F;
    margin-bottom: 5px;
}

.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 23px;
    margin: 30px 0 15px 0;
    color: #29271F;
}

.metric-card {
    background: #EAE3D8;
    border: 1px solid #D9D0C3;
    border-radius: 5px;
    padding: 22px 20px;
    min-height: 125px;
}

.metric-label {
    color: #827968;
    font-size: 11px;
    letter-spacing: 1.4px;
}

.metric-value {
    font-family: 'Playfair Display', serif;
    font-size: 30px;
    color: #29271F;
    margin-top: 13px;
}

.metric-note {
    color: #64765B;
    font-size: 11px;
    margin-top: 5px;
}

.insight-card {
    background: #EAE3D8;
    padding: 20px;
    border-left: 3px solid #78866A;
    min-height: 110px;
}

.insight-title {
    font-weight: 600;
    margin-bottom: 8px;
}

.insight-text {
    font-size: 13px;
    color: #756B5D;
}

div[data-testid="stSidebar"] {
    background: #EAE3D8;
    border-right: 1px solid #D9D0C3;
}

div[data-testid="stSidebar"] h2 {
    font-family: 'Playfair Display', serif;
}

div[data-testid="stSidebar"] .stRadio label {
    color: #37332B;
}

.stSelectbox label {
    color: #756B5D;
}

div[data-testid="stPlotlyChart"],
div[data-testid="stVegaLiteChart"] {
    background: #EAE3D8;
    border-radius: 5px;
}

.stDataFrame {
    border: 1px solid #D9D0C3;
}

.stCaption {
    color: #827968;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# -------------------- HEADER --------------------

st.markdown("""
<div class="brand">THE RETAIL EDITION</div>
<div class="subtitle">SALES PERFORMANCE / BUSINESS INTELLIGENCE</div>
<div class="topline"></div>
""", unsafe_allow_html=True)


# -------------------- SIDEBAR --------------------

st.sidebar.markdown("## THE RETAIL EDITION")
st.sidebar.caption("BUSINESS INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Sales Analysis",
        "Product Stories",
        "Regional Insights"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("##### DATA PERIOD")

year = st.sidebar.selectbox(
    "Select Year",
    ["All Years", "2024", "2025", "2026"]
)

st.sidebar.divider()
st.sidebar.caption("RETAIL BUSINESS INTELLIGENCE")
st.sidebar.caption("Version 1.0 | Dashboard Preview")


# -------------------- REUSABLE COMPONENTS --------------------

def heading(title, description):
    st.markdown(
        f'<div class="page-heading">{title}</div>'
        f'<div class="eyebrow">{description}</div>',
        unsafe_allow_html=True
    )


def metric_card(label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


# -------------------- OVERVIEW --------------------

if page == "Overview":

    heading("Business Overview", "A COMPLETE VIEW OF RETAIL PERFORMANCE")

    st.markdown('<div class="section-heading">Performance at a Glance</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("TOTAL REVENUE", "₹24.8L", "↑ 12.5% vs previous period")

    with c2:
        metric_card("TOTAL PROFIT", "₹5.6L", "↑ 8.2% vs previous period")

    with c3:
        metric_card("TOTAL ORDERS", "8,420", "↑ 6.4% vs previous period")

    with c4:
        metric_card("PROFIT MARGIN", "22.6%", "↑ 2.1% vs previous period")

    st.markdown('<div class="section-heading">Performance Overview</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1.5, 1])

    with left:
        st.markdown("#### Monthly Revenue Trend")
        st.area_chart(
            monthly_data[["Revenue"]],
            color="#78866A",
            height=300
        )

    with right:
        st.markdown("#### Category Performance")
        st.bar_chart(
            category_data,
            color="#A17C5B",
            horizontal=True,
            height=300
        )

    st.markdown('<div class="section-heading">Business Highlights</div>',
                unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="insight-card">
            <div class="insight-title">Revenue Growth</div>
            <div class="insight-text">
                Revenue shows a positive upward trend across the year.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="insight-card">
            <div class="insight-title">Category Leader</div>
            <div class="insight-text">
                Technology is currently the highest-performing category.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="insight-card">
            <div class="insight-title">Profitability</div>
            <div class="insight-text">
                The business maintains a healthy sample profit margin.
            </div>
        </div>
        """, unsafe_allow_html=True)


# -------------------- SALES ANALYSIS --------------------

elif page == "Sales Analysis":

    heading("Sales Analysis", "UNDERSTANDING REVENUE AND PROFIT TRENDS")

    c1, c2 = st.columns(2)

    with c1:
        metric_card("TOTAL SALES", "₹24.8L", "Across all sample transactions")

    with c2:
        metric_card("TOTAL PROFIT", "₹5.6L", "Sample business profitability")

    st.markdown('<div class="section-heading">Revenue and Profit Trends</div>',
                unsafe_allow_html=True)

    st.line_chart(
        monthly_data,
        color=["#78866A", "#A17C5B"],
        height=350
    )

    st.markdown('<div class="section-heading">Monthly Sales Details</div>',
                unsafe_allow_html=True)

    st.dataframe(
        monthly_data,
        use_container_width=True
    )


# -------------------- PRODUCT STORIES --------------------

elif page == "Product Stories":

    heading("Product Stories", "DISCOVER PRODUCTS THAT DRIVE PERFORMANCE")

    st.markdown('<div class="section-heading">Top Performing Products</div>',
                unsafe_allow_html=True)

    st.dataframe(
        product_data,
        hide_index=True,
        use_container_width=True
    )

    st.markdown('<div class="section-heading">Product Revenue Comparison</div>',
                unsafe_allow_html=True)

    st.bar_chart(
        product_data.set_index("Product")[["Revenue"]],
        color="#A17C5B",
        horizontal=True,
        height=350
    )

    st.markdown('<div class="section-heading">Profit Contribution</div>',
                unsafe_allow_html=True)

    st.bar_chart(
        product_data.set_index("Product")[["Profit"]],
        color="#78866A",
        horizontal=True,
        height=350
    )


# -------------------- REGIONAL INSIGHTS --------------------

elif page == "Regional Insights":

    heading("Regional Insights", "A GEOGRAPHICAL VIEW OF BUSINESS PERFORMANCE")

    st.markdown('<div class="section-heading">Regional Revenue</div>',
                unsafe_allow_html=True)

    st.bar_chart(
        region_data,
        color="#78866A",
        horizontal=True,
        height=350
    )

    st.markdown('<div class="section-heading">Regional Performance Details</div>',
                unsafe_allow_html=True)

    st.dataframe(
        region_data,
        use_container_width=True
    )


# -------------------- FOOTER --------------------

st.markdown('<div class="topline"></div>', unsafe_allow_html=True)

st.markdown(
    '<div class="eyebrow" style="text-align:center;">'
    'THE RETAIL EDITION  |  BUSINESS INTELLIGENCE DASHBOARD'
    '</div>',
    unsafe_allow_html=True
)
