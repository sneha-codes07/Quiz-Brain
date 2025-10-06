from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

print(""" _______          _________ _______    ______   _______  _______ _________ _       
(  ___  )|\     /|\__   __// ___   )  (  ___ \ (  ____ )(  ___  )\__   __/( (    /|
| (   ) || )   ( |   ) (   \/   )  |  | (   ) )| (    )|| (   ) |   ) (   |  \  ( |
| |   | || |   | |   | |       /   )  | (__/ / | (____)|| (___) |   | |   |   \ | |
| |   | || |   | |   | |      /   /   |  __ (  |     __)|  ___  |   | |   | (\ \) |
| | /\| || |   | |   | |     /   /    | (  \ \ | (\ (   | (   ) |   | |   | | \   |
| (_\ \ || (___) |___) (___ /   (_/\  | )___) )| ) \ \__| )   ( |___) (___| )  \  |
(____\/_)(_______)\_______/(_______/  |/ \___/ |/   \__/|/     \|\_______/|/    )_)
                                                                                   """)

print("WELCOME TO QUIZ BRAIN!!!")

question_bank = []
for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)

while quiz.still_has_questions():
    quiz.next_question()

print("You have completed the quiz.")
print(f"Your final score was: {quiz.score}/{quiz.question_number}") 