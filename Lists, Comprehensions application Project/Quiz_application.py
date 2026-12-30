# Simple Quiz Application

questions = [
    "1. What is the extension of Python files?",
    "2. Which function displays output in Python?",
    "3. Which symbol is used for comments?",
    "4. Which keyword is used to create a function?",
    "5. Which loop repeats code?"
]

options = [
    ["A. .html", "B. .py", "C. .css", "D. .js"],
    ["A. input()", "B. print()", "C. len()", "D. type()"],
    ["A. @", "B. //", "C. #", "D. &"],
    ["A. function", "B. def", "C. create", "D. fun"],
    ["A. if", "B. else", "C. for", "D. break"]
]

answers = ["B", "B", "C", "B", "C"]

score = 0
print("==========Simple Quiz Application==========")

#Display Questions
for i in range(len(questions)):
    print("\n" + questions[i])
    for opt in options[i]:
        print(opt)

    #Take user Answer
    user_answer = input("Enter your Answer: ").upper()
    if user_answer == answers[i]:
        print("Your Answer is Correct.")
        score = score +1
    else:
        print("Your Answer is Incorrect.")
        print("Correct Answer is: ", answers[i])

#Display final result
print("======Final Result========")
print("Total Questions are: ", len(questions))
print("Correct Answers are: ", score)
print("Wronge Answers are: ", len(questions) - score)

final_score = score/len(questions)
print("Your Final Score: ", final_score)
#find percentage
percentage = score/float(len(questions))*100
print("Percentage:", percentage, "%")

print("\nThank you for playing!")

