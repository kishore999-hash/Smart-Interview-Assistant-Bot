import os
import re

import PyPDF2
import pytesseract
from pdf2image import convert_from_path

# TESSERACT DEFAULT PATH
pytesseract.pytesseract.tesseract_cmd=r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    def pdf_parse(filePath):
        text = ""

        # Step-1 Lets try with PyPDF2
        with open(filePath, "rb") as f:
            pdfReader = PyPDF2.PdfReader(f)
            for page in pdfReader.pages:
                textExtracted = page.extract_text()
                if textExtracted:
                    text += textExtracted

        # Step-2 If the pdf is not text by which no text obtained
        if not text.strip():
            images = convert_from_path(filePath)
            for img in images:
                text += pytesseract.image_to_string(img)

        return text   # raw text (no join)

    # Extract text
    text = pdf_parse("C:\\Users\\goudk\\OneDrive\\Desktop\\Kishore resume.pdf")

    # Save raw text for debugging
    with open("SavePdfext.txt", "w", encoding="utf-8") as f:
        f.write(text)

# Extract Projects Section
def projectsSection(resultText):
    startIndex = resultText.lower().find("projects")
    if startIndex == -1:
        return ""

    nextSections =  ["education", "skills", "experience", "certifications"]
    endIndex = len(resultText)

    for section in nextSections:
        index = resultText.lower().find(section, startIndex + 8)
        if index != -1 and index < endIndex:
            endIndex = index

    projectSection = resultText[startIndex:endIndex]
    return projectSection

# Clean text: fix bullets
def clean_text(text):
    text = text.replace("�", "\n• ")  # Replace broken bullets
    text = re.sub(r'\s+', ' ', text)  # Remove extra spaces
    text = text.replace("•", "\n•")   # Ensure bullets start on new line
    return text.strip()

# Organize Projects
def extract_projects(text):
    projects = []
    lines = text.split("\n")
    currentProject = None

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # If line does NOT start with a bullet, treat as Project Title
        if not line.startswith("•"):
            if currentProject:
                projects.append(currentProject)
            currentProject = {"project": line, "description": []}
        else:
            if currentProject:
                currentProject["description"].append(line[1:].strip())

    if currentProject:
        projects.append(currentProject)

    return projects

# Run pipeline
projectSection = projectsSection(text)
cleaned = clean_text(projectSection)
projects = extract_projects(cleaned)

# Print formatted output
for p in projects:
    print("\n" + p["project"])
    for d in p["description"]:
        print(" -", d)
