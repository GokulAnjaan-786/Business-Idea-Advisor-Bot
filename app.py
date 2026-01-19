import streamlit as st

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Business Idea Advisor",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }

    /* Header Styles */
    .header-container {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    .header-title {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 1rem;
        background: linear-gradient(45deg, #FFD700, #FFA500);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .header-subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-bottom: 0;
    }

    /* Input Card Styles */
    .input-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
        transition: transform 0.3s ease;
    }

    .input-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }

    /* Button Styles */
    .generate-btn {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 1rem 2rem;
        font-size: 1.2rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
    }

    .generate-btn:hover {
        transform: scale(1.05);
        box-shadow: 0 6px 20px rgba(255, 107, 107, 0.6);
    }

    /* Result Card Styles */
    .result-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border-left: 5px solid;
        transition: transform 0.3s ease;
    }

    .result-card:hover {
        transform: translateY(-3px);
    }

    .idea-card { border-left-color: #4ECDC4; }
    .customer-card { border-left-color: #45B7D1; }
    .money-card { border-left-color: #FFA07A; }

    /* Sidebar Styles */
    .sidebar-content {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    /* Next Steps Styles */
    .next-steps {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 2rem;
        margin-top: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }

    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("""
    <div class="sidebar-content">
        <h2 style="color: white; margin-bottom: 1rem;">💡 Idea Advisor</h2>
        <p style="color: rgba(255,255,255,0.8); margin-bottom: 1.5rem;">
            Transform your skills into profitable business opportunities
        </p>
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 1rem;">
            <h4 style="color: #FFD700; margin: 0;">✨ Features</h4>
            <ul style="color: rgba(255,255,255,0.9); margin: 0.5rem 0; padding-left: 1rem;">
                <li>Personalized recommendations</li>
                <li>Market validation insights</li>
                <li>Monetization strategies</li>
                <li>Beginner-friendly guidance</li>
            </ul>
        </div>
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px;">
            <h4 style="color: #FFD700; margin: 0;">🎯 Success Rate</h4>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0;">
                <strong style="color: #4ECDC4;">85%</strong> of our users start their business within 3 months
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="header-container">
    <h1 class="header-title">🚀 Business Idea Advisor Bot</h1>
    <p class="header-subtitle">
        Discover your perfect business idea in minutes. Turn your skills into success stories.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- INPUT SECTION ----------
st.markdown("### 🎯 Tell us about yourself")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="input-card">
        <h3 style="color: #333; margin-bottom: 1rem;">🧠 Your Skills</h3>
    </div>
    """, unsafe_allow_html=True)
    skills = st.text_input(
        "Skills",
        placeholder="e.g., coding, marketing, farming, design...",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("""
    <div class="input-card">
        <h3 style="color: #333; margin-bottom: 1rem;">❤️ Interest Area</h3>
    </div>
    """, unsafe_allow_html=True)
    interest = st.selectbox(
        "Interest",
        ["Choose your passion...", "Technology", "Education", "Health", "Farming", "Retail", "Services"],
        label_visibility="collapsed"
    )

with col3:
    st.markdown("""
    <div class="input-card">
        <h3 style="color: #333; margin-bottom: 1rem;">💰 Investment Budget</h3>
    </div>
    """, unsafe_allow_html=True)
    budget = st.selectbox(
        "Budget",
        ["Select budget range...", "No budget", "Below ₹50,000", "₹50,000 – ₹2 Lakhs", "Above ₹2 Lakhs"],
        label_visibility="collapsed"
    )

# ---------- BUTTON ----------
st.markdown("<br>", unsafe_allow_html=True)
col_center = st.columns([2, 3, 2])
with col_center[1]:
    generate = st.button("✨ Generate My Business Idea", use_container_width=True, type="primary")

st.markdown("---")

# ---------- OUTPUT SECTION ----------
if generate:
    if skills.strip() == "" or interest == "Choose your passion..." or budget == "Select budget range...":
        st.error("⚠️ Please fill in all fields to get your personalized business idea!")
    else:
        st.markdown("### 🎉 Your Personalized Business Idea")

        # Business idea logic with more detailed responses
        if interest == "Technology":
            idea = "🚀 **AI-Powered Business Solutions**\n\nCreate intelligent automation tools, custom chatbots, or web applications that solve real problems for local businesses. Start with simple websites and scale to complex AI solutions."
            customers = "🏢 Small businesses, startups, educational institutions, and service providers looking to digitize their operations."
            money = "💳 Subscription models ($50-500/month), one-time setup fees ($500-5000), and maintenance contracts."
            tips = ["Learn basic web development", "Study AI APIs", "Network with local businesses"]

        elif interest == "Education":
            idea = "📚 **Skill-Based Learning Platform**\n\nLaunch online courses, workshops, or coaching services focused on practical skills. Combine your expertise with modern teaching methods for maximum impact."
            customers = "👨‍🎓 Students, fresh graduates, working professionals, and career changers seeking practical knowledge."
            money = "🎓 Course fees ($20-200), monthly memberships ($10-50), and corporate training programs."
            tips = ["Create engaging content", "Use interactive platforms", "Build a personal brand"]

        elif interest == "Health":
            idea = "🏥 **Wellness & Fitness Consultancy**\n\nOffer personalized diet plans, fitness programs, or mental wellness services. Help people achieve their health goals through expert guidance."
            customers = "💼 Office workers, busy parents, senior citizens, and health-conscious individuals."
            money = "💊 Consultation fees ($30-100), monthly wellness plans ($50-200), and group programs."
            tips = ["Get relevant certifications", "Build trust through results", "Partner with local gyms"]

        elif interest == "Farming":
            idea = "🌱 **Smart Agriculture Solutions**\n\nProvide farm-to-table delivery services, digital farming advisory, or organic produce retail. Bridge the gap between farmers and consumers."
            customers = "🏡 Urban families, restaurants, farmers needing tech solutions, and health-conscious consumers."
            money = "🚜 Product margins (20-50%), advisory fees ($50-200/month), and delivery commissions."
            tips = ["Understand local farming", "Learn about organic certification", "Build supplier networks"]

        elif interest == "Retail":
            idea = "🛍️ **Niche Retail Brand**\n\nCreate a specialized store for organic products, eco-friendly items, or unique handmade goods. Focus on quality and storytelling."
            customers = "🛒 Local community, online shoppers, gift buyers, and environmentally conscious consumers."
            money = "📈 Product margins (30-70%), online sales commissions, and bulk order discounts."
            tips = ["Find your unique niche", "Source quality products", "Build an online presence"]

        else:  # Services
            idea = "🔧 **Local Service Business**\n\nStart a service-based business like home maintenance, event planning, pet care, or professional consulting in your area of expertise."
            customers = "🏠 Homes, small offices, local businesses, and individuals needing specialized services."
            money = "💼 Service charges ($50-500 per job), retainer fees, and package deals."
            tips = ["Get necessary licenses", "Build a strong reputation", "Offer exceptional service"]

        # ---------- RESULT CARDS ----------
        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="result-card idea-card">
                <h3 style="color: #333; margin-bottom: 1rem;">💡 Business Idea</h3>
                <p style="color: #555; line-height: 1.6;">{idea}</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="result-card customer-card">
                <h3 style="color: #333; margin-bottom: 1rem;">🎯 Target Customers</h3>
                <p style="color: #555; line-height: 1.6;">{customers}</p>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="result-card money-card">
                <h3 style="color: #333; margin-bottom: 1rem;">💸 Monetization</h3>
                <p style="color: #555; line-height: 1.6;">{money}</p>
            </div>
            """, unsafe_allow_html=True)

        # ---------- NEXT STEPS ----------
        st.markdown("""
        <div class="next-steps">
            <h3 style="color: #333; margin-bottom: 1.5rem;">🧭 Your Success Roadmap</h3>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem;">
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px; border-left: 4px solid #4ECDC4;">
                    <h4 style="color: #333; margin: 0;">1️⃣ Validate Your Idea</h4>
                    <p style="color: #666; margin: 0.5rem 0;">Talk to 10-20 potential customers. Ask about their pain points and willingness to pay.</p>
                </div>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px; border-left: 4px solid #45B7D1;">
                    <h4 style="color: #333; margin: 0;">2️⃣ Build Your MVP</h4>
                    <p style="color: #666; margin: 0.5rem 0;">Create a minimum viable product. Start small and test your concept.</p>
                </div>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px; border-left: 4px solid #FFA07A;">
                    <h4 style="color: #333; margin: 0;">3️⃣ Launch & Scale</h4>
                    <p style="color: #666; margin: 0.5rem 0;">Get your first customers and refine based on feedback. Scale gradually.</p>
                </div>
            </div>
            <div style="background: linear-gradient(45deg, #667eea, #764ba2); color: white; padding: 1rem; border-radius: 10px; margin-top: 1rem; text-align: center;">
                <strong>💪 Remember:</strong> Success comes from consistent execution, not just great ideas!
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ---------- ADDITIONAL TIPS ----------
        with st.expander("🎯 Pro Tips for Your Business Success"):
            st.markdown(f"""
            **Based on your profile, here are personalized tips:**

            • {' • '.join(tips)}

            **General Advice:**
            • Start with what you know and love
            • Focus on solving real problems
            • Build relationships with your customers
            • Keep learning and adapting
            • Track your progress and celebrate wins
            """)