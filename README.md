# 🚀 CareerCompass AI
### AI-Powered Career Guidance Platform

CareerCompass AI is an intelligent, AI-powered career guidance platform designed to help students explore career opportunities, analyze resumes, identify skill gaps, build personalized learning roadmaps, track skill development, and receive AI-powered career guidance.

The platform combines Python, Machine Learning, Streamlit, SQLite, and Large Language Models to provide an integrated career development experience.

🌐 **Live Application:** https://careercompass-ai-ddttpqkwrscuzzuyzm5jdj.streamlit.app/

💻 **GitHub Repository:** https://github.com/ashwith095/CareerCompass-AI

---

## ✨ Key Features

| Feature | Description |
|---|---|
| Student Profile | Manage educational background, career goals, technical skills, and learning preferences. |
| Resume Analyzer | Extract resume information and identify technical skills from uploaded PDF resumes. |
| Job Matcher | Compare resume skills against job descriptions and calculate skill-match percentages. |
| Learning Roadmap | Generate structured learning plans with objectives, exercises, and projects. |
| Skill Tracker | Monitor completed learning topics and track skill development progress. |
| Career Recommendations | Explore suitable career paths based on student information and skills. |
| AI Career Assistant | Receive personalized AI-powered career guidance and learning assistance. |
| Career Readiness | Evaluate career preparation progress using a readiness score. |
| PDF Reports | Generate downloadable career and assessment reports. |

---

## 🤖 AI Integration

CareerCompass AI uses a hybrid AI architecture supporting both local and cloud-based AI models.

### 1. Local AI – Ollama

- Runtime: Ollama
- Model: Qwen 2.5 3B
- Runs locally on the user's computer.
- Supports AI-powered career guidance without requiring a cloud AI API key.

### 2. Cloud AI – Groq

- API Provider: Groq
- Model: OpenAI GPT-OSS 20B
- Supports cloud-based AI responses.
- Uses secure API key configuration through environment variables or Streamlit Secrets.

### Hybrid AI Architecture

- When a Groq API key is configured, the application uses Groq.
- When no Groq API key is available, the application falls back to local Ollama.

This architecture allows the application to support both local development and cloud deployment.

---

## 📸 Application Screenshots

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

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend and Application Framework | Streamlit |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Local AI Integration | Ollama, Qwen 2.5 3B |
| Cloud AI Integration | Groq API, OpenAI GPT-OSS 20B |
| Database | SQLite |
| PDF Processing | pypdf, ReportLab |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

---

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)
- Ollama for local AI functionality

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

### 5. Configure Local AI

Install Ollama and download the Qwen 2.5 3B model:

```bash
ollama pull qwen2.5:3b
```

Ensure Ollama is running locally.

### 6. Configure Optional Groq Cloud AI

Create a Groq API key through the Groq Console.

For local PowerShell testing, configure the key as an environment variable:

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

For Streamlit Community Cloud, configure the key in the application's Secrets settings:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

**Security:** Never commit API keys, `.env` files containing secrets, or Streamlit secrets files to GitHub.

### 7. Launch the Application

```bash
python -m streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

---

## 🧪 Testing

CareerCompass AI includes an automated test suite to verify important application functionality.

### Run All Tests

```bash
python -m pytest -v
```

### Test Results

**69 tests passed successfully.**

### Check Python Syntax

```bash
python -m compileall app.py src tests
```

---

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
├── screenshots/
│   ├── dashboard.png
│   ├── student_profile.png
│   ├── resume_analyzer.png
│   ├── job_matcher.png
│   ├── learning_roadmap.png
│   ├── skill_tracker.png
│   ├── career_recommendations.png
│   ├── ai_career_assistant.png
│   └── career_readiness.png
│
├── assets/
│   └── Application assets
│
├── data/
│   └── careercompass.db
│
└── .streamlit/
    └── config.toml
```

---

## 🎯 Project Objective

The primary objective of CareerCompass AI is to simplify career planning for students by bringing resume analysis, skill assessment, career recommendations, personalized learning roadmaps, progress tracking, and AI-powered assistance together in a single platform.

The project demonstrates the practical integration of application development, machine learning concepts, database management, and Large Language Models.

---

## 🔮 Future Enhancements

- Advanced career recommendation algorithms.
- Integration with real-time job opportunities.
- Additional machine learning models.
- Enhanced AI response quality and performance.
- More personalized learning recommendations.
- Improved user interface and experience.

---

## 👨‍💻 Developer

**Ashwith Kumar**

B.Tech – Computer Science and Engineering (Data Science)

GitHub: https://github.com/ashwith095

---

⭐ If you find this project interesting, consider giving the repository a star!

**CareerCompass AI – Your Intelligent Career Companion.**