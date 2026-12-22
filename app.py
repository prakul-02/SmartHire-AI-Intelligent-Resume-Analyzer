import re
import io
from collections import Counter

import streamlit as st
import fitz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="SmartHire AI", page_icon="🧑‍💼", layout="wide")

SKILLS = [
    "python", "java", "c++", "c", "javascript", "typescript", "html", "css",
    "react", "node.js", "sql", "mysql", "postgresql", "mongodb", "excel",
    "power bi", "tableau", "data analysis", "data visualization", "machine learning",
    "deep learning", "natural language processing", "nlp", "computer vision",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "opencv",
    "statistics", "mathematics", "aws", "azure", "google cloud", "docker",
    "kubernetes", "git", "github", "linux", "communication", "leadership",
    "problem solving", "teamwork", "project management", "agile", "rest api",
    "flask", "django", "fastapi", "streamlit", "html5", "css3"
]

st.title("🧑‍💼 SmartHire AI — Resume Analyzer")
st.write("Compare a resume with a job description, identify relevant skills, and discover areas to improve.")
st.caption("A portfolio/demo tool. Its match score is an estimate, not a hiring decision.")

def extract_pdf_text(uploaded_file):
    raw = uploaded_file.getvalue()
    with fitz.open(stream=raw, filetype="pdf") as pdf:
        return "\n".join(page.get_text("text") for page in pdf)

def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()

def find_skills(text):
    normalized = clean_text(text).lower()
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9+#.])" + re.escape(skill.lower()) + r"(?![a-z0-9+#.])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found), key=str.lower)

def calculate_similarity(resume_text, job_text):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([resume_text, job_text])
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)

with st.sidebar:
    st.header("About")
    st.write("SmartHire uses text extraction, keyword-based skill identification, and TF-IDF similarity to help applicants review resume alignment.")
    st.info("No resume is uploaded to an external service by this app. Processing happens in your running app session.")

left, right = st.columns(2)
with left:
    resume_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
with right:
    job_description = st.text_area(
        "Paste the job description",
        height=220,
        placeholder="Paste the role requirements, responsibilities, and preferred skills here..."
    )

if st.button("Analyze resume", type="primary", use_container_width=True):
    if not resume_file:
        st.error("Please upload a PDF resume.")
    elif not job_description.strip():
        st.error("Please paste a job description.")
    else:
        try:
            resume_text = clean_text(extract_pdf_text(resume_file))
            job_text = clean_text(job_description)
            if len(resume_text) < 30:
                st.error("No readable text was found. This version supports text-based PDFs, not scanned image-only PDFs.")
            else:
                resume_skills = find_skills(resume_text)
                job_skills = find_skills(job_text)
                matched = sorted(set(resume_skills) & set(job_skills), key=str.lower)
                missing = sorted(set(job_skills) - set(resume_skills), key=str.lower)
                similarity = calculate_similarity(resume_text, job_text)
                skill_coverage = (len(matched) / len(job_skills) * 100) if job_skills else 0
                overall = round((similarity * 0.6) + (skill_coverage * 0.4), 1)

                st.session_state["analysis"] = {
                    "filename": resume_file.name,
                    "score": overall,
                    "similarity": similarity,
                    "coverage": skill_coverage,
                    "matched": matched,
                    "missing": missing,
                    "resume_skills": resume_skills,
                    "job_skills": job_skills,
                }
        except Exception as exc:
            st.error(f"Could not analyze this file: {exc}")

if "analysis" in st.session_state:
    result = st.session_state["analysis"]
    st.divider()
    st.subheader("Analysis results")
    st.caption(f"Resume analyzed: {result['filename']}")
    a, b, c = st.columns(3)
    a.metric("Estimated match score", f"{result['score']}%")
    b.metric("Text similarity", f"{result['similarity']:.1f}%")
    c.metric("Job skill coverage", f"{result['coverage']:.1f}%")

    st.progress(min(1.0, result["score"] / 100))
    st.caption("The estimated score combines TF-IDF text similarity (60%) and detected job-skill coverage (40%). It is not a validated hiring assessment.")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### ✅ Skills found in both")
        if result["matched"]:
            for skill in result["matched"]:
                st.write(f"• {skill}")
        else:
            st.write("No matching skills from the built-in list were detected.")
    with col2:
        st.markdown("#### 🎯 Job skills not detected")
        if result["missing"]:
            for skill in result["missing"]:
                st.write(f"• {skill}")
        else:
            st.write("All detected job-description skills also appear in the resume.")

    with st.expander("View all skills detected in resume"):
        st.write(", ".join(result["resume_skills"]) if result["resume_skills"] else "No listed skills detected.")
    with st.expander("How to improve your resume"):
        st.markdown(
            "- Add relevant skills only when you genuinely have them.\n"
            "- Include measurable outcomes in project and experience descriptions.\n"
            "- Use clear headings such as Education, Skills, Projects, and Experience.\n"
            "- Tailor project descriptions to the role without copying the job description.\n"
            "- Proofread dates, spelling, and contact details."
        )

st.divider()
st.caption("SmartHire AI · Built with Python, Streamlit, PyMuPDF and scikit-learn")
