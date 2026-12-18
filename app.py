import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")
columns = joblib.load("columns.pkl")
st.markdown("""
<style>
.stApp {background-color: #0a1f44;}
h1, [data-testid="stWidgetLabel"] p {color: #ffffff !important;}
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #bfe3f7 !important;
    border-radius: 10px;
}
div[data-baseweb="select"] *,
div[data-baseweb="input"] input {
    color: #0a1f44 !important;
}
div.stButton > button {
    background-color: #89cff0;
    color: #0a1f44;
    border-radius: 10px;
    padding: 0.5rem 2rem;
    font-weight: bold;
}
div.stButton > button:hover {background-color: #bfe3f7;}
</style>
""", unsafe_allow_html=True)


st.title("Flight Price Prediction ✈️")

airline = st.selectbox("Airline", ["SpiceJet", "AirAsia", "Vistara", "GO_FIRST", "Indigo", "Air_India"])
source_city = st.selectbox("Source City", ["Delhi", "Mumbai", "Bangalore", "Kolkata", "Hyderabad", "Chennai"])
destination_city = st.selectbox("Destination City", ["Delhi", "Mumbai", "Bangalore", "Kolkata", "Hyderabad", "Chennai"])
departure_time = st.selectbox("Departure Time", ["Early_Morning", "Morning", "Afternoon", "Evening", "Night", "Late_Night"])
arrival_time = st.selectbox("Arrival Time", ["Early_Morning", "Morning", "Afternoon", "Evening", "Night", "Late_Night"])
stops = st.selectbox("Stops", ["zero", "one", "two_or_more"])
flight_class = st.selectbox("Class", ["Economy", "Business"])
duration = st.number_input("Duration (hours)", 0.5, 50.0, 2.0)
days_left = st.number_input("Days left", 1, 50, 10)

if st.button("Predict"):
    if source_city == destination_city:
        st.error("Source and Destination can't be the same ✈️")
        st.stop()
    row = pd.DataFrame([{
        "airline": airline,
        "source_city": source_city,
        "destination_city": destination_city,
        "departure_time": departure_time,
        "arrival_time": arrival_time,
        "stops": stops,
        "class": flight_class,
        "duration": duration,
        "days_left": days_left,
    }])
    row = pd.get_dummies(row)
    row = row.reindex(columns=columns, fill_value=0)
    price = model.predict(row)[0]
    st.success(f"Predicted price: {price:,.0f}")