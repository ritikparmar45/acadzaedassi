import re

def clean_id(qid):
    if isinstance(qid, dict) and '$oid' in qid:
        return qid['$oid']
    return str(qid)

def clean_html(text):
    clean = re.compile('<.*?>')
    return re.sub(clean, '', text).strip()

def normalize_difficulty(difficulty):
    if difficulty is None or difficulty == '':
        return 'Medium'
    return difficulty
