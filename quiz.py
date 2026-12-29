"""Core logic for the Simple Quiz App."""


class Quiz:
    """Ask multiple-choice questions and keep track of the score."""

    VALID_OPTIONS = ("A", "B", "C", "D")

    def __init__(self, questions):
        """Create a quiz using a list of question dictionaries."""
        self.questions = questions
        self.score = 0

    def check_answer(self, user_answer, correct_answer):
        """Return True for a correct answer and update the score."""
        if user_answer.strip().upper() == correct_answer:
            self.score += 1
            return True
        return False

    def get_percentage(self):
        """Return the percentage score, or zero for an empty quiz."""
        if not self.questions:
            return 0
        return (self.score / len(self.questions)) * 100

    def run(self):
        """Display every question, validate answers and show the result."""
        for number, question in enumerate(self.questions, start=1):
            print(f"Question {number}: {question['question']}")

            for option, answer_text in question["options"].items():
                print(f"  {option}. {answer_text}")

            user_answer = input("Your answer (A/B/C/D): ").strip().upper()

            while user_answer not in self.VALID_OPTIONS:
                print("Invalid choice. Please enter A, B, C or D.")
                user_answer = input("Your answer (A/B/C/D): ").strip().upper()

            if self.check_answer(user_answer, question["answer"]):
                print("Correct!\n")
            else:
                print(f"Incorrect. The correct answer is {question['answer']}.\n")

        self.show_result()

    def show_result(self):
        """Display the final score and percentage."""
        total = len(self.questions)
        percentage = self.get_percentage()
        print("Quiz complete!")
        print(f"Your score: {self.score}/{total}")
        print(f"Percentage: {percentage:.0f}%")
