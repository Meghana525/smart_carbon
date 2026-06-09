import streamlit as st

st.title("📖 Project Information")
st.markdown("""

**Objective:** To use Machine Learning to predict and classify personal carbon footprints among students.

**Research Insights:**
- **Primary:** 80% of students (18-25) contribute most via transport.
- **Secondary:** Random Forest models provide the best accuracy for lifestyle data.

**How it works:**
1. Data is loaded from **Kaggle**.
2. Features are encoded into numerical values.
3. A **Random Forest Classifier** predicts the emission category.
""")