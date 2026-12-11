import pickle

import numpy as np
import streamlit as st

import styles


@st.cache_resource(show_spinner="Loading model…")
def _load_model():
    with open("diabetes_model.pkl", "rb") as f:
        return pickle.load(f)


def show():
    styles.hero(
        "Risk check",
        "Measure your diabetes risk",
        "Fill in your latest health readings and get an instant estimate.",
    )

    # Load model inside show() to avoid module-level errors
    try:
        model = _load_model()
    except Exception as e:
        st.error(f"❌ Error loading diabetes model: {e}")
        st.stop()

    with st.form("measure_form"):
        st.markdown('<div class="section-label">Your readings</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            preg = st.number_input("Pregnancies", min_value=0)
            bp = st.number_input("Blood Pressure", min_value=0, help="Diastolic, mm Hg")
            insulin = st.number_input("Insulin", min_value=0, help="2-hour serum insulin, mu U/ml")
            age = st.number_input("Age", min_value=0, help="Years")
        with c2:
            glucose = st.number_input("Glucose Level", min_value=0, help="mg/dL")
            skin = st.number_input("Skin Thickness", min_value=0, help="Triceps skin fold, mm")
            bmi = st.number_input("BMI", min_value=0.0, format="%.1f", help="Weight (kg) / height (m)²")
        submitted = st.form_submit_button("Predict", type="primary", use_container_width=True)

    if submitted:
        data = np.array([[preg, glucose, bp, skin, insulin, bmi, age]])
        prediction = model.predict(data)

        meter = ""
        if hasattr(model, "predict_proba"):
            pct = round(float(model.predict_proba(data)[0][1]) * 100)
            meter = (
                f'<div class="meter"><span style="width:{pct}%"></span></div>'
                f'<div class="meter-label">Model confidence of diabetes: {pct}%</div>'
            )

        if prediction[0] == 1:
            st.markdown(
                f'<div class="result warn"><h3>⚠️ The person is Diabetic</h3>'
                f"<p>The model flags these readings as likely diabetic. Please see a doctor for a proper test.</p>{meter}</div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div class="result ok"><h3>✅ The person is Not Diabetic</h3>'
                f"<p>The model does not flag these readings. Keep up healthy habits and regular check-ups.</p>{meter}</div>",
                unsafe_allow_html=True,
            )

    styles.disclaimer()
