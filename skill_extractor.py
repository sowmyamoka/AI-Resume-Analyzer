import PyPDF2
import spacy

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# List of common skills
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

# Convert text to lowercase
text = text.lower()

# Detect skills
found_skills = []

for skill in skills_list:
    if skill in text:
        found_skills.append(skill)

# Print skills
print("Skills found in resume:\n")
for skill in found_skills:
    print("-", skill)