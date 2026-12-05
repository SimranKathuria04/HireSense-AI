from sentence_transformers import SentenceTransformer
import re

# Lightweight, fast local embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

TECH_KEYWORDS = {
    "python", "java", "c++", "sql", "postgresql", "mysql", "fastapi",
    "node.js", "react", "machine learning", "nlp", "llm", "rag", "git", "rest api"
}

def extract_skills(text: str) -> list[str]:
    tokens = set(re.findall(r"[a-zA-Z0-9\+\.#]+", text.lower()))
    return sorted([skill for skill in TECH_KEYWORDS if skill in tokens or skill in text.lower()])

def evaluate_candidate(resume_text: str, job_description: str) -> dict:
    embeddings = model.encode([resume_text, job_description])
    # Built-in cosine similarity from sentence-transformers
    similarity = model.similarity(embeddings[0], embeddings[1]).item()
    match_percentage = round(float(similarity) * 100, 2)

    jd_skills = set(extract_skills(job_description))
    resume_skills = set(extract_skills(resume_text))
    matched_skills = sorted(list(jd_skills.intersection(resume_skills)))
    missing_skills = sorted(list(jd_skills - resume_skills))

    return {
        "semantic_match_score": match_percentage,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendation": "Shortlist" if match_percentage >= 65.0 else "Review Manually"
    }