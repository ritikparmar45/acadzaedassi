import json
import os
from data_loader import DataLoader
from services.analyzer_service import AnalyzerService
from services.recommender_service import RecommenderService
from services.leaderboard_service import LeaderboardService

def generate_samples():
    if not os.path.exists('sample_outputs'):
        os.makedirs('sample_outputs')
    loader = DataLoader()
    loader.load_all()
    analyzer = AnalyzerService(loader)
    recommender = RecommenderService(loader, analyzer)
    leaderboard = LeaderboardService(loader, analyzer)
    all_analysis = []
    all_recommendations = []
    for s in loader.student_performance:
        sid = s['student_id']
        analysis = analyzer.analyze_student(sid)
        recs = recommender.get_recommendations(sid)
        all_analysis.append(analysis)
        all_recommendations.append({'student_id': sid, 'recommendations': recs})
    with open('sample_outputs/analyze_results.json', 'w') as f:
        json.dump(all_analysis, f, indent=2)
    with open('sample_outputs/recommend_results.json', 'w') as f:
        json.dump(all_recommendations, f, indent=2)
    with open('sample_outputs/leaderboard.json', 'w') as f:
        json.dump(leaderboard.get_leaderboard(), f, indent=2)
    print('Sample outputs generated in sample_outputs/ folder.')

if __name__ == '__main__':
    generate_samples()
