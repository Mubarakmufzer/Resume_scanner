import os
import uuid
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename
from resume_parser import extract_text
from scorer import score_resume, extract_skills, get_missing_skills, get_score_label

app = Flask(__name__)
app.secret_key = os.urandom(24)

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# In-memory results store (keyed by session id)
results_store = {}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    job_desc = request.form.get("job_description", "").strip()
    files = request.files.getlist("resumes")

    if not job_desc:
        flash("Please enter a job description.", "error")
        return redirect(url_for("index"))

    if not files or all(f.filename == "" for f in files):
        flash("Please upload at least one resume.", "error")
        return redirect(url_for("index"))

    jd_skills = extract_skills(job_desc)
    candidates = []

    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            resume_text = extract_text(file)

            if not resume_text.strip():
                continue

            score = score_resume(resume_text, job_desc)
            resume_skills = extract_skills(resume_text)
            missing = get_missing_skills(resume_skills, jd_skills)
            label, label_class = get_score_label(score)

            candidates.append({
                "name": os.path.splitext(filename)[0].replace("_", " ").replace("-", " ").title(),
                "filename": filename,
                "score": score,
                "label": label,
                "label_class": label_class,
                "matched_skills": resume_skills,
                "missing_skills": missing,
                "preview": resume_text[:300].strip() + "..." if len(resume_text) > 300 else resume_text.strip(),
            })

    if not candidates:
        flash("No valid resumes could be parsed. Please upload PDF, DOCX, or TXT files.", "error")
        return redirect(url_for("index"))

    # Sort by score descending
    candidates.sort(key=lambda x: x["score"], reverse=True)

    # Store results
    session_id = str(uuid.uuid4())
    results_store[session_id] = {
        "candidates": candidates,
        "job_desc": job_desc,
        "jd_skills": jd_skills,
    }
    session["result_id"] = session_id

    return redirect(url_for("results"))


@app.route("/results")
def results():
    result_id = session.get("result_id")
    if not result_id or result_id not in results_store:
        flash("No results found. Please upload resumes first.", "error")
        return redirect(url_for("index"))

    data = results_store[result_id]
    return render_template(
        "results.html",
        candidates=data["candidates"],
        job_desc=data["job_desc"],
        jd_skills=data["jd_skills"],
    )


@app.route("/clear", methods=["POST"])
def clear():
    result_id = session.pop("result_id", None)
    if result_id and result_id in results_store:
        del results_store[result_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
