from tkinter import *
from tkinter import messagebox

# Define quiz topics and questions with corrected spelling and grammar
quiz_topics = {
    "Python": {
        "What is the correct syntax to print 'Hello World' in Python?": [
            "p(Hello World)",
            "print(Hello World)",
            'print("Hello World")',
            'printf("Hello World")',
        ],
        "What is the correct file extension for Python files?": [
            ".pyt",
            ".p",
            ".py",
            ".pyw",
        ],
        "Which method removes whitespace from both ends of a string?": [
            "strip()",
            "len()",
            "stp()",
            "trim()",
        ],
        "How do you start a comment in Python?": ["#", "//", "/*", "--"],
        "What is the result of 10 // 3 in Python?": ["3", "3.33", "0", "None"],
        "Which function is used to take user input in Python?": [
            "input()",
            "get()",
            "read()",
            "scan()",
        ],
    },
    "HTML": {
        "Which tag defines an HTML document?": ["<html>", "<body>", "<head>", "<div>"],
        "Which tag is used for the largest heading in HTML?": [
            "<h1>",
            "<p>",
            "<div>",
            "<span>",
        ],
        "Which attribute is used to link an external CSS file?": [
            "href",
            "src",
            "link",
            "style",
        ],
        "Which tag is used for a paragraph in HTML?": [
            "<p>",
            "<h1>",
            "<span>",
            "<div>",
        ],
        "How do you insert an image in HTML?": [
            '<img src="image.jpg">',
            '<image src="image.jpg">',
            '<img link="image.jpg">',
            '<img href="image.jpg">',
        ],
        "Which HTML tag is used to create a table?": [
            "<table>",
            "<tr>",
            "<td>",
            "<div>",
        ],
    },
    "Java": {
        "Which keyword is used to define a class in Java?": [
            "class",
            "define",
            "classify",
            "new",
        ],
        "What is the default value of a boolean variable in Java?": [
            "true",
            "false",
            "0",
            "null",
        ],
        "Which method is used to output data to the console in Java?": [
            "print()",
            "println()",
            "echo()",
            "log()",
        ],
        "What is the file extension for Java files?": [
            ".java",
            ".jav",
            ".class",
            ".jv",
        ],
        "Which of these is a valid array declaration in Java?": [
            "int[] arr = new int[5];",
            "int arr[5];",
            "array int[] arr = new int[5];",
            "int[] arr = int[5];",
        ],
    },
    "C": {
        "Which header file is needed to use printf in C?": [
            "#include <stdio.h>",
            "#include <conio.h>",
            "#include <stdlib.h>",
            "#include <string.h>",
        ],
        "Which function is used to get user input in C?": [
            "scanf()",
            "getInput()",
            "input()",
            "fscanf()",
        ],
        "What is the file extension for C source files?": [
            ".c",
            ".cpp",
            ".txt",
            ".h",
        ],
        "Which of the following is a valid comment in C?": [
            "// This is a comment",
            "/* This is a comment */",
            "# This is a comment",
            "<-- This is a comment -->",
        ],
        "Which of these data types is used to store a single character in C?": [
            "char",
            "string",
            "int",
            "float",
        ],
    },
    "C++": {
        "Which of the following is used to define a class in C++?": [
            "class",
            "struct",
            "define",
            "new",
        ],
        "Which operator is used to allocate memory dynamically in C++?": [
            "new",
            "malloc()",
            "calloc()",
            "alloc()",
        ],
        "Which header file is needed to use cout in C++?": [
            "#include <iostream>",
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "#include <string.h>",
        ],
        "What is the extension for C++ source files?": [
            ".cpp",
            ".c",
            ".hpp",
            ".h",
        ],
        "Which function is used to output data to the console in C++?": [
            "cout",
            "print()",
            "println()",
            "echo()",
        ],
    },
}

answers = {
    "Python": ['print("Hello World")', ".py", "strip()", "#", "3", "input()"],
    "HTML": ["<html>", "<h1>", "href", "<p>", '<img src="image.jpg">', "<table>"],
    "Java": [
        "class", "false", "println()", ".java", "int[] arr = new int[5];"
    ],
    "C": [
        "#include <stdio.h>", "scanf()", ".c", "// This is a comment", "char"
    ],
    "C++": [
        "class", "new", "#include <iostream>", ".cpp", "cout"
    ],
}

current_question = 0
selected_topic = ""
wrong_questions = []
timer_label = None
countdown = None


def start_quiz():
    global selected_topic, current_question
    selected_topic = topic_choice.get()
    current_question = 0
    wrong_questions.clear()
    user_score.set(0)
    next_button.pack(side=RIGHT, padx=10, pady=10)
    next_question()


def next_question():
    global current_question, selected_topic, countdown
    if countdown:
        root.after_cancel(countdown)
    if current_question < len(quiz_topics[selected_topic]):
        check_ans()
        clear_frame()
        c_question = list(quiz_topics[selected_topic].keys())[current_question]
        Label(
            f1,
            text=f"Q{current_question + 1}: {c_question}",
            font=("Arial", 18, "bold"),
            bg="#E3F2FD",
            fg="black"
        ).pack(pady=10)

        option_frame = Frame(f1, bg="#E3F2FD")
        option_frame.pack(pady=10)

        for option in quiz_topics[selected_topic][c_question]:
            Radiobutton(
                option_frame,
                text=option,
                variable=user_ans,
                value=option,
                font=("Arial", 14),
                bg="#E3F2FD",
                fg="black"
            ).pack(anchor=W, padx=20, pady=5)

        start_timer(10)
        current_question += 1
    else:
        next_button.forget()
        check_ans()
        clear_frame()
        show_result()


def start_timer(seconds):
    global timer_label, countdown
    if timer_label:
        timer_label.destroy()
    timer_label = Label(
        f1,
        text=f"Time left: {seconds}s",
        font=("Arial", 16, "bold"),
        bg="#E3F2FD",
        fg="red",
    )
    timer_label.pack(pady=10)

    def update_timer(sec):
        global countdown
        if sec > 0:
            timer_label.config(text=f"Time left: {sec}s")
            countdown = root.after(1000, update_timer, sec - 1)
        else:
            next_question()

    update_timer(seconds)


def check_ans():
    global current_question, selected_topic
    if current_question == 0:
        return
    temp_ans = user_ans.get()
    question = list(quiz_topics[selected_topic].keys())[current_question - 1]
    correct_ans = answers[selected_topic][
        list(quiz_topics[selected_topic].keys()).index(question)
    ]
    if temp_ans != "None" and temp_ans == correct_ans:
        user_score.set(user_score.get() + 1)
    else:
        wrong_questions.append((question, correct_ans))


def clear_frame():
    for widget in f1.winfo_children():
        widget.destroy()


def show_result():
    clear_frame()
    Label(
        f1, text="Quiz Completed!", font=("Arial", 24, "bold"), bg="#E3F2FD", fg="green"
    ).pack(pady=10)
    Label(
        f1,
        text=f"Your Score: {user_score.get()} / {len(quiz_topics[selected_topic])}",
        font=("Arial", 18, "bold"),
        bg="#E3F2FD",
        fg="black"
    ).pack(pady=10)
    if wrong_questions:
        Label(
            f1, text="Incorrect answers:", font=("Arial", 16, "bold"), bg="#E3F2FD", fg="black"
        ).pack(pady=10)
        for question, correct_ans in wrong_questions:
            Label(
                f1,
                text=f"Q: {question}\nCorrect Answer: {correct_ans}",
                font=("Arial", 14),
                bg="#E3F2FD",
                fg="red",
            ).pack(pady=5)
    ask_retry()


def ask_retry():
    retry = messagebox.askyesno("Quiz Completed", "Do you want to play again?")
    if retry:
        start_quiz()
    else:
        root.quit()


root = Tk()
root.title("Quiz App")
root.geometry("1000x500")
root.config(bg="#E3F2FD")

user_ans = StringVar(value="None")
user_score = IntVar(value=0)

Label(root, text="Quiz App", font=("Arial", 30, "bold"), fg="black", bg="#E3F2FD").pack(pady=10)

topic_choice = StringVar()
topic_choice.set(list(quiz_topics.keys())[0])
topic_menu = OptionMenu(root, topic_choice, *quiz_topics.keys())
topic_menu.config(font=("Arial", 14), width=20)
topic_menu.pack(pady=10)

start_button = Button(
    root,
    text="Start Quiz",
    command=start_quiz,
    font=("Arial", 16, "bold"),
    bg="#4CAF50",
    fg="black",
    width=15,
)
start_button.pack(pady=20)

next_button = Button(
    root,
    text="Next Question",
    command=next_question,
    font=("Arial", 14, "bold"),
    bg="#2196F3",
    fg="black",
    width=15,
)

f1 = Frame(root, bg="#E3F2FD")
f1.pack(fill=BOTH, expand=True, padx=20, pady=20)

root.mainloop()
