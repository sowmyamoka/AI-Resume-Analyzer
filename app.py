from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

skills_list = [
    "python","java","c","c++","javascript",
    "html","css","react","node","sql",
    "machine learning","data science",
    "flask","django","git","github"
]

@app.route("/", methods=["GET","POST"])
def home():

    found_skills = []
    match_score = 0
    missing_skills = []

    if request.method == "POST":

        file = request.files["resume"]
        job_desc = request.form["jobdesc"].lower()

        reader = PyPDF2.PdfReader(file)

        text = ""
        for page in reader.pages:
            text += page.extract_text()

        text = text.lower()

        for skill in skills_list:
            if skill in text:
                found_skills.append(skill)

        job_skills = []
        for skill in skills_list:
            if skill in job_desc:
                job_skills.append(skill)

        match_count = 0

        for skill in job_skills:
            if skill in found_skills:
                match_count += 1
            else:
                missing_skills.append(skill)

        if len(job_skills) > 0:
            match_score = (match_count / len(job_skills)) * 100

    return render_template(
        "index.html",
        skills=found_skills,
        score=match_score,
        missing=missing_skills
    )

if __name__ == "__main__":
    app.run(debug=True)