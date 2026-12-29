# Quiz Master – Python Quiz Application

## 1. Application Overview

Quiz Master is a simple quiz application developed using Python. It allows users to answer multiple-choice questions and check their knowledge.

The application displays questions with four options. Users can select their answers, and the program checks whether the answers are correct or incorrect. At the end of the quiz, the total score is displayed.

This application is mainly designed for students who want to test their knowledge in a simple and interactive way.

### Main Features
- Displays multiple-choice questions.
- Allows users to select answers.
- Checks correct and incorrect answers.
- Calculates the final score.
- Displays the quiz results.
- Allows users to play the quiz again.

## 2. Running the Program

The application is developed using Python.

### Requirements
- Python 3
- Visual Studio Code or any Python IDE.

### Steps to Run

1. Download or clone the project from GitHub.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

   `python main.py`

5. Follow the instructions displayed on the screen to start the quiz.

No additional third-party libraries are required.

## 3. Design

The application is divided into different Python files to make the code easier to understand and manage.

- **main.py:** Starts the application and handles user interaction.
- **question.py:** Contains the Question class, which stores the question, available options and correct answer.
- **quiz.py:** Contains the Quiz class, which manages questions, checks answers and calculates the score.

The application uses Python classes, functions, lists, loops and conditional statements to perform its operations.

## 4. Testing

Testing is performed to check whether the application works correctly.

The following cases are tested:

- Checking whether questions are displayed correctly.
- Checking correct answers.
- Checking incorrect answers.
- Checking whether the score is calculated correctly.
- Checking how the program handles invalid user input.
- Checking whether the quiz displays the final result.

Automated tests are written using Python's unittest framework.

To run the tests, use:

`python -m unittest discover -s tests`

Testing helps identify errors and improve the reliability of the application.

## 5. Reflection

During the development of this project, I learned how to use Python programming concepts to create a simple quiz application.

One aspect of the design that worked well was dividing the application into different classes and files. This made the code easier to understand and manage. The Question class was used to store individual questions and their answers, while the Quiz class handled the quiz operations. This separation helped keep the program organised.

One difficulty I faced during development was managing the user's answers and calculating the final score correctly. Initially, it was important to make sure that the selected option was compared with the correct answer. I worked on this by checking the conditions carefully and testing the program with different answers.

Testing also played an important role in developing the application. I tested the program with both correct and incorrect answers to check whether the score was updated properly. I also checked invalid inputs to make sure that the application could handle unexpected situations. This helped me identify and correct errors during development.

If I continued developing this application, I would like to add more features, such as different quiz categories, difficulty levels, a timer for each question and the option to save previous scores.

Overall, this project helped me understand how to use Python classes, functions, loops, conditional statements and data structures in a practical application. I also gained experience in testing programs and organising code into separate files.