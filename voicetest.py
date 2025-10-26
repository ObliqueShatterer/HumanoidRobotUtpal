import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()
engine.setProperty('voice', 'en+m1')

# Q&A knowledge base
qa_dict = {
    "what is your name": "My name is Utsav.",
    "how are you": "I am doing great, thank you!",
    "which school you're from?": "Im from Utpal Shanghvi Global School, Juhu.",
    "who created you": "I was created by the students of USGS",
}

# Function to get answer
def get_answer(question):
    question = question.strip().lower()
    if question in qa_dict:
        return qa_dict[question]
    else:
        return "Sorry, I don't know the answer to this question yet."

# Main loop
while True:
    user_input = input("Ask me something (type 'exit' to quit): ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    answer = get_answer(user_input)
    print("Humanoid:", answer)
    engine.say(answer)
    engine.runAndWait()
