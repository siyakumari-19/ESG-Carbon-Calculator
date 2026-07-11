🌍 ESG Carbon Footprint Calculator
📝 Overview
As a Data Engineering enthusiast, I built this ESG (Environmental, Social, and Governance) Carbon Calculator to demonstrate end-to-end data processing logic. This application calculates carbon emissions based on energy usage metrics, transforming raw user inputs into actionable sustainability insights.

🚀 Live Application
Check out the live demo here: [https://esg-carbon-calculator-zqxbymjnry5smekcxnucnq.streamlit.app]

🛠 Technical Architecture
This project implements a lightweight ETL (Extract, Transform, Load) pattern:

Extract: Captures user consumption data through a Streamlit frontend.

Transform: Applies emission factors (calculated in Python) to convert raw usage into CO2e metrics using Pandas dataframes.

Load: The application presents processed results in an interactive dashboard for immediate analysis.

🚀 Features
Multi-Factor Calculation: Supports 6+ energy categories (Electricity, Diesel, Petrol, etc.).

Interactive Analytics: Real-time calculation logic with clear tabular breakdown.

Scalable Backend: Modular Python code designed to easily integrate with external SQL databases for logging.

💻 Installation & Setup
Clone the repository:

Bash
git clone https://github.com/siyakumari-19/ESG-Carbon-Calculator.git
Install requirements:

Bash
pip install -r requirements.txt
Run the app:

Bash
streamlit run app.py
