import os

def clean_file(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    
    fixed_lines = []
    for line in lines:
        # Remove literal " and ' and the  string
        fixed = line.replace('\\"', '"').replace("\\'", "'").replace('', '')
        # Only keep if not just whitespace (optional, but good for  catch)
        if fixed.strip() or not line.strip():
            fixed_lines.append(fixed)

    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(fixed_lines)
    print(f"Cleaned {path}")

for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.py'):
            clean_file(os.path.join(root, file))
