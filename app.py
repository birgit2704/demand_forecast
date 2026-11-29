import streamlit as st
import pandas as pd
import numpy as np
import joblib
import altair as alt

# 1. Page Configuration (Must be the first Streamlit command)
st.set_page_config(
    page_title="Demand Forecasting Studio",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Subtle Custom CSS for a Modern Dashboard Look
st.markdown("""
    <style>
    /* Clean up top padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    /* Style metric cards */
    div[data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.15);
        padding: 16px 20px;
        border-radius: 12px;
    }
    /* Make the primary CTA button stand out */
    div.stButton > button:first-child {
        border-radius: 8px;
        font-weight: 600;
        padding: 0.5rem 1rem;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_artifacts():
    model = joblib.load('models/xgboost_demand_model.pkl')
    encoders = joblib.load('models/label_encoders.pkl')
    return model, encoders


model, label_encoders = load_artifacts()

# 3. Sidebar for Input Controls
with st.sidebar:
    st.header("⚙️ Scenario Parameters")
    st.caption("Adjust pricing, stock, and promo levers to simulate demand.")

    category = st.selectbox(
        "Product Category",
        label_encoders['Category'].classes_.tolist()
    )

    st.divider()
    st.subheader("Pricing & Promotions")

    price = st.number_input(
        "Base Price ($)",
        min_value=0.0,
        value=50.0,
        step=1.0,
        format="%.2f"
    )

    discount = st.slider(
        "Discount (%)",
        min_value=0,
        max_value=100,
        value=10,
        help="Percentage discount applied to the base price."
    )

    competitor_pricing = st.number_input(
        "Competitor Price ($)",
        min_value=0.0,
        value=48.0,
        step=1.0,
        format="%.2f"
    )

    promotion_active = st.toggle("Active Marketing Promotion", value=False)
    promotion = 1 if promotion_active else 0

    st.divider()
    st.subheader("Supply")
    inventory_level = st.number_input(
        "Current Inventory (Units)",
        min_value=0,
        value=100,
        step=10
    )

    st.markdown("<br>", unsafe_allow_html=True)
    predict_clicked = st.button(
        "🚀 Run Forecast", type="primary", width='stretch')

# 4. Main Dashboard Area
st.title("📈 Demand Forecasting")
st.caption(f"Real-time XGBoost demand simulation for **{category}**")

# Prepare input data (exact schema preserved)
input_data = pd.DataFrame({
    'Price': [price],
    'Discount': [discount],
    'Inventory Level': [inventory_level],
    'Promotion': [promotion],
    'Competitor Pricing': [competitor_pricing],
    'Category': [category]
})

encoded_data = input_data.copy()
for col, encoder in label_encoders.items():
    if col in encoded_data.columns:
        encoded_data[col] = encoder.transform(encoded_data[col])

# Calculate useful business context metrics
effective_price = price * (1 - discount / 100)
price_diff = effective_price - competitor_pricing

# Run prediction automatically on load/change or when button is clicked
prediction = int(round(model.predict(encoded_data)[0]))
stock_coverage = inventory_level - prediction

# 5. Top KPI Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Predicted Demand",
        value=f"{prediction:,} units",
        delta="Promo Active" if promotion else "Standard Pricing",
        delta_color="normal" if promotion else "off"
    )

with col2:
    st.metric(
        label="Effective Price",
        value=f"${effective_price:,.2f}",
        delta=f"-{discount}% off" if discount > 0 else "No discount",
        delta_color="inverse" if discount > 0 else "off"
    )

with col3:
    st.metric(
        label="vs. Competitor",
        value=f"${competitor_pricing:,.2f}",
        delta=f"{price_diff:+.2f} diff",
        delta_color="inverse"  # Green if cheaper than competitor, red if more expensive
    )

with col4:
    st.metric(
        label="Post-Demand Stock",
        value=f"{stock_coverage:,} units",
        delta="Stockout Risk" if stock_coverage < 0 else "Healthy Stock",
        delta_color="inverse" if stock_coverage < 0 else "normal"
    )

st.markdown("<br>", unsafe_allow_html=True)

# 6. Visual Breakdown & Scenario Summary
left_col, right_col = st.columns([3, 2], gap="large")

with left_col:
    with st.container(border=True):
        st.subheader("Supply vs. Forecasted Demand")
        chart_df = pd.DataFrame({
            "Metric": ["Current Inventory", "Predicted Demand"],
            "Units": [inventory_level, prediction]
        })

        # Add 15% headroom above the tallest bar so top labels never clip
        max_val = max(inventory_level, prediction, 1) * 1.15

        base = alt.Chart(chart_df).encode(
            x=alt.X(
                "Metric:N",
                title=None,
                sort=None,
                axis=alt.Axis(labelAngle=0, labelFontSize=13)
            ),
            y=alt.Y(
                "Units:Q",
                title="Units",
                scale=alt.Scale(domain=[0, max_val])
            )
        )

        bars = base.mark_bar(
            color="#4F46E5",
            cornerRadiusTopLeft=6,
            cornerRadiusTopRight=6,
            size=70
        ).encode(
            tooltip=["Metric", "Units"]
        )

        labels = base.mark_text(
            dy=-8,
            fontSize=14,
            fontWeight="bold"
        ).encode(
            text=alt.Text("Units:Q", format=",")
        )

        chart = (bars + labels).properties(height=260)

        st.altair_chart(chart, width='stretch')

with right_col:
    with st.container(border=True):
        st.subheader("Scenario Summary")
        if stock_coverage < 0:
            st.warning(
                f"⚠️ **Stockout Alert:** Demand exceeds inventory by **{abs(stock_coverage):,} units**.")
        else:
            st.info(
                f"✅ **Sufficient Inventory:** **{stock_coverage:,} units** remaining after forecasted demand.")

        summary_df = input_data.T.rename(
            columns={0: "Selected Value"}).astype(str)
        st.dataframe(summary_df, width='stretch')
