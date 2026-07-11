import streamlit as st
import pandas as pd

# 1. Page Configuration
st.set_page_config(page_title="ESG Carbon Calculator", page_icon="🌍")

st.title("🌍 ESG Carbon Footprint Calculator")
st.markdown("---") 

# 2. UPDATED FACTORS (6 Energy Types)
emission_factors = {
    "Electricity": {"factor": 0.82, "unit": "kg CO2e / kWh"},
    "Diesel": {"factor": 2.68, "unit": "kg CO2e / Liter"},
    "Petrol": {"factor": 2.31, "unit": "kg CO2e / Liter"},
    "Natural Gas": {"factor": 2.02, "unit": "kg CO2e / m3"},
    "LPG": {"factor": 1.56, "unit": "kg CO2e / Liter"},
    "Coal": {"factor": 2400.0, "unit": "kg CO2e / Tonne"}
}

# 3. USER INPUTS
st.sidebar.header("User Inputs") 
department = st.sidebar.text_input("Enter Department (Optional)", "Logistics")
energy_type = st.sidebar.selectbox("Select Energy Type", list(emission_factors.keys()))
quantity = st.sidebar.number_input("Enter Usage Quantity", min_value=1.0, value=5000.0)

# 4. CALCULATION MECHANISM
if st.sidebar.button("Calculate Emissions"):
    st.header("📈 Output Metrics")
    
    factor_data = emission_factors[energy_type]
    factor = factor_data['factor']
    unit = factor_data['unit']
    total_emissions = quantity * factor

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Emissions Calculated", value=f"{total_emissions:,.1f} kg CO2e")
    with col2:
        st.info(f"Using Factor: {factor} {unit}")
    
    st.markdown("---")
    st.subheader("Calculation Details")
    data_breakdown = pd.DataFrame({
        "Metric": ["Quantity", "Emission Factor", "Total Emissions"],
        "Value": [f"{quantity:,.0f}", f"{factor}", f"{total_emissions:,.1f}"],
        "Unit": [energy_type, unit, "kg CO2e"]
    })
    st.table(data_breakdown)

st.markdown("---")
st.caption("Powered by Python & Streamlit. A Data Engineering Demonstration.")
