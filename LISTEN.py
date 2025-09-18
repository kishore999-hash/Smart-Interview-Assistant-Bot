import speech_recognition as sr

recognizer=sr.Recognizer()

with sr.Microphone() as source:
    print("Say Some Thing")
    audio=recognizer.listen(source)
    try:
        text=recognizer.recognize_google(audio)
        print(text)
    
    except:
        print("Hello Sunai Nahi Diya  ")
