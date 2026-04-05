import json

def get_recommendations(student_data, question_bank):
    """
    BUGGY RECOMENDER LOGIC
    1. Fails to normalize question IDs (mixed formats)
    2. Incorrectly suggests speedRace for fast solvers
    3. Missing error handling for empty sessions
    """
    recommendations = []
    
    for student in student_data:
        # BUG: Doesn't check if sessions exist
        last_session = student['sessions'][-1]
        
        # Logic: If accuracy is high, give a hard test
        if last_session['accuracy'] > 0.8:
            topic = last_session['chapter']
            # BUG: Comparing string ID with dict ID will fail
            # Filtering questions by topic
            filtered_questions = [q['_id'] for q in question_bank if q['chapter'] == topic]
            
            recommendations.append({
                "student_id": student['student_id'],
                "task": "practiceTest",
                "questions": filtered_questions[:5]
            })
            
        # BUG: Logical error - If time_taken is LOW, it recommends speedRace? 
        # It should recommend speedRace if time_taken is HIGH (slow solver).
        elif last_session['time_taken'] < 30:
            recommendations.append({
                "student_id": student['student_id'],
                "task": "speedRace",
                "message": "You are already fast, let's do a speed race!"
            })
            
    return recommendations

if __name__ == "__main__":
    with open('student_performance.json', 'r') as f:
        students = json.load(f)
    with open('question_bank.json', 'r') as f:
        questions = json.load(f)
        
    results = get_recommendations(students, questions)
    print(json.dumps(results, indent=2))
