import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Comprehensive skills database
SKILLS_DB = [
    # Programming Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "rust",
    "ruby", "php", "swift", "kotlin", "scala", "r", "matlab", "perl",
    # Web Frameworks
    "django", "flask", "fastapi", "react", "angular", "vue", "next.js",
    "node.js", "express", "spring", "laravel", "rails",
    # Data & ML
    "machine learning", "deep learning", "tensorflow", "pytorch", "keras",
    "scikit-learn", "pandas", "numpy", "data analysis", "data science",
    "natural language processing", "nlp", "computer vision", "neural networks",
    "llm", "generative ai", "transformers", "bert", "gpt",
    # Cloud & DevOps
    "aws", "azure", "gcp", "google cloud", "docker", "kubernetes", "terraform",
    "ansible", "jenkins", "ci/cd", "devops", "linux", "git", "github",
    # Databases
    "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
    "dynamodb", "cassandra", "oracle", "sqlite",
    # Other Tech
    "rest api", "graphql", "microservices", "agile", "scrum", "jira",
    "html", "css", "sass", "tailwind", "bootstrap",
    "excel", "power bi", "tableau", "spark", "hadoop", "kafka",
    # Soft Skills
    "leadership", "communication", "teamwork", "problem solving",
    "project management", "time management", "critical thinking",
]


def _clean_text(text):
    """Lowercase and strip punctuation from text."""
    text = text.lower()
    text = re.sub(r"[^\w\s\+\#\.]", " ", text)
    return text


def score_resume(resume_text, job_desc):
    """
    Score a resume against a job description using TF-IDF cosine similarity.
    Returns a score between 0 and 100.
    """
    if not resume_text.strip() or not job_desc.strip():
        return 0.0

    cleaned_resume = _clean_text(resume_text)
    cleaned_jd = _clean_text(job_desc)

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=5000
        )
        tfidf_matrix = vectorizer.fit_transform([cleaned_resume, cleaned_jd])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return round(float(similarity) * 100, 1)
    except Exception:
        return 0.0


def extract_skills(text):
    """Extract known skills found in the given text."""
    text_lower = _clean_text(text)
    found = []
    for skill in SKILLS_DB:
        # Use word-boundary style matching for multi-word skills
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text_lower):
            found.append(skill.title())
    return sorted(set(found))


def get_missing_skills(resume_skills, jd_skills):
    """Return skills required by JD but missing from resume."""
    resume_lower = {s.lower() for s in resume_skills}
    return [s for s in jd_skills if s.lower() not in resume_lower]


def get_score_label(score):
    """Return a human-readable label + color class for a score."""
    if score >= 75:
        return "Excellent Match", "excellent"
    elif score >= 55:
        return "Good Match", "good"
    elif score >= 35:
        return "Fair Match", "fair"
    else:
        return "Low Match", "low"
