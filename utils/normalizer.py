import re

def normalize_marks(marks_str):
    if isinstance(marks_str, (int, float)):
        return float(marks_str)
    marks_str = str(marks_str).strip()
    percent_match = re.search(r'\((\d+\.?\d*)%\)', marks_str)
    if percent_match:
        return float(percent_match.group(1))
    fraction_match = re.search(r'(\d+)\s*/\s*(\d+)', marks_str)
    if fraction_match:
        score = float(fraction_match.group(1))
        total = float(fraction_match.group(2))
        return (score / total) * 100 if total > 0 else 0.0
    abs_match = re.search(r'([+-]?\d+)\s*([+-]\d+)', marks_str)
    if abs_match:
        pos = float(abs_match.group(1))
        neg = float(abs_match.group(2))
        return pos + neg
    try:
        return float(marks_str)
    except ValueError:
        return 0.0

def calculate_time_efficiency(time_taken, total_questions):
    if total_questions == 0:
        return 0
    return (time_taken * 60) / total_questions
