from fastapi import FastAPI, HTTPException
from data_loader import DataLoader
from services.analyzer_service import AnalyzerService
from services.recommender_service import RecommenderService
from services.leaderboard_service import LeaderboardService
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="EdTech DOST Recommender API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
data_loader = DataLoader()
data_loader.load_all()
analyzer_service = AnalyzerService(data_loader)
recommender_service = RecommenderService(data_loader, analyzer_service)
leaderboard_service = LeaderboardService(data_loader, analyzer_service)

@app.get("/")
async def root(): return {"message": "Welcome to the EdTech Recommender API"}

@app.post("/analyze/{student_id}")
async def analyze_student(student_id: str):
    analysis = analyzer_service.analyze_student(student_id)
    if not analysis: raise HTTPException(status_code=404, detail="Student not found")
    return analysis

@app.post("/recommend/{student_id}")
async def get_recommendations(student_id: str):
    recommendations = recommender_service.get_recommendations(student_id)
    if recommendations is None: raise HTTPException(status_code=404, detail="Student not found")
    return {"student_id": student_id, "recommendations": recommendations}

@app.get("/question/{question_id}")
async def get_question(question_id: str):
    question = data_loader.get_question(question_id)
    if not question: raise HTTPException(status_code=404, detail="Question not found")
    return question

@app.get("/leaderboard")
async def get_leaderboard():
    return leaderboard_service.get_leaderboard()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
