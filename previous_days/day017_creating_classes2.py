"""course class creation"""

import os
from func.classes.questions import Question as Q
from func.classes.questions import QuizBrain as Qr
from questions.data import question_data as dt

os.system("cls")
list_questions = []
for item in dt:
    list_questions.append(Q(item.get("text"), item.get("answer")))

questionaire = Qr(list_questions)

print(len(list_questions))
while questionaire.still_has_questions():
    answer = questionaire.next_question()
    questionaire.check_answer(answer.title())
    print(questionaire.keep_score())
