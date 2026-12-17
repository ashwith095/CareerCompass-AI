
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

from src.resume_parser import extract_text_from_pdf
from src.skill_extractor import extract_skills
from src.job_matcher import analyze_skill_match
from src.roadmap_generator import generate_roadmap
from src.database import (
    initialize_database,
    save_progress,
    load_progress,
    save_career_recommendation,
    load_career_recommendations,
    save_chat_message,
    load_chat_history,
    clear_chat_history,
    save_student_profile,
    load_student_profile
)
from src.ai_assistant import generate_career_guidance, stream_career_guidance
from src.career_recommender import recommend_career_paths
from src.pdf_report_generator import generate_career_pdf
from src.assessment_report_generator import generate_assessment_pdf
from src.career_readiness import calculate_career_readiness

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = None

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "resume_skills" not in st.session_state:
    st.session_state.resume_skills = []

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if "match_results" not in st.session_state:
    st.session_state.match_results = None

if "roadmap" not in st.session_state:
    st.session_state.roadmap = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = load_chat_history(limit=50)

if "student_profile" not in st.session_state:
    st.session_state.student_profile = load_student_profile()

# --------------------------------------------------
# CUSTOM DESIGN - FUTURISTIC AI INTERFACE
# --------------------------------------------------

st.markdown("""
<style>

/* GLOBAL BACKGROUND */

.stApp {
    background:
        radial-gradient(
            ellipse at 15% 10%,
            rgba(37, 99, 235, 0.16),
            transparent 35%
        ),
        radial-gradient(
            ellipse at 85% 15%,
            rgba(147, 51, 234, 0.15),
            transparent 35%
        ),
        linear-gradient(
            135deg,
            #070b18,
            #10172b,
            #10102a
        );

    color: #f1f5f9;
}

/* MAIN CONTENT */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #080e20,
        #11132b
    );

    border-right: 1px solid rgba(99, 102, 241, 0.3);
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* HEADINGS */

h1, h2, h3 {
    color: #f8fafc;
    font-weight: 750;
    letter-spacing: -0.5px;
}

/* GRADIENT TEXT */

.gradient-text {
    background: linear-gradient(
        90deg,
        #22d3ee,
        #818cf8,
        #c084fc
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* HERO SECTION */

.hero {
    padding: 35px;
    border-radius: 24px;

    background: linear-gradient(
        120deg,
        rgba(15, 30, 65, 0.98),
        rgba(49, 30, 105, 0.94),
        rgba(8, 80, 105, 0.92)
    );

    border: 1px solid rgba(103, 232, 249, 0.4);

    box-shadow:
        0 0 35px rgba(56, 189, 248, 0.12);

    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 850;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
    line-height: 1.8;
}

/* DASHBOARD STAT CARDS */

.stat-card {
    background: linear-gradient(
        135deg,
        rgba(20, 30, 60, 0.92),
        rgba(12, 18, 38, 0.98)
    );

    border: 1px solid rgba(56, 189, 248, 0.35);

    border-radius: 20px;

    padding: 24px;

    min-height: 145px;

    backdrop-filter: blur(18px);

    box-shadow:
        0 0 25px rgba(56, 189, 248, 0.07);

    transition: all 0.3s ease;
}

.stat-card:hover {
    transform: translateY(-5px);

    border-color: #38bdf8;

    box-shadow:
        0 0 25px rgba(56, 189, 248, 0.2);
}

.stat-label {
    color: #cbd5e1;
    font-size: 14px;
    font-weight: 600;
}

.stat-value {
    color: #ffffff;
    font-size: 36px;
    font-weight: 850;
    margin-top: 12px;
    letter-spacing: -1px;
}

.small-muted {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 8px;
}

/* GLASSMORPHISM SECTION CARDS */

.section-card {
    background: linear-gradient(
        145deg,
        rgba(23, 36, 61, 0.96),
        rgba(15, 23, 42, 0.96)
    );

    border: 1px solid rgba(96, 165, 250, 0.25);

    border-radius: 20px;

    padding: 25px;

    margin-bottom: 20px;

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.18);

    transition: all 0.3s ease;
}

.section-card:hover {
    border-color: rgba(56, 189, 248, 0.7);

    box-shadow:
        0 10px 28px rgba(56, 189, 248, 0.12);
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        110deg,
        #2563eb,
        #7c3aed
    );

    border: 1px solid rgba(103, 232, 249, 0.6);

    border-radius: 12px;

    color: white;

    font-weight: 700;

    padding: 10px 20px;

    box-shadow:
        0 0 15px rgba(59, 130, 246, 0.15);

    transition: all 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);

    box-shadow:
        0 0 22px rgba(56, 189, 248, 0.4);

    border-color: #67e8f9;

    color: white;
}

/* METRICS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #1e293b,
        #17243d
    );

    border: 1px solid rgba(96, 165, 250, 0.3);

    padding: 20px;

    border-radius: 18px;

    box-shadow:
        0 6px 20px rgba(0, 0, 0, 0.2);
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea {
    background: rgba(15, 23, 42, 0.85);

    border: 1px solid rgba(96, 165, 250, 0.3);

    border-radius: 12px;

    color: white;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: rgba(15, 23, 42, 0.7);

    border: 1px dashed rgba(56, 189, 248, 0.5);

    border-radius: 15px;

    padding: 15px;
}

/* PROGRESS BAR */

.stProgress > div > div > div {
    background: linear-gradient(
        90deg,
        #06b6d4,
        #6366f1,
        #a855f7
    );
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: rgba(15, 23, 42, 0.75);

    border: 1px solid rgba(96, 165, 250, 0.25);

    border-radius: 14px;
}

/* CHAT INTERFACE */

[data-testid="stChatMessage"] {
    background: rgba(23, 36, 61, 0.75);

    border: 1px solid rgba(96, 165, 250, 0.2);

    border-radius: 16px;

    padding: 12px;
}

/* DIVIDERS */

hr {
    border-color: rgba(96, 165, 250, 0.25);
}

/* SUCCESS AND WARNING */

.success-text {
    color: #4ade80;
    font-weight: 700;
}

.warning-text {
    color: #fbbf24;
    font-weight: 700;
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #080d1c;
}

::-webkit-scrollbar-thumb {
    background: #334155;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #38bdf8;
}

/* ==========================================
   ADVANCED GENAI ANIMATIONS
========================================== */

/* Animated background glow */

.stApp {
    background-size: 200% 200%;
    animation: none;
}

@keyframes backgroundFlow {
    0% {
        background-position: 0% 50%;
    }

    50% {
        background-position: 100% 50%;
    }

    100% {
        background-position: 0% 50%;
    }
}

/* Animated gradient headings */

.gradient-text {
    background: linear-gradient(
        90deg,
        #22d3ee,
        #818cf8,
        #c084fc,
        #22d3ee
    );

    background-size: 300% auto;

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    animation: gradientFlow 5s linear infinite;
}

@keyframes gradientFlow {
    to {
        background-position: 300% center;
    }
}

/* Glowing dashboard cards */

.stat-card {
    animation: none;
}

@keyframes cardGlow {
    from {
        box-shadow: 0 0 8px rgba(56,189,248,0.05);
    }

    to {
        box-shadow: 0 0 20px rgba(56,189,248,0.18);
    }
}

/* Floating hero effect */

.hero {
    position: relative;
    overflow: hidden;
    animation: none;
}

@keyframes heroFloat {
    0%, 100% {
        transform: translateY(0);
    }

    50% {
        transform: translateY(-4px);
    }
}

/* AI status pulse */

.ai-status {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    color: #4ade80;
    font-weight: 700;
}

.ai-status-dot {
    width: 10px;
    height: 10px;
    min-width: 10px;
    min-height: 10px;
    display: inline-block;
    border-radius: 50%;
    background: #4ade80;
    box-shadow: 0 0 10px rgba(74, 222, 128, 0.65);
    flex-shrink: 0;
}

@keyframes statusPulse {
    0%, 100% {
        opacity: 1;
        transform: scale(1);
    }
}

/* Smooth card hover */

.section-card,
.stat-card {
    transition: border-color 0.15s ease;
}

.section-card:hover,
.stat-card:hover {
    transform: translateY(-5px);
}

/* Animated buttons */

.stButton > button {
    background-size: 200% auto;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background-position: right center;
}

/* Smooth page elements */

[data-testid="stMetric"],
[data-testid="stExpander"],
[data-testid="stChatMessage"] {
    transition: all 0.3s ease;
}

/* Respect reduced-motion accessibility */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_analysis():
    return st.session_state.analysis_data


def get_current_roadmap():
    return st.session_state.roadmap or []


def get_progress_summary():
    saved_progress = load_progress()
    roadmap = get_current_roadmap()

    total_topics = sum(
        len(item.get("topics", []))
        for item in roadmap
    )

    completed_topics = sum(
        1
        for item in roadmap
        for topic in item.get("topics", [])
        if saved_progress.get((item["skill"], topic), False)
    )

    percentage = (
        round(completed_topics / total_topics * 100)
        if total_topics else 0
    )

    return completed_topics, total_topics, percentage


def create_analysis(resume_text, job_description=""):
    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description) if job_description.strip() else []

    match_results = (
        analyze_skill_match(resume_skills, job_skills)
        if job_skills else None
    )

    missing_skills = (
        match_results["missing_skills"]
        if match_results else []
    )

    roadmap = generate_roadmap(missing_skills)

    st.session_state.resume_text = resume_text
    st.session_state.resume_skills = resume_skills
    st.session_state.job_description = job_description
    st.session_state.match_results = match_results
    st.session_state.roadmap = roadmap

    st.session_state.analysis_data = {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "match_results": match_results,
        "roadmap": roadmap
    }


# --------------------------------------------------
# SIDEBAR - CAREERCOMPASS AI
# --------------------------------------------------

NAVIGATION = [
    "🏠 Dashboard",
    "📄 Resume Analyzer",
    "🎯 Job Matcher",
    "🗺️ Learning Roadmap",
    "📊 Skill Tracker",
    "🤖 AI Career Assistant",
    "🎯 Career Recommendations",
    "👤 Student Profile",
    "ℹ️ About Project"
]

with st.sidebar:

    st.markdown(
        """
        <div style="padding: 12px 0 20px 0;">
            <div style="
                font-size: 27px;
                font-weight: 850;
                color: #ffffff;
            ">
                🧭 CareerCompass <span style="color:#38bdf8;">AI</span>
            </div>
            <p style="
                color: #94a3b8;
                font-size: 11px;
                letter-spacing: 1px;
                margin-top: 5px;
            ">
                INTELLIGENT CAREER ECOSYSTEM
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Select Module",
        NAVIGATION,
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 🚀 SYSTEM STATUS")

    st.markdown("""
    <div class="ai-status">
        <span class="ai-status-dot"></span>
        Application Active
    </div>
    """, unsafe_allow_html=True)

    if get_analysis():
        st.success("Resume analysis available")
    else:
        st.info("Upload a resume to begin")

    st.divider()

    st.caption("CareerCompass AI | Portfolio Project")



# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "🏠 Dashboard":

    st.markdown("""
<style>
.ai-hero {
    position: relative;
    overflow: hidden;
    padding: 38px;
    border-radius: 24px;
    background: linear-gradient(
        120deg,
        rgba(15, 30, 65, 0.98),
        rgba(49, 30, 105, 0.94),
        rgba(8, 80, 105, 0.92)
    );
    border: 1px solid rgba(103, 232, 249, 0.4);
    box-shadow: 0 0 35px rgba(56, 189, 248, 0.12);
    margin-bottom: 28px;
}

.ai-badge {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 30px;
    background: rgba(34, 211, 238, 0.12);
    border: 1px solid rgba(34, 211, 238, 0.45);
    color: #67e8f9;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.ai-hero h1 {
    color: white;
    font-size: 38px;
    margin-top: 20px;
    font-weight: 850;
}

.ai-hero p {
    color: #dbeafe;
    font-size: 16px;
    line-height: 1.8;
}

.ai-hero-glow {
    position: absolute;
    width: 220px;
    height: 220px;
    right: -60px;
    top: -70px;
    border-radius: 50%;
    background: rgba(34, 211, 238, 0.13);
    filter: blur(45px);
    pointer-events: none;
}
</style>

<div class="ai-hero">
    <div class="ai-hero-glow"></div>
    <div class="ai-badge">✦ INTELLIGENT CAREER ECOSYSTEM</div>
    <h1>Welcome to <span class="gradient-text">CareerCompass AI</span></h1>
    <p>
        Your future, powered by artificial intelligence.<br>
        Analyze skills. Discover opportunities. Build your career.
    </p>
</div>
""", unsafe_allow_html=True)

    completed, total, percentage = get_progress_summary()

    analysis = get_analysis()

    resume_count = len(st.session_state.resume_skills)

    match_score = 0

    if analysis and analysis.get("match_results"):
        match_score = analysis["match_results"]["match_score"]

    # --------------------------------------------------
    # CAREER READINESS SCORE
    # --------------------------------------------------

    readiness_score, readiness_components = calculate_career_readiness(
        resume_skills=st.session_state.resume_skills,
        match_results=st.session_state.match_results,
        completed_topics=completed,
        total_topics=total
    )

    st.markdown("## 🏆 Your Career Readiness Score")

    st.caption(
        "A project-defined indicator based on your resume skills, "
        "job match, learning progress and skill development."
    )

    score_col1, score_col2 = st.columns([1, 2])

    with score_col1:

        st.metric(
            "Overall Career Readiness",
            f"{readiness_score}/100"
        )

        st.progress(readiness_score / 100)

        if readiness_score >= 75:
            st.success("Strong progress! Keep developing your skills.")
        elif readiness_score >= 50:
            st.info("Good progress! Continue working on your skill gaps.")
        else:
            st.warning("Keep learning and improving your career profile.")

    with score_col2:

        st.markdown("### 📊 Score Breakdown")

        component_names = {
            "resume_score": "🧠 Resume Skills",
            "job_score": "🎯 Job Match",
            "learning_score": "📚 Learning Progress",
            "development_score": "⚡ Skill Development"
        }

        for component, label in component_names.items():

            component_score = readiness_components[component]

            st.write(f"**{label}: {component_score}%**")

            st.progress(component_score / 100)

    st.caption(
        "Score weights: Resume Skills 20% | Job Match 40% | "
        "Learning Progress 25% | Skill Development 15%. "
        "This score is an informational project metric, not a prediction "
        "of employment or hiring outcomes."
    )

    st.divider()

    # ADVANCED CAREER READINESS GAUGE

    st.markdown("### 🚀 Career Readiness Analytics")

    gauge = go.Figure()

    gauge.add_trace(go.Indicator(
        mode="gauge",
        value=readiness_score,

        domain={
            "x": [0, 1],
            "y": [0, 1]
        },

        gauge={
            "axis": {
                "range": [0, 100],
                "tickwidth": 1,
                "tickcolor": "white"
            },

            "bar": {
                "color": "#38bdf8",
                "thickness": 0.25
            },

            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 1,
            "bordercolor": "#475569",

            "steps": [
                {"range": [0, 40], "color": "#7f1d1d"},
                {"range": [40, 70], "color": "#78350f"},
                {"range": [70, 100], "color": "#14532d"}
            ]
        }
    ))

    gauge.add_annotation(
        x=0.5,
        y=0.35,
        text=f"<b>{readiness_score}/100</b>",
        showarrow=False,
        font={
            "size": 38,
            "color": "white"
        },
        xref="paper",
        yref="paper"
    )

    gauge.add_annotation(
        x=0.5,
        y=0.18,
        text="Career Readiness",
        showarrow=False,
        font={
            "size": 18,
            "color": "white"
        },
        xref="paper",
        yref="paper"
    )

    gauge.update_layout(
        height=320,
        margin=dict(l=40, r=40, t=30, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "white"}
    )

    st.plotly_chart(
        gauge,
        use_container_width=True,
        config={"displayModeBar": False},
        key="career_readiness_gauge_v2"
    )

    # --------------------------------------------------
    # DASHBOARD STATISTICS
    # --------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">🧠 Resume Skills</div>
            <div class="stat-value">{resume_count}</div>
            <div class="small-muted">Recognized skills</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">🎯 Job Match</div>
            <div class="stat-value">{match_score}%</div>
            <div class="small-muted">Latest match score</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">📚 Completed Topics</div>
            <div class="stat-value">{completed}/{total}</div>
            <div class="small-muted">Learning progress</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">⚡ Learning Progress</div>
            <div class="stat-value">{percentage}%</div>
            <div class="small-muted">Roadmap completion</div>
        </div>
        """, unsafe_allow_html=True)
    @st.cache_data(show_spinner=False)
    def prepare_skill_data(skills):

        return pd.DataFrame({
            "Skills": list(skills)
        })

    # --------------------------------------------------
    # SKILL DISTRIBUTION ANALYTICS
    # --------------------------------------------------

    st.markdown("### 🧠 Your Skill Distribution")

    if st.session_state.resume_skills:

        skill_data = prepare_skill_data(
    tuple(st.session_state.resume_skills)
)

        fig = go.Figure(go.Pie(
            labels=skill_data["Skills"],
            values=[1] * len(skill_data),
            hole=0.55,
            textinfo="label+percent"
        ))

        fig.update_layout(
            height=380,
            paper_bgcolor="rgba(0,0,0,0)",
            font={"color": "white"},
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info(
            "Upload your resume to visualize your skill distribution."
        )

    # --------------------------------------------------
    # LEARNING PROGRESS ANALYTICS
    # --------------------------------------------------

    st.markdown("### 📚 Learning Progress Analytics")

    learning_fig = go.Figure(go.Pie(
    labels=["Completed", "Remaining"],
    values=[
        completed,
        max(total - completed, 0)
    ],
    hole=0.65,
    marker=dict(
        colors=["#38bdf8", "#293b5c"]
    ),
    textinfo="label+value"
))

    learning_fig.update_layout(
        height=320,
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "white"},
        showlegend=True
    )

    st.plotly_chart(
        learning_fig,
        use_container_width=True
    )

    st.progress(percentage / 100)

    st.caption(
        f"You have completed {completed} out of {total} learning topics."
    )
    
    st.progress(percentage / 100)
    st.caption(
        f"You have completed {completed} out of {total} learning topics."
    )

    st.write("")

    left, right = st.columns([1.4, 1])

    with left:

        st.markdown("### 🚀 Start Your Career Journey")

        st.markdown("""
        <div class="section-card">
            <h3>📄 Resume Intelligence</h3>
            <p>Upload your resume and discover the skills you already possess.</p>
        </div>

        <div class="section-card">
            <h3>🎯 Job Readiness Analysis</h3>
            <p>Compare your skills with job descriptions and identify missing skills.</p>
        </div>

        <div class="section-card">
            <h3>🗺️ Personalized Learning Roadmap</h3>
            <p>Discover learning topics to improve your job readiness.</p>
        </div>
        """, unsafe_allow_html=True)

    with right:

        st.markdown("### 📈 Your Learning Progress")

        st.progress(percentage / 100)

        st.markdown(f"**{percentage}% completed**")

        if total:
            st.write(
                f"{completed} out of {total} learning topics completed."
            )
        else:
            st.info(
                "Complete a resume analysis with a job description "
                "to generate your roadmap."
            )

        st.markdown("### 💡 Quick Tip")

        st.info(
            "Keep your resume updated and focus on learning the missing skills "
            "identified by the job matcher."
        )

    st.divider()

    st.caption(
        "Note: Current skill extraction and matching use a keyword-based baseline. "
        "The platform does not make hiring decisions."
    )

    # --------------------------------------------------
    # COMPREHENSIVE CAREER ASSESSMENT DOWNLOAD
    # --------------------------------------------------

    st.divider()

    st.markdown("### 📑 Comprehensive Career Assessment")

    st.write(
        "Download a consolidated PDF containing your resume skills, "
        "job match analysis, learning roadmap and career recommendations."
    )

    if st.button(
        "📄 Generate My Career Assessment PDF",
        use_container_width=True
    ):

        try:

            saved_progress = load_progress()

            roadmap = get_current_roadmap()

            total_topics = sum(
                len(item.get("topics", []))
                for item in roadmap
            )

            completed_topics = sum(
                1
                for item in roadmap
                for topic in item.get("topics", [])
                if saved_progress.get(
                    (item["skill"], topic),
                    False
                )
            )

            progress_percentage = (
                round(completed_topics / total_topics * 100)
                if total_topics else 0
            )

            saved_recommendations = load_career_recommendations()

            latest_recommendation = (
                saved_recommendations[0][2]
                if saved_recommendations else ""
            )

            pdf_content = generate_assessment_pdf(
    resume_skills=st.session_state.resume_skills,
    match_results=st.session_state.match_results,
    roadmap=roadmap,
    completed_topics=completed_topics,
    total_topics=total_topics,
    percentage=progress_percentage,
    career_recommendations=latest_recommendation,
    career_readiness_score=readiness_score,
    readiness_components=readiness_components
)

            st.success("Your career assessment PDF is ready!")

            st.download_button(
                label="⬇️ Download Comprehensive Assessment",
                data=pdf_content,
                file_name="CareerCompass_Comprehensive_Assessment.pdf",
                mime="application/pdf",
                key="download_comprehensive_assessment",
                use_container_width=True
            )

        except Exception as error:

            st.error(
                f"Unable to generate assessment PDF: {error}"
            )

# --------------------------------------------------
# RESUME ANALYZER
# --------------------------------------------------

elif page == "📄 Resume Analyzer":

    st.title("📄 Resume Analyzer")
    st.caption("Upload your PDF resume to extract and analyze your skills.")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

    job_description = st.text_area(
        "Paste a job description (optional)",
        height=180,
        placeholder="Paste the job description here..."
    )

    if st.button("🔍 Analyze My Resume", use_container_width=True):

        if uploaded_file is None:
            st.error("Please upload your resume PDF first.")

        else:
            try:
                with st.spinner("Analyzing your resume..."):

                    resume_text = extract_text_from_pdf(uploaded_file)

                    create_analysis(
                        resume_text,
                        job_description
                    )

                st.success("Resume analysis completed successfully!")

            except Exception as error:
                st.error(f"Analysis failed: {error}")

    if st.session_state.resume_skills:

        st.divider()

        st.subheader("🧠 Your Recognized Skills")

        skills = st.session_state.resume_skills

        st.write(f"**Total recognized skills: {len(skills)}**")

        skill_columns = st.columns(3)

        for index, skill in enumerate(skills):
            with skill_columns[index % 3]:
                st.success(f"✓ {skill}")

        st.subheader("📃 Extracted Resume Text")

        with st.expander("View extracted text"):
            st.text(st.session_state.resume_text)

        if st.session_state.match_results:
            st.subheader("🎯 Job Match Summary")

            result = st.session_state.match_results

            st.metric(
                "Job Match Percentage",
                f"{result['match_score']}%"
            )


# --------------------------------------------------
# JOB MATCHER
# --------------------------------------------------

elif page == "🎯 Job Matcher":

    st.title("🎯 Job Description Matcher")

    st.caption(
        "Discover how well your current skills match a target job."
    )

    if not st.session_state.resume_skills:

        st.warning(
            "Please analyze your resume first using the Resume Analyzer page."
        )

    else:

        st.markdown("### Your Resume Skills")

        st.write(", ".join(st.session_state.resume_skills))

        job_description = st.text_area(
            "Paste the target job description",
            value=st.session_state.job_description,
            height=220,
            placeholder="Paste the full job description here..."
        )

        if st.button("⚡ Calculate Job Match", use_container_width=True):

            if not job_description.strip():
                st.error("Please paste a job description.")

            else:
                try:
                    job_skills = extract_skills(job_description)

                    results = analyze_skill_match(
                        st.session_state.resume_skills,
                        job_skills
                    )

                    st.session_state.job_description = job_description
                    st.session_state.match_results = results
                    st.session_state.roadmap = generate_roadmap(
                        results["missing_skills"]
                    )

                    st.session_state.analysis_data = {
                        "resume_skills": st.session_state.resume_skills,
                        "job_skills": job_skills,
                        "match_results": results,
                        "roadmap": st.session_state.roadmap
                    }

                    st.success("Job matching completed!")

                except Exception as error:
                    st.error(f"Unable to calculate match: {error}")

        results = st.session_state.match_results

        if results:

            st.divider()

            st.subheader("📊 Your Job Match Results")

            score = results["match_score"]

            col1, col2, col3 = st.columns(3)

            col1.metric("Match Score", f"{score}%")
            col2.metric("Matched Skills", len(results["matched_skills"]))
            col3.metric("Missing Skills", len(results["missing_skills"]))

            st.progress(score / 100)

            left, right = st.columns(2)

            with left:
                st.markdown("### ✅ Matched Skills")

                if results["matched_skills"]:
                    for skill in results["matched_skills"]:
                        st.success(skill)
                else:
                    st.info("No matching skills found.")

            with right:
                st.markdown("### ⚠️ Missing Skills")

                if results["missing_skills"]:
                    for skill in results["missing_skills"]:
                        st.warning(skill)
                else:
                    st.success("No recognized missing skills!")

            with st.expander("View additional skills"):
                for skill in results["additional_skills"]:
                    st.write(f"• {skill}")


# --------------------------------------------------
# LEARNING ROADMAP
# --------------------------------------------------

elif page == "🗺️ Learning Roadmap":

    st.title("🗺️ Personalized Learning Roadmap")

    st.caption(
        "Follow the learning topics generated from your identified skill gaps."
    )

    roadmap = get_current_roadmap()

    if not roadmap:

        st.info(
            "No roadmap is available yet. Analyze your resume with a job "
            "description to generate a personalized roadmap."
        )

    else:

        saved_progress = load_progress()

        for item in roadmap:

            skill = item["skill"]
            level = item.get("level", "Beginner")
            topics = item.get("topics", [])

            with st.expander(
                f"📚 {skill} — {level}",
                expanded=True
            ):

                st.write(f"**Skill:** {skill}")
                st.write(f"**Level:** {level}")

                for topic in topics:
                    st.write(f"• {topic}")


# --------------------------------------------------
# SKILL TRACKER
# --------------------------------------------------

elif page == "📊 Skill Tracker":

    st.title("📊 Skill Progress Tracker")

    st.caption(
        "Mark each learning topic as completed and track your progress."
    )

    roadmap = get_current_roadmap()

    if not roadmap:

        st.info(
            "Generate your learning roadmap first using the Resume Analyzer "
            "and Job Matcher."
        )

    else:

        saved_progress = load_progress()

        total_topics = sum(
            len(item.get("topics", []))
            for item in roadmap
        )

        for item in roadmap:

            skill = item["skill"]
            topics = item.get("topics", [])

            st.subheader(f"📘 {skill}")

            for index, topic in enumerate(topics):

                previous_value = saved_progress.get(
                    (skill, topic),
                    False
                )

                completed = st.checkbox(
                    topic,
                    value=previous_value,
                    key=f"tracker_{skill}_{index}_{topic}"
                )

                if completed != previous_value:
                    save_progress(skill, topic, completed)

        saved_progress = load_progress()

        completed_topics = sum(
            1
            for item in roadmap
            for topic in item.get("topics", [])
            if saved_progress.get((item["skill"], topic), False)
        )

        percentage = (
            round(completed_topics / total_topics * 100)
            if total_topics else 0
        )

        st.divider()

        st.subheader("🏆 Overall Learning Progress")

        st.progress(percentage / 100)

        st.metric(
            "Completion Percentage",
            f"{percentage}%"
        )

        st.write(
            f"Completed {completed_topics} of {total_topics} topics."
        )


# --------------------------------------------------
# AI CAREER ASSISTANT
# --------------------------------------------------

elif page == "🤖 AI Career Assistant":

    st.title("🤖 AI Career Assistant")

    st.caption(
        "Your personal AI-powered career guidance assistant "
        "powered by Ollama and Qwen 2.5."
    )

    st.markdown("""
    <div class="hero">
        <h1>🚀 Meet Your AI Career Guide</h1>
        <p>Get guidance on career planning, Data Science, AI,
        resumes, interviews and skill development.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown("### 💬 Start a Conversation")

    with col2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            clear_chat_history()
            st.session_state.chat_history = []
            st.rerun()

    # Display previous conversation
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    user_prompt = st.chat_input(
        "Ask CareerCompass AI anything..."
    )

    if user_prompt:


# Build context from the recent conversation
        previous_messages = st.session_state.chat_history[-6:]

        conversation_context = "\n".join(
            [
                f"{'Student' if message['role'] == 'user' else 'CareerCompass AI'}: "
                f"{message['content']}"
                for message in previous_messages
            ]
        )

        # Collect career information from the application
        career_context = []
        # Load saved student profile
        profile = st.session_state.student_profile

        if profile:

            career_context.append(
                "Education: "
                + profile.get("education", "Not specified")
            )

            career_context.append(
                "Career goal: "
                + profile.get("career_goal", "Not specified")
            )

            career_context.append(
                "Experience level: "
                + profile.get("experience_level", "Not specified")
            )

            career_context.append(
                "Technical skills: "
                + profile.get("technical_skills", "Not specified")
            )

            career_context.append(
                "Learning preference: "
                + profile.get("learning_preference", "Not specified")
            )

            career_context.append(
                "Daily study time: "
                + profile.get("daily_study_time", "Not specified")
            )

            career_context.append(
                "Interests: "
                + profile.get("interests", "Not specified")
            )

            career_context.append(
                "Career preferences: "
                + profile.get("career_preferences", "Not specified")
            )

        if st.session_state.resume_skills:
            career_context.append(
                "Resume skills: "
                + ", ".join(st.session_state.resume_skills)
            )

        if st.session_state.match_results:
            results = st.session_state.match_results

            career_context.append(
                "Job match score: "
                + str(results["match_score"])
                + "%"
            )

            career_context.append(
                "Matched skills: "
                + ", ".join(results["matched_skills"])
            )

            career_context.append(
                "Missing skills: "
                + ", ".join(results["missing_skills"])
            )

        if st.session_state.roadmap:
            roadmap_skills = [
                item["skill"]
                for item in st.session_state.roadmap
            ]

            career_context.append(
                "Learning roadmap skills: "
                + ", ".join(roadmap_skills)
            )

        if not career_context:
            career_context.append(
                "No resume analysis has been completed yet."
            )

        career_context_text = "\n".join(career_context)

        full_prompt = f"""
        You are CareerCompass AI.

        STUDENT CAREER PROFILE:
        {career_context_text}

        PREVIOUS CONVERSATION:
        {conversation_context}

        CURRENT STUDENT QUESTION:
        {user_prompt}

        Give practical and personalized career guidance.

        Consider the student's saved profile, education,
        career goals, experience level, technical skills,
        learning preferences, available study time and interests.

        Tailor recommendations to the student's actual situation.

        Respect the student's career preferences.

        Never assume that the student has skills or experience
        that are not supported by the available information.

        Do not invent qualifications or claim that the student
        possesses skills not listed in the profile.

        If no resume information is available, ask the student
        to complete the Resume Analyzer first when relevant.

                Provide a complete, well-structured answer.

        Explain important concepts clearly.
        Use headings, bullet points and examples when useful.
        For step-by-step questions, explain every necessary step.

        Avoid unnecessarily short answers.
        Do not leave sentences or explanations unfinished.
        """


        # Save user message
        save_chat_message("user", user_prompt)
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_prompt
        })

        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("🧠 CareerCompass AI is thinking..."):

                answer = st.write_stream(
    stream_career_guidance(full_prompt)
)

            if answer.startswith("CareerCompass AI Error:"):
                st.error(answer)

        # Save assistant response
        save_chat_message("assistant", answer)
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    st.divider()

    st.caption(
        "Powered by the locally running Ollama model qwen2.5:3b. "
        "Career guidance is informational and should be independently verified."
    )


# --------------------------------------------------
# CAREER RECOMMENDATIONS
# --------------------------------------------------

elif page == "🎯 Career Recommendations":

    st.title("🎯 AI Career Recommendations")

    st.caption(
        "Discover suitable career paths based on your "
        "resume skills and interests."
    )

    st.markdown("""
    <div class="hero">
        <h1>🚀 Discover Your Career Path</h1>
        <p>
        Explore career opportunities using your skills,
        interests and job readiness information.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📋 Your Career Profile")

    if st.session_state.resume_skills:

        st.success("Resume skills loaded successfully.")

        st.write(
            "**Your skills:**",
            ", ".join(st.session_state.resume_skills)
        )

    else:

        st.warning(
            "You have not analyzed a resume yet. "
            "You can still enter your interests."
        )

    interests = st.text_area(
        "What careers interest you?",
        placeholder=(
            "Example: Data Science, Data Analytics, "
            "Artificial Intelligence, Business Intelligence"
        ),
        height=100
    )

    if st.button(
        "✨ Generate My Career Recommendations",
        use_container_width=True
    ):

        if not interests.strip():

            st.warning(
                "Please enter your career interests first."
            )

        else:

            with st.spinner(
                "🧠 AI is analyzing your career profile..."
            ):

                recommendation_result = recommend_career_paths(
                    resume_skills=st.session_state.resume_skills,
                    interests=interests,
                    match_results=st.session_state.match_results
                )

            if recommendation_result.startswith(
                "CareerCompass AI Error:"
            ):

                st.error(recommendation_result)

            else:

                save_career_recommendation(
                    interests,
                    recommendation_result
                )

                st.success(
                    "Your career recommendations have been saved successfully!"
                )

                st.markdown("### 🏆 Your Career Recommendations")

                st.markdown(recommendation_result)

    # --------------------------------------------------
    # SAVED RECOMMENDATION HISTORY
    # --------------------------------------------------

    st.divider()

    st.markdown("### 🗂️ Saved Career Recommendation History")

    saved_recommendations = load_career_recommendations()

    if saved_recommendations:

        st.caption(
            f"Total saved recommendations: {len(saved_recommendations)}"
        )

        for record in saved_recommendations:

            recommendation_id = record[0]
            saved_interests = record[1]
            saved_result = record[2]
            created_at = record[3]

            with st.expander(
                f"Recommendation #{recommendation_id} - {created_at}"
            ):

                st.write(
                    "**Career Interests:**",
                    saved_interests
                )

                st.markdown(saved_result)

                # Prepare downloadable report

                report_content = f"""
CAREERCOMPASS AI
CAREER RECOMMENDATION REPORT
========================================

Recommendation ID: {recommendation_id}
Date Created: {created_at}

CAREER INTERESTS:
{saved_interests}

AI-GENERATED CAREER RECOMMENDATIONS:
========================================

{saved_result}

========================================
IMPORTANT NOTE:

These recommendations are AI-generated
career guidance suggestions.

They are informational only and do not
guarantee employment, salary or job outcomes.

Generated by CareerCompass AI.
"""


            # TXT report download
            st.download_button(
                label="📥 Download TXT Report",
                data=report_content,
                file_name=(
                    f"CareerCompass_Report_{recommendation_id}.txt"
                ),
                mime="text/plain",
                key=f"download_txt_{recommendation_id}",
                use_container_width=True
            )

            # PDF report generation
            try:
                pdf_content = generate_career_pdf(
                    recommendation_id=recommendation_id,
                    interests=saved_interests,
                    recommendations=saved_result,
                    created_at=created_at
                )

                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_content,
                    file_name=(
                        f"CareerCompass_Report_{recommendation_id}.pdf"
                    ),
                    mime="application/pdf",
                    key=f"download_pdf_{recommendation_id}",
                    use_container_width=True
                )

            except Exception as error:
                st.error(
                    f"Unable to generate PDF report: {error}"
                )

# --------------------------------------------------
# STUDENT PROFILE
# --------------------------------------------------

elif page == "👤 Student Profile":

    st.title("👤 Student Profile")

    st.caption(
        "Create your personal profile to receive "
        "more relevant AI-powered career guidance."
    )

    profile = st.session_state.student_profile

    with st.form("student_profile_form"):

        st.subheader("🎓 Education")

        education = st.text_input(
            "Current Education",
            value=profile.get("education", ""),
            placeholder="Example: B.Tech CSE"
        )

        st.subheader("🎯 Career Goals")

        career_goal = st.text_input(
            "Target Career",
            value=profile.get("career_goal", ""),
            placeholder="Example: Data Scientist"
        )

        experience_level = st.selectbox(
            "Technical Experience Level",
            ["Beginner", "Intermediate", "Advanced"],
            index=(
                ["Beginner", "Intermediate", "Advanced"].index(
                    profile.get("experience_level", "Beginner")
                )
                if profile.get("experience_level", "Beginner")
                in ["Beginner", "Intermediate", "Advanced"]
                else 0
            )
        )

        technical_skills = st.text_area(
            "Technical Skills",
            value=profile.get("technical_skills", ""),
            placeholder="Python, SQL, Excel..."
        )

        st.subheader("📚 Learning Preferences")

        learning_preference = st.selectbox(
            "Preferred Learning Style",
            [
                "Step-by-step",
                "Practical projects",
                "Video tutorials",
                "Reading and documentation",
                "Mixed learning"
            ],
            index=(
                [
                    "Step-by-step",
                    "Practical projects",
                    "Video tutorials",
                    "Reading and documentation",
                    "Mixed learning"
                ].index(
                    profile.get(
                        "learning_preference",
                        "Step-by-step"
                    )
                )
                if profile.get(
                    "learning_preference",
                    "Step-by-step"
                ) in [
                    "Step-by-step",
                    "Practical projects",
                    "Video tutorials",
                    "Reading and documentation",
                    "Mixed learning"
                ]
                else 0
            )
        )

        daily_study_time = st.text_input(
            "Daily Study Availability",
            value=profile.get("daily_study_time", ""),
            placeholder="Example: 2-3 hours"
        )

        st.subheader("💡 Interests and Preferences")

        interests = st.text_area(
            "Areas of Interest",
            value=profile.get("interests", ""),
            placeholder="AI, Data Science, Machine Learning..."
        )

        career_preferences = st.text_area(
            "Career Preferences",
            value=profile.get("career_preferences", ""),
            placeholder="High salary, remote work, government jobs..."
        )

        submitted = st.form_submit_button(
            "💾 Save Student Profile",
            use_container_width=True
        )

        if submitted:

            updated_profile = {
                "education": education,
                "career_goal": career_goal,
                "experience_level": experience_level,
                "technical_skills": technical_skills,
                "learning_preference": learning_preference,
                "daily_study_time": daily_study_time,
                "interests": interests,
                "career_preferences": career_preferences
            }

            save_student_profile(updated_profile)

            st.session_state.student_profile = updated_profile

            st.success("Student profile saved successfully!")

            st.rerun()

# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "ℹ️ About Project":

    st.title("ℹ️ About CareerCompass AI")

    st.markdown("""
    <div class="hero">
        <h1>🧭 CareerCompass AI</h1>
        <p>
        Explainable Career Guidance and Job Readiness Platform
        for Indian Freshers.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎯 Project Objective")

    st.write(
        "CareerCompass AI helps fresh graduates understand their skills, "
        "compare their profiles with job requirements, identify skill gaps, "
        "and organize their learning journey."
    )

    st.markdown("### ⚙️ Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "SQLite",
        "Pandas",
        "PDF Text Extraction",
        "Keyword-Based Skill Extraction",
        "Explainable Skill Matching"
    ]

    for technology in technologies:
        st.write(f"✓ {technology}")

    st.markdown("### ✨ Current Features")

    features = [
        "PDF Resume Analysis",
        "Resume Skill Extraction",
        "Job Description Skill Matching",
        "Explainable Match Score",
        "Missing Skill Identification",
        "Personalized Learning Roadmap",
        "Learning Progress Tracking",
        "SQLite Progress Persistence",
        "Interactive Dashboard"
    ]

    for feature in features:
        st.write(f"✓ {feature}")

    st.markdown("### 🔮 Future Development")

    st.write(
        "Future versions can introduce AI-powered career recommendations, "
        "live job discovery, interview preparation, certification suggestions, "
        "and portfolio-building assistance."
    )

    st.divider()

    st.caption(
        "CareerCompass AI | Developed as a student portfolio project."
    )
