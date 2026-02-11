import re

def check_keywords(resume_text, keywords):
    missing = []
    for word in keywords:
        if not re.search(rf"\b{word}\b", resume_text, re.IGNORECASE):
            missing.append(word)
    return missing

resume = input("Paste your resume text:\n")

job_keywords = ["Python", "SQL", "Docker", "AWS", "Git"]

missing_keywords = check_keywords(resume, job_keywords)

if missing_keywords:
    print("\nMissing Keywords:")
    for word in missing_keywords:
        print("-", word)
else:
    print("\nYour resume matches all keywords!")
