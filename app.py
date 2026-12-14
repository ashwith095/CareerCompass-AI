
import streamlit as st
import pandas as pd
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
    load_career_recommendations
)
from src.ai_assistant import generate_career_guidance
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
    st.session_state.chat_history = []

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at top left, #18264b 0%, transparent 35%),
        linear-gradient(135deg, #080d1c 0%, #10172b 55%, #10102a 100%);
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid #253252;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.main-title {
    font-size: 43px;
    font-weight: 850;
    letter-spacing: -1.5px;
    color: #ffffff;
    margin-bottom: 5px;
}

.gradient-text {
    background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #a5b4cc;
    font-size: 16px;
    margin-bottom: 25px;
}

.hero {
    padding: 30px;
    border-radius: 22px;
    background: linear-gradient(120deg, #172554, #312e81, #164e63);
    border: 1px solid #475569;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 35px;
    margin-bottom: 8px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.stat-card {
    background: linear-gradient(145deg, #17243d, #111827);
    border: 1px solid #334766;
    border-radius: 17px;
    padding: 22px;
    min-height: 135px;
}

.stat-label {
    color: #94a3b8;
    font-size: 14px;
}

.stat-value {
    color: #ffffff;
    font-size: 31px;
    font-weight: 800;
    margin-top: 9px;
}

.section-card {
    background: #121d32;
    border: 1px solid #293b5c;
    border-radius: 17px;
    padding: 22px;
    margin-bottom: 15px;
}

.small-muted {
    color: #94a3b8;
    font-size: 13px;
}

.success-text {
    color: #4ade80;
    font-weight: 700;
}

.warning-text {
    color: #fbbf24;
    font-weight: 700;
}

.stButton > button {
    border-radius: 10px;
    border: 1px solid #38bdf8;
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    font-weight: 700;
    padding: 9px 18px;
}

.stButton > button:hover {
    border-color: #67e8f9;
    color: white;
}

div[data-testid="stMetric"] {
    background: #17243d;
    border: 1px solid #334766;
    padding: 15px;
    border-radius: 14px;
}

h1, h2, h3 {
    color: #f8fafc;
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
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 🧭 CareerCompass AI")
    st.caption("Your intelligent career companion")

    st.divider()

    page = st.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "📄 Resume Analyzer",
        "🎯 Job Matcher",
        "🗺️ Learning Roadmap",
        "📊 Skill Tracker",
        "🤖 AI Career Assistant",
        "🎯 Career Recommendations",
        "ℹ️ About Project"
    ],
    label_visibility="visible"
)

    st.divider()

    st.markdown("### 🚀 Project Status")
    st.caption("Core career analysis features")

    if get_analysis():
        st.success("Resume analysis available")
    else:
        st.info("Upload a resume to begin")

    st.markdown("---")
    st.caption("CareerCompass AI | Portfolio Project")



# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🧭 Welcome to <span class="gradient-text">CareerCompass AI</span></h1>
        <p>Your personal AI-powered career guidance and job readiness platform.</p>
        <p>Analyze your skills. Discover career gaps. Build your future.</p>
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
        Use the student's actual skills and identified skill gaps
        whenever relevant.

        Do not invent qualifications or claim that the student
        possesses skills not listed in the profile.

        If no resume information is available, ask the student
        to complete the Resume Analyzer first when relevant.

        Keep the answer beginner-friendly and concise.
        """


        # Save user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_prompt
        })

        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("🧠 CareerCompass AI is thinking..."):

                answer = generate_career_guidance(full_prompt)

            if answer.startswith("CareerCompass AI Error:"):
                st.error(answer)
            else:
                st.markdown(answer)

        # Save assistant response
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


    else:

        st.info(
            "No saved career recommendations yet. "
            "Generate your first recommendation above."
        )

    st.divider()

    st.caption(
        "Powered by local Ollama Qwen 2.5 3B. "
        "Recommendations are AI-generated suggestions, "
        "not guaranteed job outcomes."
    )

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
