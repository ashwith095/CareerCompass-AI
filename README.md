# 🚀 CareerCompass AI
### AI-Powered Career Guidance Platform

CareerCompass AI is an intelligent career guidance platform designed to help students explore career opportunities, analyze resumes, identify skill gaps, generate personalized learning roadmaps, and receive AI-powered career guidance.

The application integrates Python, Machine Learning, Streamlit, SQLite, and locally running Large Language Models to provide an integrated career development experience.

## ✨ Key Features

- **Student Profile:** Store educational background, career goals, technical skills, and learning preferences.
- **Resume Analyzer:** Extract resume information and identify technical skills.
- **Job Matcher:** Compare resume skills with job descriptions and calculate skill-match percentages.
- **Learning Roadmap:** Generate structured learning plans and track progress.
- **Skill Tracker:** Monitor completed learning topics and skill development.
- **Career Recommendations:** Explore suitable career paths based on student information.
- **AI Career Assistant:** Receive personalized career guidance using Ollama and Qwen 2.5.
- **Career Readiness:** Evaluate career preparation progress.
- **PDF Reports:** Generate downloadable career and assessment reports.

## Application Screenshots

### 1. Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. Student Profile
![Student Profile](screenshots/student_profile.png)

### 3. Resume Analyzer
![Resume Analyzer](screenshots/resume_analyzer.png)

### 4. Job Matcher
![Job Matcher](screenshots/job_matcher.png)

### 5. Learning Roadmap
![Learning Roadmap](screenshots/learning_roadmap.png)

### 6. Skill Tracker
![Skill Tracker](screenshots/skill_tracker.png)

### 7. Career Recommendations
![Career Recommendations](screenshots/career_recommendations.png)

### 8. AI Career Assistant
![AI Career Assistant](screenshots/ai_career_assistant.png)

### 9. Career Readiness
![Career Readiness](screenshots/career_readiness.png)

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib |
| AI Integration | Ollama, Qwen 2.5 |
| Database | SQLite |
| PDF Processing | pypdf, ReportLab |
| Testing | Pytest |
| Version Control | Git, GitHub |

## 💻 Installation Instructions

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/ashwith095/CareerCompass-AI.git
cd CareerCompass-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install the AI Model

Install Ollama and download Qwen 2.5:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running locally.

### 6. Launch the Application

```bash
python -m streamlit run app.py
```

Open your browser and navigate to:

```text
http://localhost:8501
```

## 🧪 Testing

Run the automated test suite:

```bash
python -m pytest -v
```

Check Python syntax:

```bash
python -m compileall app.py src tests
```

## 📂 Project Structure

```text
CareerCompass-AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── ai_assistant.py
│   ├── database.py
│   └── application modules
│
├── tests/
│   ├── test_ai_assistant.py
│   ├── test_database.py
│   ├── test_job_matcher.py
│   ├── test_pdf_reports.py
│   └── other test modules
│
├── assets/
│   └── Application screenshots
│
└── data/
    └── careercompass.db
```

## 🎯 Project Objective

The primary objective of CareerCompass AI is to simplify career planning for students by combining resume analysis, skill assessment, career recommendations, personalized learning roadmaps, and AI-powered assistance in one platform.

## 🔮 Future Enhancements

- Advanced career recommendation algorithms.
- Improved AI response speed.
- Additional machine learning models.
- Expanded job-market integration.
- Enhanced user interface and experience.

## 👨‍💻 Developer

**Ashwith Kumar**

GitHub: https://github.com/ashwith095

---

*CareerCompass AI – Your Intelligent Career Companion.*