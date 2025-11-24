Interview Practice Partner – Eightfold.ai Internship Assignment

This project is a conversational AI Interview Practice Partner designed for the Eightfold.ai Internship Assignment (reference file: /mnt/data/AI Agent Building Assignment - Eightfold.pdf).
It helps users prepare for job interviews by running mock interview sessions, asking realistic follow-up questions, and generating structured feedback.

Built with Python + Streamlit, this agent prioritizes conversation quality, agentic behavior, and intelligent response-generation.

🚀 Features
✅ 1. Mock Interview Sessions

Choose between roles:

Software Engineer

ML Intern

Sales Representative

Interview begins with structured questions for each role.

✅ 2. Agentic Behavior

Provides hints & follow-up questions.

Detects vague answers and encourages clarity.

Handles:

Confused user

Efficient user

Chatty user

Off-topic answers

✅ 3. Feedback Engine

Each answer receives:

Clarity Score (1–5)

Suggestions for improvement

STAR structure advice (for behavioral questions)

Technical completeness feedback

Optional: AI-enhanced feedback using OpenAI GPT models

✅ 4. Final Interview Report

At the end, the agent generates a structured:

Summary

Average clarity score

Per-question feedback
Perfect for self-assessment.

⚙️ Tech Stack

Python

Streamlit (UI)

NLTK (Language heuristics)

OpenAI API (optional) — for improved feedback

Project structure:

interview-agent-eightfold/
│── streamlit_app.py
│── interview_engine.py
│── feedback_engine.py
│── utils.py
│── roles/
│     ├── software_engineer.json
│     ├── ml_intern.json
│     └── sales.json
│── requirements.txt
│── README.md

🛠️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/<your-username>/interview-agent-eightfold.git
cd interview-agent-eightfold


(If you uploaded manually via GitHub, skip this step.)

2️⃣ Create a virtual environment
Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ (Optional) Add OpenAI API Key

Create a .env file:

OPENAI_API_KEY=sk-xxxx


This enables enhanced feedback from OpenAI models.

If you don’t add a key, the app will still work using its built-in feedback engine.

5️⃣ Run the Streamlit app
streamlit run streamlit_app.py


The app will open in your browser automatically.

🧠 Project Architecture
1. interview_engine.py

Loads role profile JSONs

Handles question flow

Stores interview history

Provides next question based on difficulty & remaining questions

2. feedback_engine.py

Scores answer clarity

Suggests improvements

Adds STAR advice

Aggregates final performance report

3. streamlit_app.py

Main UI with:

Role selection

Question display

Answer input

Feedback section

Final report generator

4. roles/

Contains domain-specific questions with:

ID

Type

Difficulty

Follow-ups

Each JSON file defines a structured interview flow.

🧪 Scenarios Covered (as required in assignment)
✔️ The Confused User

Agent clarifies questions and suggests how to answer.

✔️ The Efficient User

Short answers trigger follow-up prompts.

✔️ The Chatty User

Agent summarizes, then steers conversation back.

✔️ Edge Case Users

Blank answers
Off-topic responses
Nonsense strings
Repeated answers

The agent remains stable and helpful.

📹 Demo Instructions (for the video)

Your 10-min demo should show:

1. Opening the app

Explain the role selector and interview flow.

2. Running a real mock interview

Choose “Software Engineer” → answer 2–3 questions.

3. Show follow-up prompts

Demonstrate agentic behavior.

4. Submit bad answers

Show how feedback guides improvement.

5. End the interview

Display final report and highlight average clarity score.

6. Quick architecture walkthrough

Show project structure on screen.

No slides allowed → show real product only.

🌐 Optional Deployment (Highly Recommended)

Deploy using Streamlit Cloud:

Go to https://share.streamlit.io

Connect your GitHub repo

Select:

streamlit_app.py


Add secrets if using OpenAI API

Deploy → Get a shareable link

Put this link in your assignment submission.

📘 Assignment Source

The assignment is based on:
AI Agent Building Assignment – Eightfold.ai
Uploaded file path:
/mnt/data/AI Agent Building Assignment - Eightfold.pdf

📄 License

This project is for educational / evaluation purposes only as part of the Eightfold.ai internship process.
