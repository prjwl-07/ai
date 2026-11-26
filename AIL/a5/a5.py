import re
import pdfplumber
import spacy

# Load spaCy NLP model
nlp = spacy.load("en_core_web_sm")

# Predefined skills taxonomy for extraction
SKILLS_DB = [
    "python", "c++", "java", "javascript", "react", "node.js", "express.js",
    "mongodb", "sql", "mysql", "html", "css", "git", "github", "machine learning",
    "deep learning", "data structures", "algorithms", "spacy", "nltk", "pandas", "numpy"
]

def extract_text_from_pdf(pdf_path):
    """Extract raw text from a PDF file."""
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    return text

def parse_contact_info(text):
    """Extract email and phone number using Regex."""
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'\(?\+?\d{1,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}[\s.-]?\d{3,4}'

    emails = re.findall(email_pattern, text)
    phones = re.findall(phone_pattern, text)

    return {
        "Email": emails[0] if emails else None,
        "Phone": phones[0] if phones else None
    }

def parse_name(doc):
    """Extract candidate name using spaCy NER PERSON entity."""
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None

def extract_skills(text):
    """Extract matching technical skills from defined skill list."""
    text_lower = text.lower()
    found_skills = set()
    for skill in SKILLS_DB:
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found_skills.add(skill.capitalize())
    return list(found_skills)

def extract_experience_years(text):
    """Identify experience mentions (e.g., '3 years of experience')."""
    exp_pattern = r'(\d+\+?\s*(?:years?|yrs?)\s*(?:of)?\s*(?:experience|exp)?)'
    matches = re.findall(exp_pattern, text, re.IGNORECASE)
    return matches if matches else ["Not explicitly specified"]

def parse_resume(pdf_path):
    """Main pipeline function to process a resume PDF."""
    raw_text = extract_text_from_pdf(pdf_path)
    doc = nlp(raw_text)

    contact_info = parse_contact_info(raw_text)
    name = parse_name(doc)
    skills = extract_skills(raw_text)
    experience = extract_experience_years(raw_text)

    return {
        "Name": name,
        "Email": contact_info["Email"],
        "Phone": contact_info["Phone"],
        "Skills": skills,
        "Experience Mentions": experience
    }

# Example Usage:
# result = parse_resume("sample_resume.pdf")
# print(result)