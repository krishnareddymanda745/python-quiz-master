"""Run the Simple Quiz App."""

from quiz import Quiz
from questions import QUESTIONS


def main():
    print("Welcome to the Python Quiz!")
    print("Answer each question by typing A, B, C or D.\n")

    quiz = Quiz(QUESTIONS)
    quiz.run()


if __name__ == "__main__":
    main()
