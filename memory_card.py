from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from random import *


class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


def print_info():
    print(
        '\n' * 10,
        'Статистика\n--Всего вопросов:', main_win.total,
        '\n--Количество правильных ответов:', main_win.score,
        '\nРейтинг:', main_win.score / main_win.total * 100, '%',
        '\n' * 6
    )


def next_question():
    main_win.total += 1

    cur_question = randint(0, len(list_question) - 1)
    
    q = list_question[cur_question]
    ask(q)

    print(
        'Статистика\n--Всего вопросов:', main_win.total,
        '\n--Количество правильных ответов:', main_win.score
    )


def check_answer():
    if answer[0].isChecked():
        show_correct('Правильно')
        main_win.score += 1

        print_info()

    elif answer[1].isChecked() or answer[2].isChecked() or answer[3].isChecked():
        show_correct('Неверно')

        print_info()


def click_ok():
    if btn.text() == 'Ответить':
        check_answer()
        
    else:
        next_question()


def ask(q: Question):
    text.setText(q.question)

    shuffle(answer)

    answer[0].setText(q.right_answer)
    answer[1].setText(q.wrong1)
    answer[2].setText(q.wrong2)
    answer[3].setText(q.wrong3)

    right_answer.setText(q.right_answer)

    show_question()


def show_correct(text_answer):
    right_wrong.setText(text_answer)

    show_result()


def show_result():
    AnswerBox.show()
    RadioGroupBox.hide()
    btn.setText('Следующий вопрос')


def show_question():
    AnswerBox.hide()
    RadioGroupBox.show()
    btn.setText('Ответить')

    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)


app = QApplication([])

main_win = QWidget()
main_win.resize(300, 200)
main_win.setWindowTitle('Memo Card')

main_win.total = 0
main_win.score = 0

v_line = QVBoxLayout()

btn = QPushButton('Ответить')
text = QLabel('Самый сложный вопрос в мире!')

RadioGroupBox = QGroupBox('Варианты ответов')
AnswerBox = QGroupBox('Результаты теста')

rbtn_1 = QRadioButton('Вариант 1')
rbtn_2 = QRadioButton('Вариант 2')
rbtn_3 = QRadioButton('Вариант 3')
rbtn_4 = QRadioButton('Вариант 4')

right_wrong = QLabel('Правильно/Неправильно')
right_answer = QLabel('Правильный ответ')

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1, alignment=Qt.AlignLeft)
layout_ans2.addWidget(rbtn_2, alignment=Qt.AlignLeft)
layout_ans3.addWidget(rbtn_3, alignment=Qt.AlignLeft)
layout_ans3.addWidget(rbtn_4, alignment=Qt.AlignLeft)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

answer = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

answer_group_line = QVBoxLayout()
answer_group_line.addWidget(right_wrong, alignment=Qt.AlignTop)
answer_group_line.addWidget(right_answer, alignment=Qt.AlignCenter)

RadioGroupBox.setLayout(layout_ans1)
AnswerBox.setLayout(answer_group_line)
AnswerBox.hide()

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

v_line.addWidget(text, alignment=Qt.AlignCenter)
v_line.addWidget(RadioGroupBox)
v_line.addWidget(AnswerBox)
v_line.addWidget(btn, alignment=Qt.AlignCenter)

btn.clicked.connect(click_ok)

q1 = Question(
    'Как зовут президента РФ?',
    'Владимир', 'Василий', 'Петр', 'Андрей'
)
q2 = Question(
    'Выберите верное утверждение. В 2.5 метрах:',
    '250 см.', '250 мм.', '0,25 дм.', '25 см.'
)
q3 = Question(
    'Как называется треугольник у которого 2 стороны равны?',
    'Равнобедренный', 'Равносторонний', 'Обычный',
    'Нет правильного ответа'
)
q4 = Question(
    '2 в 3 степени?',
    '8', '6', '3', '0'
)

list_question = [q1, q2, q3, q4]

main_win.setLayout(v_line)

next_question()

main_win.show()
app.exec_()
