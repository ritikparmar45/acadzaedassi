# EdTech Recommender System (Backend + React Dashboard)

## 🧠 Project Overview
This is a production-level intelligent recommender system for an EdTech platform (JEE/NEET prep). It analyzes student performance data and recommends the next best study steps (DOSTs - Dynamic Optimized Study Tasks).

### Key Features:
- **Modular Backend**: Built with FastAPI, following clean architecture principles.
- **Data Normalization**: Handles messy performance data (mixed marks formats, HTML tags, duplicate IDs).
- **Intelligent Engine**: Rule-based recommendation logic based on accuracy, speed, and consistency.
- **Premium Dashboard**: A modern React.js frontend with glassmorphism UI for visualizing student analytics and study plans.
- **Live Leaderboard**: Real-time ranking of students based on a weighted performance score.

---

## 🛠️ Technology Stack
- **Backend**: Python, FastAPI, Uvicorn, Pydantic.
- **Frontend**: React.js, Vite, Vanilla CSS (Modern Design).
- **Data**: Pandas / Pure Python for processing.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- Node.js 18+ & npm

### 2. Backend Setup
```powershell
# Navigate to root
pip install -r requirements.txt
python main.py
```
Server runs at: `http://localhost:8000`

### 3. Frontend Setup
```powershell
# In a new terminal
cd frontend
npm install
npm run dev
```
Dashboard runs at: `http://localhost:5173`

---

## 📊 API Endpoints
- `POST /analyze/{student_id}`: Returns deep performance metrics and behavioral insights.
- `POST /recommend/{student_id}`: Returns a multi-step personalized Study Path (DOST).
- `GET /leaderboard`: Returns the global ranking of all students.
- `GET /question/{question_id}`: Fetches normalized question data.

---

## 📈 Recommendation Logic (DOST)
The system analyzes three main vectors:
1. **Accuracy**: If < 60%, remediation tasks (Concept/Practice) are prioritized.
2. **Speed**: If > 2.0 mins/question, "Speed Race" tasks are assigned.
3. **Behavior**: Detects "High Negative Marking" to trigger "Picking Power" training.

---

## 🛠️ Internal Debugging
The project includes a `recommender_fixed.py` which demonstrates the fixes for:
- Incorrect logic for speed-based recommendations.
- Failure to handle mixed ID formats (`$oid`).
- Missing list-bounds checking for new students.
