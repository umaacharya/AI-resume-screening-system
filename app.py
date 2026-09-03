import streamlit as st

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="🤖",
    layout="wide"
)

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Create two columns
left, right = st.columns([1, 1])

# Left Side
with left:
    st.markdown("<h4>Welcome </h4>", unsafe_allow_html=True)

    st.markdown("""
    <h2>AI Resume<br>Screening System</h2>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p>
    <h5>Smart • Fast • Accurate</h5>
    <br><br>
    Screen resumes using AI and find the
    best matching candidates effortlessly.
    </p>
    """, unsafe_allow_html=True)

    st.button("🚀 Get Started")

# Right Side
with right:
    st.write("Image will come here")
    