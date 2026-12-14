
# CareerCompass AI 🚀
### AI-Powered Career Guidance and Skill Development Platform

CareerCompass AI is an AI-powered career guidance platform designed to help students and job seekers understand their skills, identify career opportunities, discover skill gaps, and build personalized learning roadmaps.

The platform combines resume analysis, job matching, local AI-powered career assistance, learning progress tracking, and career readiness assessment in one application.

---
---

## 📸 Application Screenshots

### 1. Dashboard
![CareerCompass AI Dashboard](assets/dashboard.png)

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
- Identify matched and missing skills.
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
- Generate professional PDF assessment reports.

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

---

## ⚙️ Installation and Setup

### Prerequisites
- Python installed.
- Git installed.
- Ollama installed for local AI functionality.

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Career Compass AI"
```

Replace the repository URL with your actual GitHub repository URL.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Set up the local AI model

Install Ollama and download the required model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before using the local AI assistant.

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

---

## 🧪 Testing

Run the Career Readiness automated tests:

```bash
python -m pytest tests/test_career_readiness.py -v
```

Run Python syntax compilation checks:

```bash
python -m compileall app.py src tests
```

---

## 📊 Career Readiness Score

The project calculates a weighted score using four components:

| Component | Weight |
|---|---:|
| Resume Skills | 20% |
| Job Match | 40% |
| Learning Progress | 25% |
| Skill Development | 15% |

This is a project-defined indicator, not a validated measure of employability.

---


Career Compass AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│
├── data/
│   └── PROJECT_TESTING_SUMMARY.md
│
├── src/
│   ├── __init__.py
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


## 🔒 Privacy and Security

- Local SQLite databases are excluded from Git tracking.
- Uploaded resume files are excluded from Git tracking.
- Environment variables and local secrets are excluded.
- Local AI processing is available through Ollama.

---

## 🚀 Future Enhancements

- Expand automated testing across all modules.
- Improve AI recommendation accuracy.
- Add additional career assessment features.
- Enhance user interface and experience.
- Deploy the application online.
- Add more learning resource integrations.

---

## 👨‍💻 Project Status

Core application features implemented.

Automated Career Readiness tests passing.

Project documentation and GitHub preparation in progress.

---

## 📄 License

License to be determined.
