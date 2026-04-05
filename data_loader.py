import json
import os
from utils.cleaner import clean_id, clean_html, normalize_difficulty
from utils.normalizer import normalize_marks

class DataLoader:
    def __init__(self, data_dir=''):
        self.data_dir = data_dir
        self.question_bank = []
        self.student_performance = []
        self.dost_config = {}

    def load_all(self):
        self.load_questions()
        self.load_students()
        self.load_config()

    def load_questions(self):
        path = os.path.join(self.data_dir, 'question_bank.json')
        with open(path, 'r') as f:
            raw_questions = json.load(f)
        unique_ids = set()
        for q in raw_questions:
            qid = clean_id(q['_id'])
            if qid in unique_ids: continue
            unique_ids.add(qid)
            self.question_bank.append({
                'id': qid,
                'question_text': clean_html(q['question_text']),
                'answer': q['answer'],
                'subject': q['subject'],
                'chapter': q['chapter'],
                'difficulty': normalize_difficulty(q['difficulty']),
                'topic': q['topic']
            })

    def load_students(self):
        path = os.path.join(self.data_dir, 'student_performance.json')
        with open(path, 'r') as f:
            self.student_performance = json.load(f)

    def load_config(self):
        path = os.path.join(self.data_dir, 'dost_config.json')
        with open(path, 'r') as f:
            self.dost_config = json.load(f)

    def get_student(self, student_id):
        return next((s for s in self.student_performance if s['student_id'] == student_id), None)

    def get_question(self, question_id):
        return next((q for q in self.question_bank if q['id'] == question_id), None)
