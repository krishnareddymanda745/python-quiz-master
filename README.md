# Python Quiz Master

## 1. Application Overview

Python Quiz Master is a simple quiz application developed using Python. The main purpose of this application is to help users test their knowledge by answering multiple-choice questions.

The application displays questions with different answer options. Users can select their answers, and the program checks whether the selected answers are correct or incorrect. At the end of the quiz, the application displays the final score.

This application is mainly intended for students and people who want to improve their knowledge through simple quizzes.

### Features

- Displays multiple-choice questions.
- Provides different answer options.
- Checks correct and incorrect answers.
- Calculates the final score.
- Displays the quiz result.
- Allows users to attempt the quiz again.

## 2. Running the Program

The application is developed using Python 3.

### Requirements

- Python 3 installed on your computer.
- Visual Studio Code or any Python editor.

### Steps to Run

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

   `python main.py`

5. Follow the instructions displayed on the screen to start answering the questions.

No external Python libraries are required.

## 3. Design

The application is divided into separate Python files to make the program easier to understand and maintain.

- **main.py:** This file starts the application and handles user interaction.
- **question.py:** This file contains the Question class, which stores the question, answer options and correct answer.
- **quiz.py:** This file contains the Quiz class, which manages questions, checks answers and calculates the final score.

The application uses variables, conditional statements, loops, functions and Python data structures. Object-oriented programming is used to organise the questions and quiz operations.

## 4. Testing

Testing is performed to make sure that the application works correctly and produces the expected results.

The following cases are considered during testing:

- Checking whether questions and answer options are displayed correctly.
- Checking whether correct answers are identified.
- Checking whether incorrect answers are handled properly.
- Verifying the final score calculation.
- Checking how the application handles invalid user input.
- Checking whether the quiz finishes correctly.

Automated tests are implemented using Python's unittest framework.

To run the tests, use the following command:

`python -m unittest discover -s tests`

Testing helps identify errors and improve the reliability of the application.

## 5. Reflection

Developing the Python Quiz Master application was a useful learning experience for me. Through this project, I was able to understand how basic Python programming concepts can be used to create a working application. It also helped me understand how to organise code and divide a program into smaller parts.

One aspect of the program design that worked well was using classes to organise the application. I created a Question class to store the question details, answer options and correct answer. I also used a Quiz class to manage the questions and calculate the user's score. Dividing the responsibilities between these classes made the program easier to understand and maintain. It also helped me understand the basic concepts of object-oriented programming.

One difficulty I faced during development was handling user input and checking answers correctly. It was important to make sure that the program accepted valid options and displayed appropriate messages for incorrect or invalid inputs. I also had to ensure that the score was updated correctly after every question. I addressed these problems by checking the program logic and trying different inputs during development.

Testing was an important part of this project. I tested the application using different situations, including correct answers, incorrect answers and invalid inputs. I also checked whether the final score was calculated correctly. Writing automated tests using Python's unittest framework helped me check individual parts of the program. Testing helped me identify mistakes and make corrections before considering the application complete. It also made me more confident that the program was working as expected.

If I continued developing this application, I would like to add more features to improve its usefulness. For example, I would add different quiz categories such as General Knowledge, Science and Computer Science. I would also like to include different difficulty levels and a timer for answering questions. Another improvement would be to save previous quiz scores so that users can check their performance later.

Overall, this project helped me gain practical experience in Python programming. I learned how to use classes, functions, loops, conditional statements and data structures in a real application. I also understood the importance of testing, handling errors and writing organised code. This project improved my understanding of the software development process and gave me more confidence in developing small Python applications.
