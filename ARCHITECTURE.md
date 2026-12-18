# CareerCompass AI – System Architecture

## 1. Overview

CareerCompass AI is an AI-powered career guidance platform developed using Python and Streamlit.

The application integrates resume analysis, job matching, career recommendations, personalized learning roadmaps, skill tracking, career readiness assessment and AI-powered assistance.

## 2. System Architecture

The application follows a modular architecture consisting of five primary layers.

### Presentation Layer
- Streamlit
- Interactive dashboards
- User input and navigation
- Data visualization

### Application Logic Layer
- Resume parsing
- Skill extraction
- Job matching
- Career recommendations
- Learning roadmap generation
- Career readiness calculation
- PDF report generation

### AI Integration Layer
- Groq Cloud API
- Ollama local inference
- Qwen 2.5 3B
- Streaming AI responses

### Machine Learning and Data Processing Layer
- Python
- Pandas
- NumPy
- Scikit-learn

### Database Layer
- SQLite
- Student profile storage
- Learning progress tracking
- Career recommendation history
- Conversation history

## 3. AI Integration Architecture

CareerCompass AI supports two AI inference options.

**Primary AI Provider: Groq Cloud**

The application uses the Groq API when a valid API key is configured.

**Local AI Provider: Ollama**

When the Groq API key is unavailable, the application uses the locally installed Ollama model Qwen 2.5 3B.

The application supports both standard and streaming AI responses.

## 4. Database Architecture

The application uses SQLite for persistent data storage.

Database tables include:

| Table | Purpose |
|---|---|
| skill_progress | Stores learning progress |
| career_recommendations | Stores career recommendations |
| conversation_memory | Stores AI conversation history |
| student_profile | Stores student information |

## 5. Main Application Modules

| Module | Responsibility |
|---|---|
| app.py | Main Streamlit application |
| ai_assistant.py | AI integration |
| resume_parser.py | PDF resume text extraction |
| skill_extractor.py | Technical skill identification |
| job_matcher.py | Resume and job description matching |
| career_recommender.py | Career path recommendations |
| roadmap_generator.py | Learning roadmap generation |
| career_readiness.py | Career readiness assessment |
| database.py | SQLite database operations |
| pdf_report_generator.py | Career PDF reports |
| assessment_report_generator.py | Assessment PDF reports |

## 6. Application Workflow

1. Student creates a profile.
2. Student uploads a resume.
3. Application extracts resume text.
4. Technical skills are identified.
5. Student compares skills against job requirements.
6. Application identifies skill gaps.
7. Personalized learning roadmaps are generated.
8. Student tracks learning progress.
9. Career recommendations and readiness assessments are generated.
10. AI Career Assistant provides additional guidance.

## 7. Technology Stack

- Programming: Python
- Frontend: Streamlit
- Machine Learning: Scikit-learn
- Data Processing: Pandas, NumPy
- Visualization: Plotly, Matplotlib
- AI Integration: Groq API, Ollama
- Language Model: Qwen 2.5 3B
- Database: SQLite
- PDF Processing: pypdf, ReportLab
- Testing: Pytest
- Version Control: Git and GitHub

## 8. Deployment

The application is deployed using Streamlit Community Cloud.

The cloud deployment uses Groq API credentials configured through Streamlit Secrets.

Local development supports Ollama-based inference.

## 9. Testing

The project includes automated tests covering:

- AI assistant functionality
- Resume parsing
- Skill extraction
- Job matching
- Database operations
- Career readiness
- Learning roadmaps
- PDF report generation

## 10. Future Enhancements

- Automatic AI provider failover.
- Advanced career recommendation models.
- Improved database scalability.
- Real-time job market integration.
- Enhanced analytics and reporting.
- Improved AI response performance.