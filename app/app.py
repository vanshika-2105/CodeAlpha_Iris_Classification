
import streamlit as st
import joblib
import os

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Iris Flower Classifier",
    page_icon="🌸",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "iris_random_forest_model.pkl"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

species = ["Setosa", "Versicolor", "Virginica"]

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌸 Iris Classifier")

st.sidebar.write(
    "A Machine Learning application "
    "that predicts Iris flower species."
)

st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.write("**Algorithm:** Random Forest")
st.sidebar.write("**Model:** Tuned Random Forest")
st.sidebar.write("**Test Accuracy:** 96.67%")
st.sidebar.write("**Dataset:** Iris Flower Dataset")

st.sidebar.divider()

st.sidebar.info(
    "Developed as part of the CodeAlpha "
    "Data Science Internship."
)

# ---------------- MAIN PAGE ----------------

st.title("🌸 Iris Flower Classification")

st.write(
    "Predict the species of an Iris flower "
    "using its physical measurements."
)

st.divider()

# ---------------- INFORMATION ----------------

st.subheader("About the Iris Dataset")

col1, col2, col3 = st.columns(3)

col1.metric("Total Samples", "150")
col2.metric("Flower Species", "3")
col3.metric("Input Features", "4")

st.divider()

# ---------------- INPUT SECTION ----------------

st.subheader("Enter Flower Measurements")

st.write(
    "Enter the sepal and petal measurements "
    "in centimeters."
)

col1, col2 = st.columns(2)

with col1:

    sepal_length = st.number_input(
        "Sepal Length (cm)",
        min_value=0.0,
        max_value=10.0,
        value=5.1,
        step=0.1
    )

    sepal_width = st.number_input(
        "Sepal Width (cm)",
        min_value=0.0,
        max_value=10.0,
        value=3.5,
        step=0.1
    )

with col2:

    petal_length = st.number_input(
        "Petal Length (cm)",
        min_value=0.0,
        max_value=10.0,
        value=1.4,
        step=0.1
    )

    petal_width = st.number_input(
        "Petal Width (cm)",
        min_value=0.0,
        max_value=10.0,
        value=0.2,
        step=0.1
    )

st.divider()

# ---------------- PREDICTION ----------------

if st.button(
    "🔍 Predict Iris Species",
    use_container_width=True
):

    input_data = [[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]]

    prediction = model.predict(input_data)[0]

    predicted_species = species[prediction]

    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    st.success(
        f"🌸 Predicted Species: {predicted_species}"
    )

    st.metric(
        "Prediction Confidence",
        f"{confidence:.2f}%"
    )

    st.subheader("Species Probability Distribution")

    for name, probability in zip(species, probabilities):

        st.write(
            f"{name}: {probability * 100:.2f}%"
        )

        st.progress(float(probability))

    st.caption(
        "Probabilities are model estimates, "
        "not guaranteed measures of correctness."
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Iris Flower Classification | "
    "Machine Learning | Random Forest | CodeAlpha Internship"
)
