import speech_recognition as sr
from rapidfuzz import process
import pyttsx3
engine = pyttsx3.init()

def speak_text(answer):
    voices = engine.getProperty('voices')
    for v in voices:
        if "zira" in v.name.lower():
            engine.setProperty('voice', v.id)
            break

    engine.setProperty('rate', 145)
    engine.setProperty('volume', 1.0)

    # Queue and run full text once
    engine.say(answer)
    engine.runAndWait()
    engine.stop()
def recognize_speech_from_mic():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        print("Adjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        recognizer.dynamic_energy_threshold = True
        recognizer.pause_threshold = 1.0  # waits longer after you stop speaking

        print("Listening... (speak now, and pause to finish)")
        audio = recognizer.listen(source, timeout=None, phrase_time_limit=None)

    print("Processing...")

    try:
        text = recognizer.recognize_google(audio, language="en-US")
        text = text.capitalize()
        print("\nYou said:", text)
        return text

    except sr.UnknownValueError:
        text2 = "Sorry, I couldn’t understand what you said. Please Repeat"
        print(text2)
        speak_text(text2)
        return ""
    except sr.RequestError as e:
        print(f"⚠️ Could not connect to the recognition service: {e}")
        return ""
if __name__ == "__main__":
    text = recognize_speech_from_mic()
QA_MAP = {
    "school timings": "School starts at 7:40 am",
    "school timing": "School starts at 7:40 am",
    "principal of the school?": "Ms. Rakhi Mukherjee."
}
def lookup(text: str, cutoff: int=75):
    match, score, _ = process.extractOne(text, QA_MAP.keys())
    return QA_MAP[match] if score >= cutoff else None 
if text!=None:
    answer = lookup(text)
else:
    answer=None

if answer==None:
    print()
    #Repeat
else:
    print(answer)
    speak_text(answer)