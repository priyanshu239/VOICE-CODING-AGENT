import speech_recognition as sr

def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Speak your command...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("Command:", text)
        return text.lower()

    except:
        print("Could not understand")
        return ""