# fintech-fraud-detection-pipeline
built a fraud detection dashboard with pyth0n , detect suspicious transaction for Nigeria system fintech like opay/ palmpay

#what it does :
-Reads 1000+ transaction from CSV
-Flags any transaction above #100,000 as SUSPICIOUS
-Shows live dashboard with streamlit

#tech used:
Python, Pandas, Streamlit
#how to run
streamlit run dashboard.py

#Files:
- dashboard.py = the website / dashboard
- ecommerce_fintech.py = the pipeline the flags fraud
