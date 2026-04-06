"""course class creation"""




class Question:
    """class for creation of list of questions"""
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer


class QuizBrain:
    """quiz"""
    def __init__(self, question_list):
        self.question_number = 0
        self.question_list = question_list
        self.score = 0

    def still_has_questions(self) -> bool:
        """check if we have ran out of questions"""
        return self.question_number < len(self.question_list)

    def next_question(self) -> str:
        """retrieve next question"""        
        ans = input(f"Q.{self.question_number + 1}: {self.question_list[self.question_number].question}. (True/False)?: ")
        return ans

    def check_answer(self, ans:str):
        """check the answer and update the score"""
        if self.question_list[self.question_number].answer == ans:
            self.score += 1
        self.question_number += 1

    def keep_score(self):
        """keep score"""
        if not self.still_has_questions():
            print("You have completed the quiz!")
            text = "Your final"
        else:
            text = "Your current"
        return f"{text} score is {self.score}/{len(self.question_list)}"