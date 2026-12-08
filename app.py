from pathlib import Path
import sys
from datetime import date
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from ecotrack.calculator import calculate_footprint, category_breakdown, get_recommendations
from ecotrack.model import load_model, predict_monthly

st.set_page_config(page_title="EcoTrack AI", page_icon="🌱", layout="wide")

st.markdown("""
<style>
.block-container {max-width: 1250px; padding-top: 1.4rem;}
.hero {padding: 1.35rem 1.5rem; border: 1px solid rgba(128,128,128,.25);
border-radius: 18px; background: linear-gradient(115deg, rgba(30,150,95,.22), rgba(40,120,180,.12));}
.hero h1 {margin: 0; font-size: 2.35rem;}
.muted {color: #98a6a0;}
div[data-testid="stMetric"] {border: 1px solid rgba(128,128,128,.2); padding: 12px; border-radius: 12px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🌱 EcoTrack AI</h1><p class="muted">Measure your footprint. Discover better habits. Build a greener future.</p></div>', unsafe_allow_html=True)
st.caption("An educational carbon-footprint estimator. Results are approximate and depend on the assumptions and emission factors used.")

with st.sidebar:
    st.header("Your activity")
    st.caption("Enter approximate monthly activity. Use the same units each month for meaningful comparisons.")
    electricity = st.number_input("Electricity use (kWh/month)", min_value=0.0, max_value=10000.0, value=180.0, step=10.0)
    travel = st.number_input("Car / motorbike travel (km/month)", min_value=0.0, max_value=20000.0, value=350.0, step=25.0)
    public_transport = st.number_input("Public transport (km/month)", min_value=0.0, max_value=20000.0, value=100.0, step=25.0)
    flights = st.number_input("Short-haul flight segments/month", min_value=0, max_value=50, value=0)
    diet = st.selectbox("Typical diet", ["Mostly plant-based", "Mixed", "Meat-heavy"])
    waste = st.number_input("Household waste (kg/month)", min_value=0.0, max_value=2000.0, value=25.0, step=1.0)
    household = st.number_input("People sharing household electricity", min_value=1, max_value=20, value=2)
    calculate = st.button("Calculate my footprint", type="primary", use_container_width=True)

if "result" not in st.session_state:
    st.session_state.result = None

if calculate:
    inputs = {
        "electricity_kwh": electricity,
        "car_km": travel,
        "public_transport_km": public_transport,
        "flight_segments": flights,
        "diet": diet,
        "waste_kg": waste,
        "household_size": household,
    }
    st.session_state.result = {"inputs": inputs, "total": calculate_footprint(**inputs),
                               "breakdown": category_breakdown(**inputs)}

result = st.session_state.result

if result is None:
    st.info("Enter your monthly activity in the sidebar and click **Calculate my footprint** to begin.")
    st.subheader("What you can explore")
    a, b, c = st.columns(3)
    a.metric("Track", "Monthly impact", help="Estimate emissions from everyday activities.")
    b.metric("Understand", "Category breakdown", help="See which activities contribute most.")
    c.metric("Improve", "Action plan", help="Get practical suggestions based on your inputs.")
else:
    total = result["total"]
    breakdown = result["breakdown"]
    model = load_model(ROOT / "data" / "synthetic_training_data.csv")
    predicted = predict_monthly(model, result["inputs"])

    st.subheader("Your estimated monthly footprint")
    c1, c2, c3 = st.columns(3)
    c1.metric("Estimated emissions", f"{total:.1f} kg CO₂e")
    c2.metric("Modelled monthly estimate", f"{predicted:.1f} kg CO₂e")
    c3.metric("Largest source", max(breakdown, key=breakdown.get))

    left, right = st.columns([1.15, 1])
    with left:
        st.subheader("Emissions by category")
        chart_df = pd.DataFrame({"Category": list(breakdown.keys()), "kg CO₂e": list(breakdown.values())})
        st.bar_chart(chart_df.set_index("Category"))
    with right:
        st.subheader("Personal action plan")
        for item in get_recommendations(result["inputs"], breakdown):
            st.markdown(f"- {item}")

    st.subheader("Your activity summary")
    st.dataframe(pd.DataFrame([result["inputs"]]), use_container_width=True, hide_index=True)

    report = pd.DataFrame([{
        "date": date.today().isoformat(),
        **result["inputs"],
        "estimated_total_kg_co2e": round(total, 2),
        "model_estimate_kg_co2e": round(predicted, 2),
    }])
    st.download_button("Download this month's report (CSV)", report.to_csv(index=False).encode("utf-8"),
                       file_name="ecotrack_monthly_report.csv", mime="text/csv")

with st.expander("Methodology and limitations"):
    st.markdown("""
    The calculator uses transparent, illustrative emission factors in `src/ecotrack/calculator.py`.
    Electricity is estimated at 0.7 kg CO₂e/kWh, private vehicle travel at 0.18 kg CO₂e/km,
    public transport at 0.05 kg CO₂e/km, and waste at 0.5 kg CO₂e/kg. Flight and diet estimates
    are simplified assumptions. These are not location-specific official factors.

    The Random Forest model is trained on generated synthetic examples to demonstrate a machine-learning
    workflow. Its output is not an independent scientific measurement and should not be treated as
    more accurate than the transparent calculator. Replace the factors and training data with credible,
    region-specific sources before using this for research or public reporting.
    """)
