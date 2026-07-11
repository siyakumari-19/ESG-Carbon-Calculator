import streamlit as st
import pandas as pd

# 1. Page Configuration (Website details)
st.set_page_config(page_title="ESG Carbon Calculator (Demo App)", page_icon="🌍")

# Website Title & Header (As we designed in the image)
st.title("🌍 ESG Carbon Footprint Calculator")
st.markdown("---") # A horizontal line for clean design

# 2. DEFINING FACTORS (We need to keep factors fixed, based on the backend)
# In-memory emission factors
emission_factors = {
    "Electricity": {"factor": 0.82, "unit": "kg CO2e / kWh"},
    "Diesel": {"factor": 2.68, "unit": "kg CO2e / Liter"}
}

# 3. USER INPUTS: Creating interactive widgets (Like in image_0.png)
st.sidebar.header("User Inputs") # Sidebar for inputs to look clean
department = st.sidebar.text_input("Enter Department (Optional)", "Logistics")
energy_type = st.sidebar.selectbox("Select Energy Type", list(emission_factors.keys()))
quantity = st.sidebar.number_input("Enter Usage Quantity", min_value=1, value=5000)

# 4. CALCULATION MECHANISM: When button is clicked
if st.sidebar.button("Calculate Emissions"):
    st.header("📈 Output Metrics")
    
    # Core Formula application
    factor_data = emission_factors[energy_type]
    factor = factor_data['factor']
    unit = factor_data['unit']
    total_emissions = quantity * factor

    # Displaying results (Matches large metric in image_0.png)
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Emissions Calculated", value=f"{total_emissions:,.1f} kg CO2e")
    with col2:
        st.info(f"Using Factor: {factor} {unit}")
    
    # Visualization: A simple breakdown or chart
    st.markdown("---")
    st.subheader("Calculation Details")
    data_breakdown = pd.DataFrame({
        "Metric": ["Quantity", "Emission Factor", "Total Emissions"],
        "Value": [f"{quantity:,.0f}", f"{factor}", f"{total_emissions:,.1f}"],
        "Unit": [energy_type, unit, "kg CO2e"]
    })
    st.table(data_breakdown)

# Footer
st.markdown("---")
st.caption("Powered by Python & Streamlit. A Data Infrastructure Demonstration.")