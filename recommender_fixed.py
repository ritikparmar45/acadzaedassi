import json

def clean_id(qid):
    """Fixed: helper to handle mixed ID formats"""
    if isinstance(qid, dict) and "$oid" in qid:
        return qid["$oid"]
    return str(qid)

def get_recommendations(student_data, question_bank):
    recommendations = []
    
    for student in student_data:
        # FIX: Check if sessions exist to avoid IndexError
        if not student.get('sessions'):
            continue
            
        last_session = student['sessions'][-1]
        
        # Logic: If accuracy is high, give a hard test
        if last_session['accuracy'] > 0.8:
            topic = last_session['chapter']
            # FIX: Use clean_id to ensure we get a string representation
            filtered_questions = [clean_id(q['_id']) for q in question_bank if q['chapter'] == topic]
            
            recommendations.append({
                "student_id": student['student_id'],
                "task": "practiceTest",
                "questions": filtered_questions[:5],
                "reason": "High accuracy detected, moving to test mode."
            })
            
        # FIX: Logical error - Changed < 30 to > 40 to target slow solvers
        elif last_session['time_taken'] > 40:
            recommendations.append({
                "student_id": student['student_id'],
                "task": "speedRace",
                "message": "You are taking a bit long per session. Let's build some speed!"
            })
            
    return recommendations

if __name__ == "__main__":
    # Explanation:
    # 1. WHAT WAS WRONG: Question IDs were mixed (some strings, some $oid objects). Logic for speedRace was inverted (recommending to fast students). No check for empty session history.
    # 2. WHY IT HAPPENED: Lack of data normalization and misunderstanding of the DOST 'speedRace' objective.
    # 3. HOW IT WAS FIXED: Added clean_id utility, changed threshold logic to target slow solvers, and added bounds checking for the sessions list.

    with open('student_performance.json', 'r') as f:
        students = json.load(f)
    with open('question_bank.json', 'r') as f:
        questions = json.load(f)
        
    results = get_recommendations(students, questions)
    print("FIXED RECOMMENDATIONS OUTPUT:")
    print(json.dumps(results, indent=2))
