import streamlit as st

st.set_page_config(page_title="CarbonAI Home", page_icon="🌎", layout="wide")

st.markdown("""
    <style>
    .hero {
        background: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url('https://images.unsplash.com/photo-1473081556163-2a17de81fc97?auto=format&fit=crop&w=1000&q=80');
        background-size: cover; background-position: center;
        padding: 80px; border-radius: 20px; text-align: center; color: white;
    }
    .card {
        background-color: #1e1e1e; padding: 20px; border-radius: 15px; border-top: 4px solid #00d4ff;
    }
    </style>
    <div class="hero">
        <h1>Welcome to CarbonAI</h1>
        <p>Your Intelligent Guide to a Sustainable Lifestyle</p>
    </div>
    """, unsafe_allow_html=True)

st.write("##")
c1, c2, c3 = st.columns(3)
with c1: st.markdown('<div class="card"><h3>📊 Data Driven</h3><p>Using real-world campus sustainability data.</p></div>', unsafe_allow_html=True)
with c2: st.markdown('<div class="card"><h3>🤖 ML Powered</h3><p>Random Forest Classification for high accuracy.</p></div>', unsafe_allow_html=True)
with c3: st.markdown('<div class="card"><h3>🌱 Actionable</h3><p>Get instant tips to reduce your CO2 impact.</p></div>', unsafe_allow_html=True)

st.sidebar.success("Select a page above to begin.")