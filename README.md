# SmartHire AI — Resume Analyzer

A beginner-friendly portfolio project that compares a PDF resume with a pasted job description.

## Features
- Upload a text-based PDF resume
- Extract resume text and identify skills from a built-in skill vocabulary
- Compare resume text and job description using TF-IDF cosine similarity
- Show an estimated match score and detected skill coverage
- Highlight matching and not-detected skills
- Provide practical resume-improvement suggestions

## Tech stack
- Python
- Streamlit
- PyMuPDF
- scikit-learn

## Run locally (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal, usually http://localhost:8501.

## How to use
1. Upload a text-based PDF resume.
2. Paste the target job description.
3. Click **Analyze resume**.
4. Review the estimated score, matching skills, and skills not detected.

## Important limitations
- This is an educational matching aid, not a hiring decision system.
- The score is a simple heuristic: 60% TF-IDF text similarity and 40% detected skill coverage. It is not scientifically validated.
- Skill detection uses a small editable vocabulary in `app.py`; it may miss synonyms, context, and skills not in the list.
- Scanned/image-only PDFs are not supported without OCR.
- It does not verify whether a candidate truly possesses a listed skill.
- Avoid uploading sensitive personal information to public or untrusted deployments.

## Suggested extensions
- Add DOCX support
- Add OCR for scanned resumes
- Expand and customize the skills taxonomy
- Add downloadable analysis reports
- Add unit tests and sample anonymized test data

## License
For learning and portfolio use. Add a license if you want to define reuse permissions.
