from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

ROLE_SKILLS = {
    "software": ["python", "java", "sql", "git", "html", "css"],
    "data": ["python", "pandas", "numpy", "excel", "sql"],
    "embedded": ["c", "arduino", "iot", "microcontroller", "sensors"]
}

def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        role = request.form["role"]
        file = request.files["resume"]

        text = extract_text(file)

        skills = ROLE_SKILLS[role]
        found = [s for s in skills if s in text]
        missing = [s for s in skills if s not in found]

        score = int((len(found) / len(skills)) * 100)

        return render_template(
            "result.html",
            role=role,
            score=score,
            found=found,
            missing=missing
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)


