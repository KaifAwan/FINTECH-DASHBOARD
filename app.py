

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Application title
st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index (BMI) easily.")

# User inputs
st.subheader("Enter Your Details")

weight = st.number_input(
    "Weight (kg)",
    min_value=1.0,
    max_value=300.0,
    value=70.0,
    step=0.5
)

height = st.number_input(
    "Height (cm)",
    min_value=50.0,
    max_value=250.0,
    value=170.0,
    step=0.5
)

# Calculate BMI
if st.button("Calculate BMI"):
    height_m = height / 100

    bmi = weight / (height_m ** 2)

    st.subheader("Your BMI Result")

    st.metric("Body Mass Index", f"{bmi:.2f}")

    # BMI categories
    if bmi < 18.5:
        category = "Underweight"
        st.info(f"Your BMI category is: {category}")

    elif bmi < 25:
        category = "Normal weight"
        st.success(f"Your BMI category is: {category}")

    elif bmi < 30:
        category = "Overweight"
        st.warning(f"Your BMI category is: {category}")

    else:
        category = "Obese"
        st.error(f"Your BMI category is: {category}")

    st.caption(
        "BMI is a screening measure, not a diagnosis of health."
    )

# BMI reference
st.divider()
st.subheader("BMI Reference")

st.write("""
- Below 18.5: Underweight
- 18.5 – 24.9: Normal weight
- 25.0 – 29.9: Overweight
- 30.0 and above: Obese
""")
