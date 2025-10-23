import json
import os

import PyPDF2
import pytesseract
import pyttsx3
import speech_recognition as sr
from fuzzywuzzy import fuzz
from pdf2image import convert_from_path

# Initialize engines
engine = pyttsx3.init()
recognizer = sr.Recognizer()
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\\tesseract.exe"

# Question bank
Domain = {
    "ai": ["What is AI?", "Why did you choose AI?", "What is NLP?"],
    "mern": ["What is MERN?", "Why did you choose MERN?", "What are hooks in React?"],
}

DomainAnswer = {
    "ai": ["Artificial Intelligence", "It’s very interesting", "Natural Language Processing"],
    "mern": ["Mongo Express React Node", "Interesting", "useState, useEffect"],
}

keyWords = {
    "java": ["What is Java?", "What is JVM?", "What is JDK?", "What is OOPS in Java?"],
    "dbms": ["What is DBMS?", "What are ACID properties?", "What is SQL?", "What is a primary key?"],
    "devops": ["What is DevOps?", "What is CI/CD?", "Name popular DevOps tools", "What are benefits of DevOps?"]
}

keyWordsAnswers = {
    "java": [
        "Java is object-oriented programming language",
        "Java Virtual Machine executes bytecode",
        "Java Development Kit provides compiler and tools",
        "OOPS: encapsulation, inheritance, polymorphism, abstraction"
    ],
    "dbms": [
        "Software to manage databases",
        "Atomicity, Consistency, Isolation, Durability",
        "Structured Query Language",
        "Unique identifier for records"
    ],
    "devops": [
        "Dev + Ops collaboration methodology",
        "Continuous Integration and Continuous Deployment",
        "Jenkins, Docker, Kubernetes",
        "Faster delivery, collaboration, reliability"
    ]
}

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            return recognizer.recognize_google(audio)
    except:
        return "not-heard"

def extract_text(resumePath):
    text = ""
    with open(resumePath, "rb") as f:
        pdfReader = PyPDF2.PdfReader(f)
        for page in pdfReader.pages:
            if page.extract_text():
                text += page.extract_text()
    if not text.strip():
        images = convert_from_path(resumePath)
        for image in images:
            text += pytesseract.image_to_string(image)
    return " ".join(text.split()).lower()

def detect_topics(text):
    found = []
    for topic in keyWords.keys():
        if topic in text:
            found.append(topic)
    return found

def score_answer(expected, given):
    fuzzScore = fuzz.partial_ratio(expected.lower(), given.lower())
    if fuzzScore > 70:
        return 10, "Excellent answer!"
    elif fuzzScore > 50:
        return 7, "Good, but can be more precise."
    elif fuzzScore > 30:
        return 4, "Needs improvement, revise concepts."
    else:
        return 1, "Incorrect or incomplete. Please study again."

# ---- MAIN PROGRAM ----
speak("Enter your domain: (AI / MERN / DBMS / Java / DevOps)")
domain = input().lower()

speak("Enter your resume path:")
resumePath = input()
resume_text = extract_text(resumePath)
extra_topics = detect_topics(resume_text)

speak("Starting your interview...")

QA = []
questions = Domain.get(domain, [])
answers = DomainAnswer.get(domain, [])

# Add detected resume topics
for topic in extra_topics:
    questions += keyWords[topic]
    answers += keyWordsAnswers[topic]

for i, q in enumerate(questions):
    speak(q)
    ans = listen()

    if ans == "not-heard":
        QA.append({
            "Q": q,
            "A": "not answered",
            "Correct Answer": answers[i],
            "Score": 0,
            "Feedback": "Speak clearly or revise basics."
        })
    else:
        scoreVal, feedback = score_answer(answers[i], ans)
        QA.append({
            "Q": q,
            "A": ans,
            "Correct Answer": answers[i],
            "Score": scoreVal,
            "Feedback": feedback
        })

# Save Results
with open("InterviewResults.json", "w") as f:
    json.dump(QA, f, indent=3)

# Show summary
print("\n--- Interview Results ---")
for item in QA:
    print(f"Q: {item['Q']}")
    print(f"Your Answer: {item['A']}")
    print(f"✅ Correct Answer: {item['Correct Answer']}")
    print(f"⭐ Score: {item['Score']} / 10")
    print(f"💡 Feedback: {item['Feedback']}")
    print("-" * 50)

speak("Interview completed! Results saved in InterviewResults.json")
