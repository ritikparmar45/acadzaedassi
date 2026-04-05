from utils.normalizer import normalize_marks

class LeaderboardService:
    def __init__(self, data_loader, analyzer_service):
        self.data_loader = data_loader
        self.analyzer_service = analyzer_service

    def get_leaderboard(self):
        rankings = []
        for s in self.data_loader.student_performance:
            analysis = self.analyzer_service.analyze_student(s['student_id'])
            if not analysis: continue
            accuracy = analysis['overall_accuracy']
            consistency = min(len(s['sessions']) * 10, 100)
            avg_speed_sec = analysis['avg_time_per_question'] * 60
            speed_score = max(0, 100 - (avg_speed_sec / 3))
            total_score = (accuracy * 0.5) + (consistency * 0.3) + (speed_score * 0.2)
            rankings.append({
                'student_id': s['student_id'],
                'name': s['name'],
                'score': round(total_score, 2),
                'accuracy': accuracy,
                'speed': analysis['avg_time_per_question'],
                'strength': analysis['strengths'][0] if analysis['strengths'] else 'None',
                'weakness': analysis['weaknesses'][0] if analysis['weaknesses'] else 'None',
                'focus_area': analysis['weaknesses'][0] if analysis['weaknesses'] else list(analysis['chapter_breakdown'].keys())
            })
        rankings.sort(key=lambda x: x['score'], reverse=True)
        for i, r in enumerate(rankings): r['rank'] = i + 1
        return rankings
