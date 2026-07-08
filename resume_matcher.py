import PyPDF2

# Skills list
skills_list = [
    "python", "java", "c", "c++", "javascript",
    "html", "css", "react", "node", "sql",
    "machine learning", "data science", "flask",
    "django", "git", "github"
]

# Read resume
file = open("resume.pdf", "rb")
reader = PyPDF2.PdfReader(file)

text = ""
for page in reader.pages:
    text += page.extract_text()

text = text.lower()

# Skills found in resume
resume_skills = []

for skill in skills_list:
    if skill in text:
        resume_skills.append(skill)

print("Skills in Resume:", resume_skills)

# Example job description skills
job_skills = ["python", "react", "sql", "git"]

# Calculate match
match_count = 0
missing_skills = []

for skill in job_skills:
    if skill in resume_skills:
        match_count += 1
    else:
        missing_skills.append(skill)

match_score = (match_count / len(job_skills)) * 100

print("\nMatch Score:", match_score, "%")

print("\nMissing Skills:")
for skill in missing_skills:
    print("-", skill)