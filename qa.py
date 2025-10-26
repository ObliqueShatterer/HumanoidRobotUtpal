from rapidfuzz import process

QA_MAP = {
    "school timing": "School starts at 7:40 a.m. and ends at 1:00 p.m.",
    "What is the name of the School?": "Utpal Shanghvi Global School.",
    "principal name": "Our principal is Mrs Rakhi Mukherjee.",
    "Where is the school located": "It is in Juhu.",
    "school bus": "Yes, buses cover all major routes.",
    "annual day": "Annual day is on 29th November.",
    "Where is the Stream lab": "It is on the 4th Floor.",
    "What is your name?": "My name is Utsav 1.0",
    "Robotics Lab": "It is on the 4th Floor.",
    "Stream lab": "It is on the 4th Floor.",
    
}

def lookup(text: str, cutoff: int = 75):
    match, score, _ = process.extractOne(text, QA_MAP.keys())
    return QA_MAP[match] if score >= cutoff else None