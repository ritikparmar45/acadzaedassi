import random

class RecommenderService:
    def __init__(self, data_loader, analyzer_service):
        self.data_loader = data_loader
        self.analyzer_service = analyzer_service

    def get_recommendations(self, student_id):
        analysis = self.analyzer_service.analyze_student(student_id)
        if not analysis: return None
        student = self.data_loader.get_student(student_id)
        sessions = student.get('sessions', [])
        if not sessions: return []
        last_session = sessions[-1]
        recommendations = []
        if last_session['accuracy'] < 0.6:
            recommendations.append(self._create_step(1, 'concept', last_session['subject'], last_session['chapter'], 'Low accuracy detect in last session.', 'Strengthen basics first.'))
            recommendations.append(self._create_step(2, 'practiceAssignment', last_session['subject'], last_session['chapter'], 'Reinforce concepts.', 'Practice makes perfect.'))
        elif analysis['avg_time_per_question'] > 2.0:
            recommendations.append(self._create_step(1, 'speedRace', last_session['subject'], last_session['chapter'], 'High average solving time.', 'Pick up the pace.'))
        if 'High negative marking' in analysis['insights']:
            recommendations.append(self._create_step(len(recommendations)+1, 'pickingPower', last_session['subject'], last_session['chapter'], 'Avoid risky attempts.', 'Accuracy over quantity.'))
        if last_session['accuracy'] > 0.8:
            recommendations.append(self._create_step(len(recommendations)+1, 'practiceTest', last_session['subject'], last_session['chapter'], 'Excellent performance.', 'Ready for a real challenge?'))
        if not recommendations:
            recommendations.append(self._create_step(1, 'revision', last_session['subject'], last_session['chapter'], 'Keep concepts fresh.', 'Quick brush-up.'))
        return recommendations

    def _create_step(self, step_num, dost_type, subject, chapter, reason, msg):
        config = self.data_loader.dost_config.get(dost_type, {})
        all_q_ids = [q['id'] for q in self.data_loader.question_bank if q['subject'] == subject and q['chapter'] == chapter]
        if len(all_q_ids) < 5: all_q_ids = [q['id'] for q in self.data_loader.question_bank if q['subject'] == subject]
        selected_qs = random.sample(all_q_ids, min(len(all_q_ids), 8)) if all_q_ids else []
        return { 'step_number': step_num, 'dost_type': dost_type, 'target_subject': subject, 'target_chapter': chapter, 'parameters': config, 'question_ids': selected_qs, 'reasoning': reason, 'message': msg }
