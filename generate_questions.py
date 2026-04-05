import json
import random

subjects = ['Physics', 'Chemistry', 'Biology', 'Math']
chapters = {
    'Physics': ['Mechanics', 'Heat', 'Optics', 'Modern Physics', 'Electrostatics'],
    'Chemistry': ['Organic', 'Inorganic', 'Physical', 'Thermodynamics', 'Equilibrium'],
    'Biology': ['Botany', 'Zoology', 'Genetics', 'Ecology', 'Human Physiology'],
    'Math': ['Calculus', 'Algebra', 'Trigonometry', 'Coordinate Geometry', 'Vectors']
}

questions = []
for i in range(1, 201):
    subject = random.choice(subjects)
    chapter = random.choice(chapters[subject])
    
    # Randomly use different ID formats
    if i % 5 == 0:
        question_id = {"$oid": f"65b2f{i:03d}abc123456789"}
    else:
        question_id = f"Q{i:03d}"
    
    # Add some duplicates
    if i == 50:
        question_id = "Q049"
        
    difficulty = random.choice(['Easy', 'Medium', 'Hard', None])
    
    q = {
        "_id": question_id,
        "question_text": f"<p>Solve this <b>{subject}</b> problem from <i>{chapter}</i> chapter. Question number {i}.</p>",
        "answer": f"Option {random.choice(['A', 'B', 'C', 'D'])}",
        "subject": subject,
        "chapter": chapter,
        "difficulty": difficulty,
        "topic": f"Topic_{i % 10}"
    }
    questions.append(q)

with open('question_bank.json', 'w') as f:
    json.dump(questions, f, indent=2)
print("Generated 200 questions in question_bank.json")
