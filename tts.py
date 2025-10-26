import pyttsx3, threading, time

engine = pyttsx3.init("espeak")
engine.setProperty("voice", "english")
engine.setProperty("rate", 165)

def say(text: str):
    def _run():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_run, daemon=True).start()
    time.sleep(0.3)   # let it start before caller continues