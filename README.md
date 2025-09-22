Spikra Lead AI Dashboard

AI-Powered Lead Prioritization for SMEs

This project is a prototype AI dashboard that helps SMEs prioritize leads in their CRM using a simple AI scoring system. 
The backend is powered by FastAPI, and the frontend is a React application served as static files.

Project Structure
spikra-api/
├── frontend_build/      # React production build
├── main.py              # FastAPI backend
├── requirements.txt     # Python dependencies
└── venv/                # Python virtual environment (optional)

Features

Fetch and display lead data from the FastAPI backend.

Interactive dashboard with:

Lead score distribution chart.

Animated progress bars for lead scores.

AI suggestions for each lead.

KPI summary cards (Total Leads, Average Score, High Priority Leads, Conversion Estimate).

AI tips and insights sidebar.

Fully responsive UI using Tailwind CSS and animated components via Framer Motion.

Simple deployment as a single service (FastAPI serves React frontend).

Technologies Used

Backend: FastAPI, Uvicorn, Python

Frontend: React, Tailwind CSS, Recharts, Framer Motion, React Icons

Deployment: Render.com / Any cloud service

Installation / Local Setup

Clone the repository

git clone https://github.com/Nethajikumar/spikra-ai-dashboard.git
cd spikra-api


Create a virtual environment (optional but recommended)

python3 -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows


Install backend dependencies

pip install -r requirements.txt


Build React frontend (if you need to update)

cd ../spikra-dashboard
npm install
npm run build
# Copy build to backend
cp -r build ../spikra-api/frontend_build
cd ../spikra-api


Run FastAPI backend locally

uvicorn main:app --reload --port 8000


Open your browser at http://localhost:8000 to view the dashboard.

API endpoint for leads: http://localhost:8000/leads

Deployment Instructions

Recommended cloud deployment: Render.com

Steps:

Push your repository to GitHub.

Create a Web Service on Render.

Set Build Command: pip install -r requirements.txt

Set Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT

Ensure frontend_build is included in your repo.

Access your live dashboard via the Render-provided URL.

Environment Variables

Currently, the project does not require any secret keys.

Future enhancement: Add API keys or credentials for real Zoho/OpenAI integration.

How It Works

React frontend fetches lead data via /leads endpoint.

FastAPI backend provides lead data and serves static React files.

Dashboard visualizes leads:

Score bars: Shows individual lead scores.

Charts: Shows score distribution.

KPI cards: Summarize total leads, average score, and high priority leads.

AI suggestions: Display actions per lead.

All content is fully responsive and animated.

Future Enhancements

Connect to real Zoho CRM sandbox API.

AI scoring powered by OpenAI GPT or similar models.

User authentication and multi-user dashboards.

Export reports as CSV/PDF.

Dark/light mode toggle for professional look.

Author

Nethaji K. – MSc Computer Science | Frontend Developer

GitHub: https://github.com/Nethajikumar
