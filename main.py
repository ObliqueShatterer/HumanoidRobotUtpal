#!/usr/bin/env python3
from stt import listen
from qa import lookup
from tts import say
import time

WAKE_WORDS = {"hello school", "hi school", "school"}

def wake_detected(text: str):
    return any(w in text for w in WAKE_WORDS)

def main():
    say("Welcome to Utpal Shanghvi Global School. Im Utsav 1.0 Please ask your question.")
    # print("Smart-dictionary started — speak after the beep")
    while True:
        print("[LISTENING]")
        text = listen(timeout=8).strip().lower()
        print("Heard:", text)
        if not text:
            continue
        if not wake_detected(text) and len(text.split()) < 3:
            continue   # ignore coughs, background
        ans = lookup(text)
        if ans:
            say(ans)
        else:
            say("Sorry, I don't have that information. Please contact the office.")
        time.sleep(1)

if __name__ == "__main__":
    main()