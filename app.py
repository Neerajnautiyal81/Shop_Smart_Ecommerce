import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Online Shopper Prediction",
    page_icon="🛒",
    layout="wide"
)

model = joblib.load("online_shopper_model.pkl")

st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🛒 Online Shopper Revenue Prediction")
st.markdown("### Predict whether a customer will generate revenue")
st.write("Fill in the details below 👇")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📊 User Behavior")
    Administrative = st.number_input("Administrative", min_value=0)
    Administrative_Duration = st.number_input("Administrative Duration", min_value=0.0)
    Informational = st.number_input("Informational", min_value=0)
    Informational_Duration = st.number_input("Informational Duration", min_value=0.0)

with col2:
    st.subheader("🛍️ Product Interaction")
    ProductRelated = st.number_input("Product Related", min_value=0)
    ProductRelated_Duration = st.number_input("Product Related Duration", min_value=0.0)
    BounceRates = st.number_input("Bounce Rates", min_value=0.0)
    ExitRates = st.number_input("Exit Rates", min_value=0.0)

with col3:
    st.subheader("📈 Other Metrics")
    PageValues = st.number_input("Page Values", min_value=0.0)
    SpecialDay = st.number_input("Special Day", min_value=0.0)

st.markdown("---")

col4, col5 = st.columns(2)

with col4:
    Month = st.selectbox("Month", 
        ["Feb", "Mar", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    
    VisitorType = st.selectbox("Visitor Type", 
        ["Returning_Visitor", "New_Visitor", "Other"])

    Weekend = st.selectbox("Weekend", [True, False])

with col5:
    OperatingSystems = st.selectbox("Operating Systems", list(range(1,9)))
    Browser = st.selectbox("Browser", list(range(1,14)))
    Region = st.selectbox("Region", list(range(1,10)))
    TrafficType = st.selectbox("Traffic Type", list(range(1,21)))

st.markdown("### 🚀 Predict")

if st.button("Predict Customer Behavior"):

    input_data = pd.DataFrame([{
        "Administrative": Administrative,
        "Administrative_Duration": Administrative_Duration,
        "Informational": Informational,
        "Informational_Duration": Informational_Duration,
        "ProductRelated": ProductRelated,
        "ProductRelated_Duration": ProductRelated_Duration,
        "BounceRates": BounceRates,
        "ExitRates": ExitRates,
        "PageValues": PageValues,
        "SpecialDay": SpecialDay,
        "Month": Month,
        "OperatingSystems": OperatingSystems,
        "Browser": Browser,
        "Region": Region,
        "TrafficType": TrafficType,
        "VisitorType": VisitorType,
        "Weekend": Weekend
    }])

    prediction = model.predict(input_data)[0]

    st.markdown("---")
    st.subheader("📢 Prediction Result")

    if prediction == 1:
        st.success("✅ Customer is likely to generate Revenue")
        st.balloons()
    else:
        st.error("❌ Customer is NOT likely to generate Revenue")

st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")