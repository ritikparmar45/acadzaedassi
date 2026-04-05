from utils.normalizer import normalize_marks, calculate_time_efficiency
from collections import defaultdict

class AnalyzerService:
    def __init__(self, data_loader):
        self.data_loader = data_loader

    def analyze_student(self, student_id):
        student = self.data_loader.get_student(student_id)
        if not student: return None
        sessions = student.get('sessions', [])
        if not sessions: return {'message': 'No history found'}
        subject_breakdown = defaultdict(lambda: {'correct': 0, 'total': 0, 'time': 0})
        chapter_performance = defaultdict(lambda: {'correct': 0, 'total': 0})
        total_score = 0
        total_time = 0
        total_questions = 0
        for s in sessions:
            norm_marks = normalize_marks(s['marks'])
            total_score += norm_marks
            total_time += s['time_taken']
            total_questions += s['total_questions']
            sub = s['subject']
            chap = s['chapter']
            subject_breakdown[sub]['correct'] += s['correct_answers']
            subject_breakdown[sub]['total'] += s['total_questions']
            subject_breakdown[sub]['time'] += s['time_taken']
            chapter_performance[chap]['correct'] += s['correct_answers']
            chapter_performance[chap]['total'] += s['total_questions']
        num_sessions = len(sessions)
        avg_accuracy = sum(s['accuracy'] for s in sessions) / num_sessions
        avg_speed = total_time / total_questions if total_questions > 0 else 0
        insights = []
        if avg_speed > 3: insights.append('Slow solver')
        if avg_accuracy < 0.5: insights.append('Weak conceptual foundation')
        total_incorrect = sum(s['incorrect_answers'] for s in sessions)
        if total_incorrect / total_questions > 0.3: insights.append('High negative marking')
        strengths = [sub for sub, data in subject_breakdown.items() if (data['correct']/data['total']) > 0.75]
        weaknesses = [sub for sub, data in subject_breakdown.items() if (data['correct']/data['total']) < 0.5]
        return {
            'student_id': student_id,
            'overall_accuracy': round(avg_accuracy * 100, 2),
            'avg_time_per_question': round(avg_speed, 2),
            'subject_breakdown': {k: f"{round((v['correct']/v['total'])*100, 2)}%" for k, v in subject_breakdown.items()},
            'chapter_breakdown': {k: f"{round((v['correct']/v['total'])*100, 2)}%" for k, v in chapter_performance.items()},
            'strengths': strengths,
            'weaknesses': weaknesses,
            'insights': insights
        }
