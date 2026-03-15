AI Resume Matcher 

AI Resume Matcher is an AI-powered tool that compares a user's resume with a job description and provides a match score, missing skills, strengths, and improvement suggestions.

This project demonstrates how AI can help job seekers optimize their resumes before applying for jobs.

Features

* Upload resume (PDF)
* Paste job description
* AI analysis of resume vs job description
* Match score calculation
* Missing skills detection
* Resume improvement suggestions

How It Works

1. User uploads a resume.
2. The backend extracts text from the resume.
3. The system sends the resume and job description to an AI model.
4. AI analyzes the content and returns structured feedback.

Example output:

Match Score: 76%

Missing Skills
- Docker
- AWS

Strengths
- Python
- REST APIs
- SQL

Suggestions
- Add measurable achievements
- Include cloud technologies

Tech Stack

Backend

* Python
* FastAPI
* PyMuPDF (PDF parsing)
* OpenAI API

Frontend

* Next.js
* React

Deployment

* Vercel (Frontend)
* Render (Backend)

Project Structure

ai-resume-matcher
│
├── backend
│   ├── main.py
│   ├── ai_service.py
│   ├── resume_parser.py
│
├── frontend
│   ├── pages
│   ├── components
│
└── README.md

Setup Backend
cd backend
pip install -r requirements.txt

Run the server:
uvicorn main:app --reload
Backend will run at:
http://127.0.0.1:8000

Setup Frontend
cd frontend
npm install
npm run dev

Frontend will run at:
http://localhost:3000
Environment Variables

Create a `.env` file in the backend directory.

OPENAI_API_KEY= sk-...0uIA
Testing the API
Open:
http://127.0.0.1:8000/docs
Use the Swagger UI to test the `/analyze` endpoint.

Future Improvements

* ATS keyword scoring system
* Resume rewriting suggestions
* Job recommendations
* User authentication
* Resume history dashboard
* LinkedIn profile analysis

Use Cases

* Job seekers improving resumes
* Students preparing for job applications
* Career coaching platforms

Author
Bhranti Patel - Data Analyst


