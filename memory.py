from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QApplication, QPushButton, QLabel, QMessageBox, QRadioButton, QHBoxLayout, QVBoxLayout, QGroupBox, QButtonGroup
from random import shuffle

app = QApplication([])
main_win = QWidget()
main_win.resize(400, 300)
main_win.setWindowTitle("Memory Card")
question = QLabel("Какой национальности не существует?")
GroupBox = QGroupBox("Варианты ответов")
answer1 = QRadioButton("Энцы")
answer2 = QRadioButton("Смурфы")
answer3 = QRadioButton("Чулымцы")
answer4 = QRadioButton("Алеуты")
answer5 = QPushButton("Ответить")

ButtonGroup = QButtonGroup()
ButtonGroup.addButton(answer1)
ButtonGroup.addButton(answer2)
ButtonGroup.addButton(answer3)
ButtonGroup.addButton(answer4)

layout_answer1 = QVBoxLayout()
layout_answer2 = QHBoxLayout()
layout_answer3 = QVBoxLayout()
layout_answer4 = QHBoxLayout()
layout_answer5 = QHBoxLayout()

AnsGroupBox = QGroupBox("Результат теста")
number1 = QLabel("Правильно/неправильно")
number2 = QLabel("Правильный ответ")
layout_number1 = QVBoxLayout()
layout_number1.addWidget(number1, alignment = (Qt.AlignLeft |Qt.AlignTop))
layout_number1.addWidget(number2, alignment = Qt.AlignCenter, stretch = 2)
AnsGroupBox.setLayout(layout_number1)

layout_answer1.addWidget(answer1)
layout_answer1.addWidget(answer2)
layout_answer3.addWidget(answer3)
layout_answer3.addWidget(answer4)

layout_answer6 = QHBoxLayout()
layout_answer6.addLayout(layout_answer1)
layout_answer6.addLayout(layout_answer3)
layout_answer4.addWidget(question, alignment = Qt.AlignCenter)
layout_answer5.addStretch(1)
layout_answer5.addWidget(answer5, stretch = 1)
layout_answer5.addStretch(1)

GroupBox.setLayout(layout_answer6)
layout_main = QVBoxLayout()
layout_main.addLayout(layout_answer4)
layout_main.addWidget(GroupBox, stretch = 2)
layout_main.addWidget(AnsGroupBox)
layout_main.addLayout(layout_answer5)
layout_main.setSpacing(10)
main_win.setLayout(layout_main)
main_win.count = -1
main_win.score = 0
main_win.total = 1

class Question():
    def __init__(self, next_question, right_answer, wrong1, wrong2, wrong3):
        self.next_question = next_question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
    
def show_result():
    GroupBox.hide()
    AnsGroupBox.show()
    answer5.setText("Следующий вопрос")
    print("Статистика")
    print("-Всего вопросов:", main_win.total)
    print("-Правильных ответов", main_win.score)
    print("Рейтинг:", main_win.score/main_win.total * 100,"%")

def show_question():
    AnsGroupBox.hide()
    GroupBox.show()
    answer5.setText("Ответить")
    ButtonGroup.setExclusive(False)
    answer1.setChecked(False)
    answer2.setChecked(False)
    answer3.setChecked(False)
    answer4.setChecked(False)
    ButtonGroup.setExclusive(True)

def start_test():
    if answer5.text() == "Ответить":
        show_result()
    else:
        show_question()

spisok = [answer1, answer2, answer3, answer4]

def ask(quest):
    shuffle(spisok)
    spisok[0].setText(quest.right_answer)
    spisok[1].setText(quest.wrong1)
    spisok[2].setText(quest.wrong2)
    spisok[3].setText(quest.wrong3)
    question.setText(quest.next_question)
    number2.setText(quest.right_answer)
    show_question()

def next_question():
    main_win.total += 1
    main_win.count += 1
    if main_win.count == len(slovar):
        main_win.count = 0
    vopros = slovar[main_win.count]
    ask(vopros)


def show_correct(res):
    number1.setText(res)
    show_result()
    
def check_answer():
    if spisok[0].isChecked():
        main_win.score += 1
        show_correct("Правильно")
    else:
        if spisok[1].isChecked() or spisok[2].isChecked() or spisok[3].isChecked():
            show_correct("Неправильно")

def click_ON():
    if answer5.text() == "Ответить":
        check_answer()
    else:
        next_question() 

q = Question("Какой национальности не существует?", "Смурфы", "Энцы", "Чулымцы", "Алеуты")
q2 = Question("Какой национальный язык в Германии?", "Немецкий", "Английский", "Бразильский", "Русский")
q3 = Question("Сколько языков существует в мире?", "7159", "8534", "6512", "4560")
q4 = Question("Сколько народов проживает в России?", "190", "200", "250", "310")
q5 = Question("Какая система баллов оценивания в России?", "Пятибалльная", "Десятибалльная", "Двенадцатибалльная", "Пятнадцатибалльная")
q6 = Question("Что изучает География?", "Страны всего мира", "Строение всего живого", "Счёт цифр", "Физиология")
q7 = Question("Столица США?", "Вашингтон", "Чикаго", "Нью-Йорк", "Техас")
q8 = Question("Что изучает наука Физиология?", "Строения и процессы живых существ", "Страны всего мира", "Ноты", "Счёт цифр")
q9 = Question("Что из всего перечисленного не является планетой?", "Барабан", "Земля", "Плутон", "Марс")
q10 = Question("Зачем нам нужно учиться??", "Чтобы развиваться и познавать новое", "Не знаю", "Незачем", "По-приколу")


slovar = []
slovar.append(q)
slovar.append(q2)
slovar.append(q3)
slovar.append(q4)
slovar.append(q5)
slovar.append(q6)
slovar.append(q7)
slovar.append(q8)
slovar.append(q9)
slovar.append(q10)

shuffle(slovar)


answer5.clicked.connect(click_ON)

AnsGroupBox.hide()
GroupBox.show()

main_win.show()
app.exec()
