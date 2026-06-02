import streamlit as st
import pandas as pd

from config import DATA_PATH
from clean_data import clean_dataset
from load_data import load_dataset
from train_models import train_model_for_app, prepare_input_for_model
from fitness_score import calculate_fitness_score_for_user
from heart_rate_analysis import classify_heart_rate_zone, generate_heart_rate_insight_for_user


# CONFIGURARE PAGINA

st.set_page_config(
    page_title="SmartWatch Health BI",
    page_icon="⌚",
    layout="wide"
)


# FUNCTII (importate din module)


@st.cache_data
def load_data():
    raw = load_dataset(DATA_PATH)
    return clean_dataset(raw)


@st.cache_resource
def train_model(data):
    return train_model_for_app(data)


# INCARCARE DATE SI MODEL

data = load_data()
model, label_encoder, feature_columns, model_accuracy = train_model(data)


# DESIGN

st.markdown(
    """
    <style>
    .main {
        background-color: #f7f9fb;
    }

    .title {
        font-size: 42px;
        font-weight: 800;
        color: #1f2937;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        color: #4b5563;
        text-align: center;
        margin-bottom: 30px;
    }

    .section-card {
        background-color: white;
        padding: 22px;
        border-radius: 16px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }

    .result-box {
        background: linear-gradient(135deg, #eef2ff, #e0f2fe);
        padding: 22px;
        border-radius: 16px;
        border-left: 6px solid #2563eb;
        margin-top: 15px;
    }

    .small-info {
        color: #6b7280;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("<div class='title'>SmartWatch Health BI</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>Predictie activitate, analiza ritm cardiac si Fitness Score pe baza datelor smartwatch</div>",
    unsafe_allow_html=True
)

top_col1, top_col2, top_col3 = st.columns(3)

with top_col1:
    st.metric("Inregistrari dataset", len(data))

with top_col2:
    st.metric("Model utilizat", "Random Forest")

with top_col3:
    st.metric("Acuratete model", f"{model_accuracy * 100:.2f}%")


# FORMULAR INPUT

st.markdown("## Introducere date utilizator")

with st.form("input_form"):
    st.markdown("### Date generale")

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("Varsta", min_value=1, max_value=100, value=25)
        gender = st.selectbox("Gen", ["male", "female"])

    with col2:
        height = st.number_input("Inaltime", min_value=100.0, max_value=230.0, value=175.0)
        weight = st.number_input("Greutate", min_value=30.0, max_value=200.0, value=70.0)

    with col3:
        device = st.selectbox("Dispozitiv", ["apple watch", "fitbit"])

    st.markdown("### Date colectate de smartwatch")

    col4, col5, col6 = st.columns(3)

    with col4:
        steps = st.number_input("Pasi", min_value=0.0, value=50.0)
        heart_rate = st.number_input("Ritm cardiac", min_value=30.0, max_value=220.0, value=90.0)

    with col5:
        calories = st.number_input("Calorii", min_value=0.0, value=5.0)
        distance = st.number_input("Distanta", min_value=0.0, value=0.05)

    with col6:
        resting_heart = st.number_input("Ritm cardiac in repaus", min_value=30.0, max_value=150.0, value=70.0)
        norm_heart = st.number_input("Ritm cardiac normalizat", value=0.2)

    st.markdown("### Indicatori calculati")

    col7, col8, col9 = st.columns(3)

    with col7:
        intensity_karvonen = st.number_input("Intensitate Karvonen", value=0.20)

    with col8:
        sd_norm_heart = st.number_input("Deviatie ritm cardiac normalizat", value=0.05)

    with col9:
        steps_times_distance = st.number_input(
            "Pasi x distanta",
            value=steps * distance
        )

    submitted = st.form_submit_button("Salveaza valorile introduse")


# BUTOANE ACTIUNI

st.markdown("## Rezultate")

button_col1, button_col2, button_col3 = st.columns(3)

input_df = prepare_input_for_model(
    feature_columns,
    age,
    gender,
    height,
    weight,
    steps,
    heart_rate,
    calories,
    distance,
    resting_heart,
    norm_heart,
    intensity_karvonen,
    sd_norm_heart,
    steps_times_distance,
    device
)

with button_col1:
    predict_button = st.button("Prezice activitatea", use_container_width=True)

with button_col2:
    heart_button = st.button("Analiza ritm cardiac", use_container_width=True)

with button_col3:
    fitness_button = st.button("Calculeaza Fitness Score", use_container_width=True)


if predict_button:
    prediction_encoded = model.predict(input_df)[0]
    predicted_activity = label_encoder.inverse_transform([prediction_encoded])[0]

    st.markdown("<div class='result-box'>", unsafe_allow_html=True)
    st.subheader("Activitate prezisa")
    st.success(f"Modelul prezice activitatea: **{predicted_activity}**")
    st.write(
        "Predictia este realizata folosind modelul Random Forest pe baza valorilor introduse."
    )
    st.markdown("</div>", unsafe_allow_html=True)


if heart_button:
    zone = classify_heart_rate_zone(intensity_karvonen)
    insight = generate_heart_rate_insight_for_user(
        zone,
        heart_rate,
        resting_heart
    )

    st.markdown("<div class='result-box'>", unsafe_allow_html=True)
    st.subheader("Analiza ritm cardiac")
    st.info(f"Zona cardio: **{zone}**")
    st.write(insight)

    heart_df = pd.DataFrame({
        "Indicator": [
            "Ritm cardiac",
            "Ritm cardiac in repaus",
            "Diferenta fata de repaus",
            "Intensitate Karvonen"
        ],
        "Valoare": [
            heart_rate,
            resting_heart,
            round(heart_rate - resting_heart, 2),
            intensity_karvonen
        ]
    })

    st.table(heart_df)
    st.markdown("</div>", unsafe_allow_html=True)


if fitness_button:
    fitness_score, fitness_level = calculate_fitness_score_for_user(
        steps,
        calories,
        distance,
        intensity_karvonen,
        data
    )

    st.markdown("<div class='result-box'>", unsafe_allow_html=True)
    st.subheader("Fitness Score")
    st.success(f"Fitness Score: **{fitness_score}/100**")
    st.info(f"Nivel fitness: **{fitness_level}**")

    st.progress(int(fitness_score))

    st.write(
        "Scorul este calculat pe baza pasilor, caloriilor, distantei si intensitatii efortului."
    )

    score_df = pd.DataFrame({
        "Componenta": [
            "Pasi",
            "Calorii",
            "Distanta",
            "Intensitate Karvonen"
        ],
        "Pondere": [
            "30%",
            "25%",
            "20%",
            "25%"
        ],
        "Valoare introdusa": [
            steps,
            calories,
            distance,
            intensity_karvonen
        ]
    })

    st.table(score_df)
    st.markdown("</div>", unsafe_allow_html=True)


# PREVIEW DATE

with st.expander("Vezi cateva exemple din dataset"):
    st.dataframe(data.head(20), use_container_width=True)

with st.expander("Coloane folosite de model"):
    st.write(feature_columns)