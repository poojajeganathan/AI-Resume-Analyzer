from flask import Flask, render_template, request
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["resume"]

    if file:
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        text = ""

        with open(filepath, "rb") as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text.lower()

        skills = []

        if "python" in text:
            skills.append("Python")
        if "java" in text:
            skills.append("Java")
        if "html" in text:
            skills.append("HTML")
        if "css" in text:
            skills.append("CSS")
        if "sql" in text:
            skills.append("SQL")
        if "javascript" in text:
            skills.append("JavaScript")

        score = min(len(skills) * 2, 10)

        result = f"""
Skills Found: {', '.join(skills)}

Suggestions:
Add projects, internships, certifications.

Suitable Roles:
Software Developer / Web Developer

Resume Score: {score}/10
"""

        return render_template("result.html", skills=", ".join(skills), score=score)

    return "No file uploaded"


if __name__ == "__main__":
    app.run(debug=True)