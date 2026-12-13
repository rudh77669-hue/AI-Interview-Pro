# AI Interview Pro 🎯

**An AI-Powered Resume Analysis and Mock Interview Platform**

AI Interview Pro is an intelligent interview preparation platform designed to help candidates prepare for job opportunities through AI-powered resume evaluation, personalized interview questions, and mock interview sessions.

The platform provides separate interfaces for administrators, students, and application submissions, making the interview preparation and candidate management process more organized and efficient.

## 🚀 Key Features

### 1. Admin Panel
- Dedicated admin dashboard.
- Manage and review candidate information.
- Access application-related information.
- Organized administrative interface.

### 2. Student Portal
- Student dashboard and login interface.
- Candidate interview management.
- Resume-based interview preparation.
- Interview session integration.
- Candidate-specific interview information.

### 3. Application Submission
- Candidate application interface.
- Resume upload and processing.
- Resume evaluation and scoring.
- Resume-based candidate assessment.

### 4. AI Interview System
- AI-generated interview questions.
- Resume-based interview preparation.
- Interview planning and session management.
- Voice-based interview functionality.
- Interview feedback and report generation.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| AI Integration | Mistral AI |
| Language Models | Hugging Face integrations |
| API Integration | REST APIs |
| Data Processing | Python |

*The exact technologies and integrations may vary between individual modules.*

## 📂 Project Structure

```text
AI-Interview-Pro/
│
├── admin/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── Application_submission/
│   ├── app.py
│   ├── Resume_Score.py
│   ├── .env.example
│   ├── static/
│   └── templates/
│
├── student_portal/
│   ├── app.py
│   ├── interview_launcher.py
│   ├── n8n_client.py
│   ├── .env.example
│   ├── static/
│   ├── templates/
│   │
│   └── interview/
│       ├── .env.example
│       ├── beg_end.py
│       ├── interview_engine.py
│       ├── interview_planner.py
│       ├── interview_report.py
│       ├── interview_session.py
│       ├── resume_reader.py
│       └── voice_interview.py
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/rudh77669-hue/AI-Interview-Pro.git
```

### Step 2: Navigate to the Project

```bash
cd AI-Interview-Pro
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

Install the Python packages required by the individual modules.

```bash
pip install flask python-dotenv
```

Additional packages may be required depending on the imports in each module.

### Step 5: Configure Environment Variables

Create your local `.env` files using the provided `.env.example` templates.

Example:

```env
MISTRAL_AI=your_mistral_api_key
HF_TOKEN=your_huggingface_api_key
```

Add any other required API credentials according to the respective module's configuration.

**Important:** Never upload actual API keys, passwords, or private credentials to GitHub.

### Step 6: Run the Application

For the Application Submission module:

```bash
cd Application_submission
python app.py
```

For the Student Portal:

```bash
cd student_portal
python app.py
```

Run each module separately in its appropriate terminal. Check the application configuration for its local URL and required services.

## 🔐 Security and Privacy

- API credentials are stored in local `.env` files.
- `.env.example` files provide configuration templates.
- Candidate resumes and private information should not be committed to the repository.
- Never expose personal candidate information or API credentials publicly.

## 🎯 Project Objective

The main objective of AI Interview Pro is to simplify interview preparation by combining artificial intelligence, resume analysis, and interactive mock interviews into a single platform.

It aims to help candidates identify their strengths, improve their interview performance, and prepare more effectively for professional opportunities.

## 🔮 Future Enhancements

- Advanced AI-powered resume evaluation.
- More personalized interview recommendations.
- Detailed candidate performance analytics.
- Improved voice-interview experience.
- Additional AI model integrations.

## 👨‍💻 Author

**Anirudh Sharma**

B.Tech Computer Science Engineering (AI & ML)

- GitHub: https://github.com/rudh77669-hue
- LinkedIn: https://linkedin.com/in/anirudh-sharma-466074312

## 📄 License

This project is available for educational and learning purposes. Please contact the author for permission before redistributing or using it commercially.