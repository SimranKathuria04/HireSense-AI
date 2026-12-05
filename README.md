# HireSense AI — Semantic Resume Screening & Candidate Ranking Engine

An AI-powered recruitment backend built with **FastAPI** and **Sentence-Transformers** that parses unstructured PDF resumes, extracts technical competencies, and ranks candidates against Job Descriptions using dense vector embeddings and cosine similarity.

---

## Key Features
- **Unstructured PDF Parsing:** Extracts clean multi-page text streams from candidate resumes using `pypdf`.
- **Semantic Similarity Scoring:** Uses the `all-MiniLM-L6-v2` transformer model to compute contextual alignment between resume profiles and job descriptions (going beyond brittle keyword matching).
- **Skill Gap Extraction:** Automatically identifies matched skills and missing requirements against target role criteria.
- **Low-Latency REST API:** Built with FastAPI, Pydantic validation, and interactive Swagger UI (`/docs`) with sub-1.5s inference latency.

---

## System Architecture
1. **Ingestion Layer (`POST /api/v1/screen-resume`):** Accepts multipart PDF upload + raw Job Description text.
2. **Extraction Layer (`app/parser.py`):** Converts binary PDF pages into normalized text strings.
3. **Inference & Ranking Layer (`app/matcher.py`):** Encodes both texts into 384-dimensional vectors, computes cosine similarity, and returns structured JSON scoring with latency telemetry.

---

## Tech Stack
- **Backend Framework:** Python 3.10+, FastAPI, Uvicorn
- **AI / NLP:** Sentence-Transformers (`all-MiniLM-L6-v2`), Scikit-Learn (Cosine Similarity)
- **Document Processing:** PyPDF

---

## Local Setup & Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/HireSense-AI.git](https://github.com/YOUR-USERNAME/HireSense-AI.git)
   cd HireSense-AI