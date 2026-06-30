"""
git- Quick Demo
--------------------------------------
Extracts name, email, phone, education, and skills from a PDF resume
using PDFPlumber for text extraction and spaCy for entity recognition.

Install dependencies:
    pip install pdfplumber spacy
    python -m spacy download en_core_web_sm

Run:
    python resume_parser_demo.py path/to/resume.pdf
"""

import sys
import re
import json
import pdfplumber
import spacy

# ---------------------------------------------------------
# 1. Load spaCy model
# ---------------------------------------------------------
nlp = spacy.load("en_core_web_sm")

# A small curated skills list to match against (extend as needed)
SKILLS_DB = [
    "python", "java", "c++", "javascript", "sql", "html", "css",
    "react", "node.js", "django", "flask", "fastapi", "machine learning",
    "deep learning", "nlp", "tensorflow", "pytorch", "pandas", "numpy",
    "aws", "azure", "docker", "kubernetes", "git", "linux", "excel",
    "tableau", "power bi", "spacy", "nltk", "postgresql", "mongodb"
]

EDUCATION_KEYWORDS = [
    "bachelor", "master", "b.tech", "m.tech", "b.sc", "m.sc", "phd",
    "mba", "b.e", "m.e", "bca", "mca", "university", "college"
]


# ---------------------------------------------------------
# 2. Extract raw text from PDF
# ---------------------------------------------------------
def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


# ---------------------------------------------------------
# 3. Field extraction functions
# ---------------------------------------------------------
def extract_email(text):
    match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else None


def extract_phone(text):
    match = re.search(r"(\+?\d{1,3}[-.\s]?)?\(?\d{3,5}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}", text)
    return match.group(0).strip() if match else None


def extract_name(text, doc):
    # Heuristic: look for the first PERSON entity in the first few lines
    first_lines = "\n".join(text.split("\n")[:5])
    first_doc = nlp(first_lines)
    for ent in first_doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    # Fallback: use any PERSON entity found anywhere in the doc
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None


def extract_education(text):
    found = []
    lower_text = text.lower()
    for keyword in EDUCATION_KEYWORDS:
        if keyword in lower_text:
            # Grab the surrounding line for context
            for line in text.split("\n"):
                if keyword in line.lower() and line.strip() not in found:
                    found.append(line.strip())
    return list(dict.fromkeys(found))  # de-duplicate, preserve order


def extract_skills(text):
    lower_text = text.lower()
    found_skills = [skill for skill in SKILLS_DB if skill in lower_text]
    return found_skills


# ---------------------------------------------------------
# 4. Main parsing pipeline
# ---------------------------------------------------------
def parse_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    doc = nlp(text)

    parsed_data = {
        "name": extract_name(text, doc),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "education": extract_education(text),
        "skills": extract_skills(text),
    }
    return parsed_data


# ---------------------------------------------------------
# 5. CLI entry point
# ---------------------------------------------------------
def main():
    if len(sys.argv) != 2:
        print("Usage: python resume_parser_demo.py <path_to_resume.pdf>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    result = parse_resume(pdf_path)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
