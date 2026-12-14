# 🚀 CareerCompass AI
### AI-Powered Career Guidance and Skill Development Platform

CareerCompass AI is an AI-powered career guidance platform designed to help students and job seekers understand their skills, explore career opportunities, identify skill gaps, and build personalized learning roadmaps.

It combines resume analysis, job matching, AI-powered career assistance, learning progress tracking, career recommendations, and career readiness assessment in one application.

**GitHub Repository:** https://github.com/ashwith095/CareerCompass-AI

---

## 📸 Application Screenshots

### 1. Dashboard
![Dashboard](assets/dashboard.png)

### 2. Resume Analyzer
![Resume Analyzer](assets/resume_analyzer.png)

### 3. Job Matcher
![Job Matcher](assets/job_matcher.png)

### 4. Learning Roadmap
![Learning Roadmap](assets/learning_roadmap.png)

### 5. Skill Tracker
![Skill Tracker](assets/skill_tracker.png)

### 6. AI Career Assistant
![AI Career Assistant](assets/ai_career_assistant.png)

### 7. Career Recommendations
![Career Recommendations](assets/career_recommendations.png)

### 8. Career Readiness Assessment
![Career Readiness](assets/career_readiness.png)

---

## 🌟 Key Features

### 1. Resume Analyzer
- Upload PDF resumes.
- Extract resume text.
- Identify technical and professional skills.

### 2. Smart Job Matcher
- Compare resume skills with job descriptions.
- Identify matching and missing skills.
- Calculate job compatibility scores.

### 3. Personalized Learning Roadmap
- Generate learning roadmaps based on skill gaps.
- Organize learning topics.
- Track completed learning activities.

### 4. AI Career Assistant
- AI-powered career guidance.
- Context-aware recommendations.
- Local AI inference using Ollama and Qwen 2.5 3B.
- Conversation history.

### 5. Career Recommendations
- Explore suitable career paths.
- Receive personalized career suggestions.
- Save and review recommendations.

### 6. Skill Tracker
- Monitor learning progress.
- Save progress using SQLite.
- Track completed learning topics.

### 7. Career Readiness Assessment
- Calculate a weighted Career Readiness Score.
- Evaluate resume skills, job matching, learning progress, and skill development.
- Generate PDF assessment reports.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Matplotlib, Plotly |
| PDF Processing | PyPDF |
| PDF Generation | ReportLab |
| AI Integration | Ollama, Qwen 2.5 3B |
| Database | SQLite |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Development Environment | VS Code |

---

## 🏗️ Project Architecture

CareerCompass AI follows a modular Python application structure.

```text
CareerCompass-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   ├── dashboard.png
│   ├── resume_analyzer.png
│   ├── job_matcher.png
│   ├── learning_roadmap.png
│   ├── skill_tracker.png
│   ├── ai_career_assistant.png
│   ├── career_recommendations.png
│   └── career_readiness.png
│
├── data/
│   └── PROJECT_TESTING_SUMMARY.md
│
├── src/
│   ├── ai_assistant.py
│   ├── assessment_report_generator.py
│   ├── career_readiness.py
│   ├── career_recommender.py
│   ├── database.py
│   ├── job_matcher.py
│   ├── pdf_report_generator.py
│   ├── progress_dashboard.py
│   ├── progress_store.py
│   ├── resume_parser.py
│   ├── roadmap_generator.py
│   └── skill_extractor.py
│
└── tests/
    ├── CAREER_READINESS_TEST_REPORT.md
    ├── test_career_readiness.py
    └── test_job_matcher.py
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later (a compatible Python version).
- Git.
- Ollama for local AI functionality.

### Step 1: Clone the repository

```bash
git clone https://github.com/ashwith095/CareerCompass-AI.git
cd CareerCompass-AI
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure local AI

Install Ollama and download the required model:

```bash
ollama pull qwen2.5:3b
```

Make sure the Ollama server is running before using the AI Career Assistant.

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

---

## 🧪 Testing

Run the Career Readiness automated tests:

```bash
python -m pytest tests/test_career_readiness.py -v
```

Run all automatically discovered tests:

```bash
python -m pytest -v
```

Check Python syntax:

```bash
python -m compileall app.py src tests
```

---

## 📊 Career Readiness Score

The application calculates a project-defined Career Readiness Score using four components.

| Component | Weight |
|---|---:|
| Resume Skills | 20% |
| Job Match | 40% |
| Learning Progress | 25% |
| Skill Development | 15% |
| **Total** | **100%** |

This score is an informational project metric, not a validated measure of employability.

---

## 🔒 Privacy and Security

- Local SQLite databases are excluded from Git tracking.
- Uploaded resume files are excluded from Git tracking.
- Environment variables and local secrets are excluded.
- Local AI inference is available through Ollama.

Users should avoid uploading sensitive personal information to public repositories.

---

## 🚀 Future Enhancements

- Expand automated testing across all application modules.
- Improve AI recommendation accuracy.
- Introduce additional career assessment features.
- Enhance the user interface and experience.
- Deploy the application online.
- Integrate additional learning resources.
- Improve resume analysis and job matching capabilities.

---

## 👨‍💻 Project Status

**Current Status:** Core application implemented.

- Resume Analyzer: Implemented.
- Job Matcher: Implemented.
- Learning Roadmap: Implemented.
- AI Career Assistant: Implemented.
- Career Recommendations: Implemented.
- Skill Tracker: Implemented.
- Career Readiness Assessment: Implemented.
- GitHub publication: Completed.

Further testing, documentation improvements, and deployment are ongoing.

---

## 📄 License

No open-source license has been selected yet. All rights are reserved by the project owner unless a license is added.