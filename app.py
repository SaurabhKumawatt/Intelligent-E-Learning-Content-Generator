import streamlit as st

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="AI Learning Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown(
    """
    <style>

    /* MAIN BACKGROUND */
    .stApp {
        background: linear-gradient(
            135deg,
            #0f172a,
            #111827,
            #1e293b
        );
        color: white;
    }

    /* REMOVE STREAMLIT DEFAULTS */
    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        visibility: hidden;
    }

    /* HERO SECTION */
    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        line-height: 1.1;
        color: white;
        margin-bottom: 1rem;
    }

    .hero-highlight {
        color: #38bdf8;
    }

    .hero-subtitle {
        font-size: 1.2rem;
        color: #cbd5e1;
        max-width: 750px;
        line-height: 1.8;
        margin-bottom: 2rem;
    }

    /* BUTTONS */
    .stButton > button {
        width: 100%;
        border-radius: 14px;
        border: none;
        padding: 0.9rem 1rem;
        font-size: 1rem;
        font-weight: 600;
        background: linear-gradient(
            90deg,
            #2563eb,
            #38bdf8
        );
        color: white;
        transition: 0.3s;
    }

    .stButton > button:hover {
        transform: scale(1.02);
        background: linear-gradient(
            90deg,
            #1d4ed8,
            #0ea5e9
        );
    }

    /* FEATURE CARDS */
    .feature-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.08);
        padding: 1.5rem;
        border-radius: 18px;
        backdrop-filter: blur(12px);
        min-height: 240px;
    }

    .feature-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin-top: 1rem;
        margin-bottom: 0.8rem;
        color: white;
    }

    .feature-text {
        color: #cbd5e1;
        line-height: 1.7;
        font-size: 0.95rem;
    }

    /* HEADER */
    .top-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-top: 0.5rem;
        padding-bottom: 1rem;
    }

    .logo {
        font-size: 1.5rem;
        font-weight: 800;
        color: white;
    }

    .nav-links {
        display: flex;
        gap: 20px;
        color: #cbd5e1;
        font-weight: 500;
    }

    .nav-links span {
        cursor: not-allowed;
        opacity: 0.8;
    }

    /* STATS */
    .stat-box {
        background: rgba(255,255,255,0.05);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.08);
    }

    .stat-number {
        font-size: 2rem;
        font-weight: 800;
        color: #38bdf8;
    }

    .stat-label {
        color: #cbd5e1;
        margin-top: 0.5rem;
    }

    /* FOOTER */
    .footer {
        text-align: center;
        color: #94a3b8;
        padding-top: 3rem;
        padding-bottom: 1rem;
        font-size: 0.9rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------------
# HEADER
# -----------------------------------

st.html(
    """
    <div class="top-header">

        <div class="logo">
            🧠 AI Learning Platform
        </div>

        <div class="nav-links">
            <span>Home</span>
            <span>Features</span>
            <span>Pricing</span>
            <span>Login</span>
            <span>Sign Up</span>
        </div>

    </div>
    """
)

st.divider()

# -----------------------------------
# HERO SECTION
# -----------------------------------

left, right = st.columns([1.3, 1])

with left:

    st.markdown(
        """
        <div class="hero-title">
            Learn Anything With
            <span class="hero-highlight">
                AI-Powered
            </span>
            Education
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero-subtitle">

        Generate professional learning materials,
        quizzes, flashcards, AI video lessons,
        narration audio, teaching PPTs,
        and visual explanations instantly.

        Designed for students, educators,
        developers, and self-learners.

        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🚀 Open Generator"
        ):

            st.switch_page(
                "pages/1_Generator.py"
            )

    with col2:

        if st.button(
            "📚 View History"
        ):

            st.switch_page(
                "pages/2_History.py"
            )

with right:

    st.image(
        "https://images.unsplash.com/photo-1516321318423-f06f85e504b3",
        width="stretch"
    )

st.markdown("<br><br>", unsafe_allow_html=True)

# -----------------------------------
# STATS SECTION
# -----------------------------------

st.subheader("📈 Platform Capabilities")

stat1, stat2, stat3, stat4 = (
    st.columns(4)
)

with stat1:

    st.markdown(
        """
        <div class="stat-box">
            <div class="stat-number">
                9+
            </div>
            <div class="stat-label">
                AI Learning Modules
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with stat2:

    st.markdown(
        """
        <div class="stat-box">
            <div class="stat-number">
                2
            </div>
            <div class="stat-label">
                Languages Supported
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with stat3:

    st.markdown(
        """
        <div class="stat-box">
            <div class="stat-number">
                AI
            </div>
            <div class="stat-label">
                Vision + Audio + Video
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with stat4:

    st.markdown(
        """
        <div class="stat-box">
            <div class="stat-number">
                PPT
            </div>
            <div class="stat-label">
                Teaching Presentation Export
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br><br>", unsafe_allow_html=True)

# -----------------------------------
# FEATURES SECTION
# -----------------------------------

st.subheader("✨ Core Features")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
        <div class="feature-card">

        ## 📘

        <div class="feature-title">
            AI Learning Generation
        </div>

        <div class="feature-text">

        Generate structured notes,
        quizzes, flashcards,
        ELI5 explanations,
        and further reading resources
        instantly from any topic.

        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
        <div class="feature-card">

        ## 🎬

        <div class="feature-title">
            AI Video & Audio Lessons
        </div>

        <div class="feature-text">

        Automatically generate narrated
        educational videos with synchronized
        slides, professional visuals,
        and AI voice narration.

        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with col3:

    st.markdown(
        """
        <div class="feature-card">

        ## 🧠

        <div class="feature-title">
            Vision + Teaching PPT
        </div>

        <div class="feature-text">

        Upload diagrams, handwritten notes,
        or formulas and generate
        AI-powered teaching presentations
        with explanations and speaker notes.

        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br><br>", unsafe_allow_html=True)

# -----------------------------------
# CTA SECTION
# -----------------------------------

st.html(
    """
    <div style="
        text-align:center;
        padding: 2rem 0;
    ">

        <h1 style="
            color:white;
            font-size:2.5rem;
            font-weight:800;
        ">
            Ready to Transform Learning?
        </h1>

        <p style="
            color:#cbd5e1;
            font-size:1.1rem;
            max-width:700px;
            margin:auto;
            line-height:1.8;
        ">
            Start generating AI-powered
            educational content in seconds.
        </p>

    </div>
    """
)
if st.button(
    "🚀 Start Learning Now"
):

    st.switch_page(
        "pages/1_Generator.py"
    )

# -----------------------------------
# FOOTER
# -----------------------------------

st.markdown(
    """
    <div class="footer">

    <br><br>

    © 2026 AI Learning Platform.
    All rights reserved.

    </div>
    """,
    unsafe_allow_html=True
)