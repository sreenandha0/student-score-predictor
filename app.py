import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Score Predictor",
    page_icon="🎓",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------
model = joblib.load("student_score_model.pkl")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #fff5f8, #fdf2f8);
    }

    h1 {
        text-align: center;
        color: #d9467e;
        font-weight: 800;
    }

    .subtitle {
        text-align: center;
        color: #777;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 700;
        color: #d9467e;
        margin-top: 20px;
        margin-bottom: 15px;
    }

    .result-card {
        background: white;
        padding: 25px;
        border-radius: 20px;
        text-align: center;
        margin-top: 25px;
        box-shadow: 0px 5px 20px rgba(0,0,0,0.08);
    }

    .result-title {
        font-size: 18px;
        color: #888;
        font-weight: 600;
    }

    .prediction-pass {
        font-size: 38px;
        font-weight: 800;
        color: #22c55e;
    }

    .prediction-fail {
        font-size: 38px;
        font-weight: 800;
        color: #ef4444;
    }

    .confidence {
        font-size: 18px;
        color: #666;
        margin-top: 10px;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 12px;
        height: 50px;
        font-size: 18px;
        font-weight: 700;
        border: none;
        background: linear-gradient(90deg, #ec4899, #f472b6);
        color: white;
    }

    div.stButton > button:hover {
        background: linear-gradient(90deg, #db2777, #ec4899);
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.title("🎓 Student Score Predictor")

st.markdown(
    '<p class="subtitle">Predict academic performance using Machine Learning</p>',
    unsafe_allow_html=True
)


# ---------------- INPUT SECTION ----------------
st.markdown(
    '<p class="section-title">Enter Student Details</p>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    study_hours = st.number_input(
        "Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=6.0
    )

with col2:
    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=85.0
    )

previous_score = st.number_input(
    "Previous Score",
    min_value=0.0,
    max_value=100.0,
    value=72.0
)

st.write("")


# ---------------- PREDICTION ----------------
if st.button("Predict Result"):

    # Create input data
    new_student = pd.DataFrame(
        [[study_hours, attendance, previous_score]],
        columns=[
            "Study hours",
            "Attendance",
            "Previous Score"
        ]
    )

    # Make prediction
    prediction = model.predict(new_student)[0]

    # Get prediction probabilities
    probabilities = model.predict_proba(new_student)[0]

    prediction_index = list(model.classes_).index(prediction)
    confidence = probabilities[prediction_index] * 100


    # ---------------- DISPLAY RESULT ----------------
    if prediction == "PASS":

        st.markdown(f"""
        <div class="result-card">
            <div class="result-title">PREDICTION RESULT</div>
            <div class="prediction-pass">PASS</div>
            <div class="confidence">
                Model Confidence: {confidence:.2f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown(f"""
        <div class="result-card">
            <div class="result-title">PREDICTION RESULT</div>
            <div class="prediction-fail">KEEP TRYING</div>
            <div class="confidence">
                Model Confidence: {confidence:.2f}%
            </div>
        </div>
        """, unsafe_allow_html=True)


    # ---------------- PERFORMANCE SUGGESTIONS ----------------
    suggestions = []

    if study_hours < 4:
        suggestions.append(
            "Try increasing your daily study hours to improve understanding."
        )

    if attendance < 75:
        suggestions.append(
            "Improving your attendance can help you keep up with coursework."
        )

    if previous_score < 50:
        suggestions.append(
            "Review weak topics from previous examinations and practice regularly."
        )

    if not suggestions:
        suggestions.append(
            "Your current performance indicators look positive. Maintain consistent study habits."
        )


    # ---------------- DISPLAY SUGGESTIONS ----------------
    st.subheader("Improvement Suggestions")

    for suggestion in suggestions:
        st.write("•", suggestion)


# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown(
    "<center>Built with Python, Streamlit & Machine Learning</center>",
    unsafe_allow_html=True
)