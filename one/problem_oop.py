class Quiz:
    def __init__(self):
        self.__score = 0

    def create_question(self):
        answer = input("What is the area of a square with side 4? ")
        self.check_answer(answer, 16)

        answer = input("What is the area of a circle with diameter 14? ")
        self.check_answer(answer, 154)

    def check_answer(self, answer, correct):
        if answer.strip() == str(correct):
            print("Correct!")
            self.__score += 5
        else:
            print("Incorrect. Correct answer:", correct)

    def show_score(self):
        print("Final score:", self.__score, "/ 10")


q1 = Quiz()
q1.create_question()
q1.show_score()