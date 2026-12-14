
questions = [
    {
        "question": "Which language is used for AI?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "What is the brain of a computer?",
        "options": ["A. RAM", "B. CPU", "C. Mouse", "D. Monitor"],
        "answer": "B"
    },
    {
        "question": "Which is a programming loop?",
        "options": ["A. print", "B. input", "C. for", "D. int"],
        "answer": "C"
    }
]

score = 0

print("===== QUIZ APPLICATION =====")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Your answer: ").upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong answer!")

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/", len(questions))

if score == len(questions):
    print("Excellent!")
elif score >= 2:
    print("Good job!")
else:
    print("Keep practicing!")
  
