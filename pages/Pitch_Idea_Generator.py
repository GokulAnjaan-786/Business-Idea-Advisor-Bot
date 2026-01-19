import streamlit as st

st.title("📊 Startup Pitch Generator")

st.write(
    "Fill the details below and get a clear startup pitch "
    "you can use for investors, teachers, or presentations."
)

st.markdown("---")

# ---------- INPUTS ----------
startup_name = st.text_input("🚀 Startup Name")

problem = st.text_area(
    "❌ What problem are you solving?",
    placeholder="Example: Small businesses struggle to get customers online"
)

solution = st.text_area(
    "✅ Your Solution",
    placeholder="Example: We provide affordable digital tools for local shops"
)

target_users = st.text_input(
    "🎯 Target Users",
    placeholder="Example: Small shop owners, startups"
)

revenue_model = st.text_input(
    "💰 How will you make money?",
    placeholder="Example: Monthly subscription or service fee"
)

st.markdown("---")

# ---------- BUTTON ----------
if st.button("🎤 Generate Pitch"):
    if startup_name.strip() == "":
        st.warning("Please enter your startup name")
    else:
        st.subheader("📌 Your Startup Pitch")

        st.markdown(f"""
        ### 🚀 {startup_name}

        **Problem:**  
        {problem}

        **Solution:**  
        {solution}

        **Target Users:**  
        {target_users}

        **Revenue Model:**  
        {revenue_model}
        """)

        st.success("✅ Pitch generated successfully!")
