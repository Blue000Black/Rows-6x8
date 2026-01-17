from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QMainWindow, QApplication, QPushButton, QComboBox, QLabel, QMessageBox, QDialog
from PyQt6.QtWidgets import QColorDialog, QVBoxLayout, QLineEdit
from PyQt6.QtGui import QPainter, QColor
import sys
import os
import csv
from random import randint


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 6:
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
    if len(hex_color) == 3:
        r = int(hex_color[0] * 2, 16)
        g = int(hex_color[1] * 2, 16)
        b = int(hex_color[2] * 2, 16)
    return (r, g, b)


def rgb_to_hex(rgb):
    r, g, b = map(int, rgb)
    return "#{:02X}{:02X}{:02X}".format(r, g, b)


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(281, 300)
        font = QtGui.QFont()
        font.setPointSize(12)
        Dialog.setFont(font)
        self.plist = QtWidgets.QComboBox(parent=Dialog)
        self.plist.setGeometry(QtCore.QRect(130, 10, 141, 31))
        self.plist.setObjectName("plist")
        self.label = QtWidgets.QLabel(parent=Dialog)
        self.label.setGeometry(QtCore.QRect(10, 10, 121, 31))
        self.label.setObjectName("label")
        self.ok = QtWidgets.QPushButton(parent=Dialog)
        self.ok.setGeometry(QtCore.QRect(40, 260, 75, 23))
        self.ok.setObjectName("ok")
        self.cancel = QtWidgets.QPushButton(parent=Dialog)
        self.cancel.setGeometry(QtCore.QRect(130, 260, 75, 23))
        self.cancel.setObjectName("cancel")
        self.declist = QtWidgets.QComboBox(parent=Dialog)
        self.declist.setGeometry(QtCore.QRect(160, 60, 61, 31))
        self.declist.setObjectName("declist")
        self.label_2 = QtWidgets.QLabel(parent=Dialog)
        self.label_2.setGeometry(QtCore.QRect(10, 60, 151, 31))
        self.label_2.setObjectName("label_2")
        self.btncolor = QtWidgets.QPushButton(parent=Dialog)
        self.btncolor.setGeometry(QtCore.QRect(14, 102, 251, 151))
        self.btncolor.setObjectName("btncolor")
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.label.setText(_translate("Dialog", "Имя профиля:"))
        self.ok.setText(_translate("Dialog", "Ок"))
        self.cancel.setText(_translate("Dialog", "Отмена"))
        self.label_2.setText(_translate("Dialog", "Декорация фишки:"))
        self.btncolor.setText(_translate("Dialog", "Цвет фишки"))


class Ui_Rows_6x8(object):
    def setupUi(self, Rows_6x8):
        Rows_6x8.setObjectName("Rows_6x8")
        Rows_6x8.setGeometry(200, 30, 1130, 1000)
        font = QtGui.QFont()
        font.setPointSize(20)
        Rows_6x8.setFont(font)
        self.centralwidget = QtWidgets.QWidget(parent=Rows_6x8)
        self.centralwidget.setObjectName("centralwidget")
        self.btn_opt = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btn_opt.setGeometry(QtCore.QRect(900, 10, 201, 91))
        self.btn_opt.setObjectName("btn_opt")
        self.plist1 = QComboBox(parent=self.centralwidget)
        self.plist1.setGeometry(QtCore.QRect(10, 50, 221, 51))
        self.plist1.setObjectName("plist1")
        self.plist2 = QComboBox(parent=self.centralwidget)
        self.plist2.setGeometry(QtCore.QRect(240, 50, 221, 51))
        self.plist2.setObjectName("plist2")
        self.lcd1 = QtWidgets.QLCDNumber(parent=self.centralwidget)
        self.lcd1.setGeometry(QtCore.QRect(590, 30, 101, 71))
        self.lcd1.setObjectName("lcd1")
        self.lcd2 = QtWidgets.QLCDNumber(parent=self.centralwidget)
        self.lcd2.setGeometry(QtCore.QRect(750, 30, 101, 71))
        self.lcd2.setObjectName("lcd2")
        self.rbtn1 = QtWidgets.QRadioButton(parent=self.centralwidget)
        self.rbtn1.setGeometry(QtCore.QRect(180, 10, 41, 31))
        self.rbtn1.setObjectName("rbtn1")
        self.rbtn2 = QtWidgets.QRadioButton(parent=self.centralwidget)
        self.rbtn2.setGeometry(QtCore.QRect(420, 10, 41, 31))
        self.rbtn2.setObjectName("rbtn2")
        self.label = QtWidgets.QLabel(parent=self.centralwidget)
        self.label.setGeometry(QtCore.QRect(510, 30, 91, 61))
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(10, 10, 161, 31))
        self.label_2.setObjectName("label_2")
        self.lbl_cnt = QtWidgets.QLabel(parent=self.centralwidget)
        self.lbl_cnt.setGeometry(QtCore.QRect(710, 50, 31, 31))
        self.lbl_cnt.setObjectName("lbl_cnt")
        Rows_6x8.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(parent=Rows_6x8)
        self.statusbar.setObjectName("statusbar")
        Rows_6x8.setStatusBar(self.statusbar)
        self.lbl = QLabel(text='Выберете колонку, куда бросить фишку:', parent=self.centralwidget)
        self.lbl.setGeometry(10, 100, 600, 40)
        self.btn_row = [0] * 8
        for i in range(8):
            self.btn_row[i] = QPushButton(text='V', parent=self.centralwidget)
            self.btn_row[i].setGeometry(10 + i * 140, 140, 130, 40)
            self.btn_row[i].setObjectName(str(i))
        self.retranslateUi(Rows_6x8)
        QtCore.QMetaObject.connectSlotsByName(Rows_6x8)

    def retranslateUi(self, Rows_6x8):
        _translate = QtCore.QCoreApplication.translate
        Rows_6x8.setWindowTitle(_translate("Rows_6x8", 'Ряды 6x8'))
        self.btn_opt.setText(_translate("Rows_6x8", "Настройки"))
        self.rbtn1.setText(_translate("Rows_6x8", "V"))
        self.rbtn2.setText(_translate("Rows_6x8", "V"))
        self.label.setText(_translate("Rows_6x8", "Счёт:"))
        self.label_2.setText(_translate("Rows_6x8", "Чей ход:"))
        self.lbl_cnt.setText(_translate("Rows_6x8", "="))


class Settings(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Настройки')
        self.resize(200, 300)
        self.vl = QVBoxLayout()
        self.setLayout(self.vl)
        self.btnpass = QPushButton(self, text='Продолжить')
        self.btnpass.clicked.connect(self.close)
        self.vl.addWidget(self.btnpass)
        self.btnnewgame = QPushButton(self, text='Новая игра')
        self.vl.addWidget(self.btnnewgame)
        self.btnopen = QPushButton(self, text='Открыть игру')
        self.vl.addWidget(self.btnopen)
        self.btnnewprofile = QPushButton(self, text='Создать профиль')
        self.vl.addWidget(self.btnnewprofile)
        self.btnedit = QPushButton(self, text='Редактировать профиль')
        self.vl.addWidget(self.btnedit)
        self.btnexit = QPushButton(self, text='Выйти из игры')
        self.vl.addWidget(self.btnexit)


class ProfileEditor(QDialog, Ui_Dialog):
    def __init__(self, users):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle('Настройки фишек')
        self.cancel.clicked.connect(self.close)
        self.users = users
        self.color = (int(self.users[0][1]), int(self.users[0][2]), int(self.users[0][3]))
        self.decorations = [' ', '*', 'z', '+', 'x', 'o', '3', '4']
        self.names = list(i[0] for i in self.users)
        self.plist.addItems(self.names)
        self.plist.setCurrentIndex(0)
        self.plist.activated.connect(self.chosep)
        self.btncolor.clicked.connect(self.chosecolor)
        self.btncolor.setStyleSheet(f"background-color: {rgb_to_hex(self.color)}")
        self.declist.addItems(self.decorations)
        self.declist.setCurrentIndex(0)

    def chosep(self):
        self.color = (int(self.users[self.plist.currentIndex()][1]),
                      int(self.users[self.plist.currentIndex()][2]),
                      int(self.users[self.plist.currentIndex()][3]))
        self.btncolor.setStyleSheet(f"background-color: {rgb_to_hex(self.color)}")
        self.declist.setCurrentIndex(self.decorations.index(self.users[self.plist.currentIndex()][4]))

    def chosecolor(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.color = hex_to_rgb(color.name())
            self.btncolor.setStyleSheet(f"background-color: {color.name()}")


class MainWin(QMainWindow, Ui_Rows_6x8):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.plist1.activated.connect(self.chosep1)
        self.plist2.activated.connect(self.chosep2)
        self.rbtn1.toggled.connect(self.chosep_1)
        self.rbtn2.toggled.connect(self.chosep_2)
        self.btn_opt.clicked.connect(self.options)
        for i in range(len(self.btn_row)):
            self.btn_row[i].clicked.connect(self.throw_chip)
        self.start()

    def editp(self):
        r, g, b = map(int, self.ed.color)
        self.users[self.ed.plist.currentIndex()][1] = r
        self.users[self.ed.plist.currentIndex()][2] = g
        self.users[self.ed.plist.currentIndex()][3] = b
        self.users[self.ed.plist.currentIndex()][4] = self.ed.declist.currentText()
        self.ed.close()
        f = open('users.csv', 'w', newline='', encoding='utf8')
        writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        writer.writerow(
            ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
        for i in self.users:
            writer.writerow(i)
        f.close()
        for i in self.users:
            if i[0] == self.names[0]:
                self.dec[0] = i[4]
                self.col[0] = (int(i[1]), int(i[2]), int(i[3]))
            if i[0] == self.names[1]:
                self.dec[1] = i[4]
                self.col[1] = (int(i[1]), int(i[2]), int(i[3]))



    def editprofile(self):
        self.opt.close()
        self.ed = ProfileEditor(self.users)
        self.ed.ok.clicked.connect(self.editp)
        self.ed.exec()

    def createp(self):
        if ' ' in self.d.edit.text():
            mb = QMessageBox(text='В имени пользователя не должно быть пробелов!')
            mb.setWindowTitle('Ошибка в имени пользователя')
            mb.exec()
        else:
            name = self.d.edit.text()
            self.d.close()
            self.users.append([name, randint(0, 255), randint(0, 255), randint(0, 255),
                ' ', 0, 0, 0, 0, 'no'])
            self.plist1.addItem(name)
            self.plist2.addItem(name)
            f = open('users.csv', 'w', newline='', encoding='utf8')
            writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
            writer.writerow(
                ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
            for i in self.users:
                writer.writerow(i)
            f.close()

    def newprofile(self):
        self.d = QDialog()
        self.d.setWindowTitle('Создание профиля')
        self.d.resize(200, 150)
        self.d.lbl = QLabel(self.d, text='Имя профиля:')
        self.d.lbl.move(10, 10)
        self.d.edit = QLineEdit(self.d, text='Новый_пользователь')
        self.d.edit.move(10, 50)
        self.d.ok = QPushButton(self.d, text='Ок')
        self.d.ok.move(10, 90)
        self.d.ok.clicked.connect(self.createp)
        self.d.cancel = QPushButton(self.d, text='Отмена')
        self.d.cancel.move(90, 90)
        self.d.cancel.clicked.connect(self.d.close)
        self.d.exec()

    def open_(self):
        if self.started:
            self.d = QDialog()
            self.d.setWindowTitle('Новая игра')
            self.d.resize(230, 80)
            self.d.lbl = QLabel(self.d, text='Желаете сохранить текущую игру?')
            self.d.lbl.move(10, 10)
            self.d.yes = QPushButton(self.d, text='Да')
            self.d.yes.clicked.connect(self.save)
            self.d.yes.move(10, 50)
            self.d.no = QPushButton(self.d, text='Нет')
            self.d.no.clicked.connect(self.d.close)
            self.d.no.move(100, 50)
            self.d.exec()
        if (self.users[self.plist1.currentIndex()][9] == self.names[0] + ' ' + self.names[1] + '.txt' or
            self.users[self.plist1.currentIndex()][9] == self.names[1] + ' ' + self.names[0] + '.txt' or
            self.users[self.plist2.currentIndex()][9] == self.names[0] + ' ' + self.names[1] + '.txt' or
            self.users[self.plist2.currentIndex()][9] == self.names[1] + ' ' + self.names[0] + '.txt'):
            self.open_game()
        else:
            mb = QMessageBox(text='Между этими пользователями нет сохранённой игры!')
            mb.setWindowTitle('Ошибка при открытии игры')
            mb.exec()
    def new_game(self):
        self.opt.close()
        if self.started:
            self.d = QDialog()
            self.d.setWindowTitle('Новая игра')
            self.d.resize(230, 80)
            self.d.lbl = QLabel(self.d, text='Желаете сохранить текущую игру?')
            self.d.lbl.move(10, 10)
            self.d.yes = QPushButton(self.d, text='Да')
            self.d.yes.clicked.connect(self.save)
            self.d.yes.move(10, 50)
            self.d.no = QPushButton(self.d, text='Нет')
            self.d.no.clicked.connect(self.d.close)
            self.d.no.move(100, 50)
            self.d.exec()
        self.start()

    def options(self):
        self.opt = Settings()
        self.opt.btnnewgame.clicked.connect(self.new_game)
        self.opt.btnopen.clicked.connect(self.open_)
        self.opt.btnnewprofile.clicked.connect(self.newprofile)
        self.opt.btnedit.clicked.connect(self.editprofile)
        self.opt.btnexit.clicked.connect(self.close)
        self.opt.exec()

    def open_game(self):
        try:
            self.d.close()
        except Exception:
            pass
        try:
            self.opt.close()
        except Exception:
            pass
        try:
            f_ = open(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt', 'r', encoding='utf8')
        except Exception:
            f_ = open(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt', 'r', encoding='utf8')
        f = f_.readlines()
        f_.close()
        names = list(i[0] for i in self.users)
        self.names = f[0].split()
        self.plist1.setCurrentIndex(names.index(self.names[0]))
        self.plist2.setCurrentIndex(names.index(self.names[1]))
        self.score = list(map(int, f[1].split()))
        self.lcd1.display(str(self.score[0]))
        self.lcd2.display(str(self.score[1]))
        self.winner = int(f[2][0])
        self.p = int(f[2][2])
        if self.p == 1:
            self.rbtn1.setChecked(True)
        else:
            self.rbtn2.setChecked(True)
        for i in range(8):
            row = f[i + 3].split()
            b = True
            for j in range(6):
                if row[j] == '0':
                    b = False
                self.matrix[i][j] = int(row[j])
            if b:
                self.btn_row[i].hide()
        self.started = True

    def save(self):
        self.d.close()
        n1 = self.users[self.plist1.currentIndex()][9]
        n2 = self.users[self.plist2.currentIndex()][9]
        f = open(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt', 'w', encoding='utf8')
        game = f'{self.plist1.currentText()} {self.plist2.currentText()}\n'
        game += str(self.score[0]) + ' ' + str(self.score[1]) + '\n'
        game += str(self.winner) + ' ' + str(self.p) + '\n'
        for i in range(8):
            for j in range(6):
                game += str(self.matrix[i][j]) + ' '
            game = game[0:len(game) - 1] + '\n'
        game = game[0:len(game) - 1]
        f.write(game)
        f.close()
        self.users[self.plist1.currentIndex()][9] = f'{self.plist1.currentText()} {self.plist2.currentText()}.txt'
        self.users[self.plist2.currentIndex()][9] = f'{self.plist1.currentText()} {self.plist2.currentText()}.txt'
        f = open('users.csv', 'w', newline='', encoding='utf8')
        writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        writer.writerow(
            ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
        for i in self.users:
            writer.writerow(i)
        f.close()
        cnt1 = 0
        cnt2 = 0
        for i in self.users:
            if i[9] == n1:
                cnt1 += 1
            if i[9] == n2:
                cnt2 += 1
        if cnt1 == 0:
            os.remove(n1)
        if cnt2 == 0:
            os.remove(n2)

    def closeEvent(self, event):
        try:
            self.opt.close()
        except Exception:
            pass
        if self.started:
            self.d = QDialog()
            self.d.setWindowTitle('Закрытие программы')
            self.d.resize(230, 80)
            self.d.lbl = QLabel(self.d, text='Желаете сохранить текущую игру?')
            self.d.lbl.move(10, 10)
            self.d.yes = QPushButton(self.d, text='Да')
            self.d.yes.clicked.connect(self.save)
            self.d.yes.move(10, 50)
            self.d.no = QPushButton(self.d, text='Нет')
            self.d.no.clicked.connect(self.d.close)
            self.d.no.move(100, 50)
            self.d.exec()
    def n_r(self):
        if self.winner == 2 and self.score[0] < 5 and self.score[1] < 5:
            self.p = 2
            self.rbtn2.setChecked(True)
        if self.winner == 1 and self.score[0] < 5 and self.score[1] < 5:
            self.p = 1
            self.rbtn1.setChecked(True)
        self.matrix = [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
        ]
        for i in range(8):
            self.btn_row[i].show()
    def new_round(self, winner, res):
        self.winner = winner
        if self.winner == 1:
            self.score[0] += res - 3
            self.lcd1.display(str(self.score[0]))
            if self.score[0] < 5:
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist1.currentText()} с победой в раунде!
Заработано очков за раунд: {res - 3}''')
                mb.setWindowTitle('Конец раунда')
                mb.accepted.connect(self.n_r)
                mb.exec()
            elif self.score[0] == 5:
                for i in range(8):
                    self.btn_row[i].hide()
                self.users[self.plist1.currentIndex()][5] += 1
                self.users[self.plist1.currentIndex()][8] += 1
                self.users[self.plist2.currentIndex()][6] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist1.currentText()} с победой в игре!
Заработано очков за раунд: {res - 3}
Колличество побед игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][5]}
Серия побед игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][8]}
Колличество поражений игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][6]}''')
                mb.setWindowTitle('Конец игры')
                mb.accepted.connect(self.start)
                mb.exec()
            else:
                for i in range(8):
                    self.btn_row[i].hide()
                self.users[self.plist1.currentIndex()][5] += 1
                self.users[self.plist1.currentIndex()][8] += 1
                self.users[self.plist2.currentIndex()][6] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist1.currentText()} с блестящей победой в игре!
Заработано очков за раунд: {res - 3}
Колличество побед игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][5]}
Серия побед игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][8]}
Колличество поражений игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][6]}''')
                mb.setWindowTitle('Конец игры')
                mb.accepted.connect(self.start)
                mb.exec()
        elif self.winner == 2:
            self.score[1] += res - 3
            self.lcd2.display(str(self.score[1]))
            if self.score[1] < 5:
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist2.currentText()} с победой в раунде!
Заработано очков за раунд: {res - 3}''')
                mb.setWindowTitle('Конец раунда')
                mb.accepted.connect(self.n_r)
                mb.exec()
            elif self.score[1] == 5:
                for i in range(8):
                    self.btn_row[i].hide()
                self.users[self.plist2.currentIndex()][5] += 1
                self.users[self.plist2.currentIndex()][8] += 1
                self.users[self.plist1.currentIndex()][6] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist2.currentText()} с победой в игре!
Заработано очков за раунд: {res - 4}
Колличество побед игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][5]}
Серия побед игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][8]}
Колличество поражений игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][6]}''')
                mb.setWindowTitle('Конец игры')
                mb.accepted.connect(self.start)
                mb.exec()
            else:
                for i in range(8):
                    self.btn_row[i].hide()
                self.users[self.plist2.currentIndex()][5] += 1
                self.users[self.plist2.currentIndex()][8] += 1
                self.users[self.plist1.currentIndex()][6] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist2.currentText()} с блестящей победой в игре!
Заработано очков за раунд: {res - 4}
Колличество побед игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][5]}
Серия побед игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][8]}
Колличество поражений игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][6]}''')
                mb.setWindowTitle('Конец игры')
                mb.accepted.connect(self.start)
                mb.exec()
        else:
            self.score[0] += 1
            self.score[1] += 1
            self.lcd1.display(self.score[0])
            self.lcd2.display(self.score[1])
            if self.score[0] < 5 and self.score[1] < 5:
                mb = QMessageBox(text=f'''Ничья!\nОба игрока получают по очку за раунд.''')
                mb.setWindowTitle('Ничья в раунде')
                mb.accepted.connect(self.n_r)
                mb.exec()
            elif self.score[0] == 5 and self.score[1] < 5:
                for i in range(8):
                    self.btn_row[i].hide()
                self.users[self.plist1.currentIndex()][5] += 1
                self.users[self.plist1.currentIndex()][8] += 1
                self.users[self.plist2.currentIndex()][6] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist1.currentText()} с победой в игре!
Заработано очков за раунд: 1
Колличество побед игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][5]}
Серия побед игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][8]}
Колличество поражений игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][6]}''')
                mb.setWindowTitle('Конец игры')
                mb.accepted.connect(self.start)
                mb.exec()
            elif self.score[1] == 5 and self.score[2] < 5:
                for i in range(8):
                    self.btn_row[i].hide()
                self.users[self.plist2.currentIndex()][5] += 1
                self.users[self.plist2.currentIndex()][8] += 1
                self.users[self.plist1.currentIndex()][6] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist2.currentText()} с победой в игре!
Заработано очков за раунд: 1
Колличество побед игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][5]}
Серия побед игрока {self.plist2.currentText()}: {self.users[self.plist2.currentIndex()][8]}
Колличество поражений игрока {self.plist1.currentText()}: {self.users[self.plist1.currentIndex()][6]}''')
                mb.setWindowTitle('Конец игры')
                mb.accepted.connect(self.start)
                mb.exec()
            else:
                self.users[self.plist2.currentIndex()][7] += 1
                self.users[self.plist1.currentIndex()][7] += 1
                f = open('users.csv', 'w', newline='', encoding='utf8')
                writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(
                    ['name', 'r', 'g', 'b', 'decoration', 'victories', 'defeats', 'draws', 'winstreak', 'last_game'])
                for i in self.users:
                    writer.writerow(i)
                f.close()
                try:
                    os.remove(f'{self.plist1.currentText()} {self.plist2.currentText()}.txt')
                except Exception:
                    pass
                try:
                    os.remove(f'{self.plist2.currentText()} {self.plist1.currentText()}.txt')
                except Exception:
                    pass
                mb = QMessageBox(text=f'''Поздравляем игрока {self.plist2.currentText()} с победой в игре!
Оба игрока получают по очку за раунд.
Колличество ничей игрока {self.plist2.currentText()}: {self.users[self.plist1.currentIndex()][7]}
Колличество ничей игрока {self.plist1.currentText()}: {self.users[self.plist2.currentIndex()][7]}''')
                mb.setWindowTitle('Ничья в игре')
                mb.accepted.connect(self.start)
                mb.exec()

    def check_end(self, i, j):
        if j == 0:
            self.btn_row[i].hide()
        self.winner = 0
        res = 0
        draw = True
        for x in range(8):
            for y in range(6):
                if self.matrix[x][y] == 0:
                    draw = False
                    break
                    break
        # |
        m = 1
        pred = 0
        for l in range(-3, 4):
            if 0 <= j + l < 6:
                if self.matrix[i][j + l] == pred and self.matrix[i][j + l] != 0:
                    m += 1
                else:
                    if m > 3 and res < m:
                        res = m
                        self.winner = pred
                        break
                    else:
                        m = 1
                        pred = self.matrix[i][j + l]
        if m > 3 and res < m:
            res = m
            self.winner = pred
        # -
        m = 1
        pred = 0
        for l in range(-3, 4):
            if 0 <= i + l < 8:
                if self.matrix[i + l][j] == pred and self.matrix[i + l][j] != 0:
                    m += 1
                else:
                    if m > 3 and res < m:
                        res = m
                        self.winner = pred
                        break
                    else:
                        m = 1
                        pred = self.matrix[i + l][j]
        if m > 3 and res < m:
            res = m
            self.winner = pred
        # \
        pred = 0
        m = 0
        for l in range(-5, 6):
            if 0 <= i + l < 8 and 0 <= j + l < 6:
                if self.matrix[i + l][j + l] != 0 and self.matrix[i + l][j + l] == pred:
                    m += 1
                else:
                    if m > 3 and res < m:
                        res = m
                        self.winner = pred
                        break
                    else:
                        m = 1
                        pred = self.matrix[i + l][j + l]
        if m > 3 and res < m:
            res = m
            self.winner = pred
        # /
        m = 0
        pred = 0
        for l in range(-5, 6):
            if 0 <= i + l < 8 and 0 <= j - l < 6:
                if self.matrix[i + l][j - l] != 0 and self.matrix[i + l][j - l] == pred:
                    m += 1
                else:
                    if m > 3 and res < m:
                        res = m
                        self.winner = pred
                        break
                    else:
                        m = 1
                        pred = self.matrix[i + l][j - l]
        if m > 3 and res < m:
            res = m
            self.winner = pred
        if not draw:
            if self.winner != 0 and res > 3:
                self.new_round(self.winner, res)
        else:
            self.new_round(self.winner, res)

    def start(self):
        f = open('users.csv', encoding='utf8')
        reader = csv.reader(f, delimiter=',', quotechar='"')
        self.users = list(row for index, row in enumerate(reader) if index > 0)
        for i in range(len(self.users)):
            self.users[i] = [self.users[i][0], int(self.users[i][1]), int(self.users[i][2]), int(self.users[i][3]),
                self.users[i][4], int(self.users[i][5]), int(self.users[i][6]), int(self.users[i][7]),
                int(self.users[i][8]), self.users[i][9]]
        f.close()
        names = list(i[0] for i in self.users)
        self.plist1.clear()
        self.plist2.clear()
        self.plist1.addItems(names)
        self.plist2.addItems(names)
        self.plist1.setCurrentIndex(2)
        self.plist2.setCurrentIndex(0)
        for i in range(len(self.btn_row)):
            self.btn_row[i].show()
        self.matrix = [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
        ]
        self.dec = [' ', ' ']
        self.col = [(0, 0, 255), (255, 0, 0)]
        self.names = ['Blue', 'Red']
        self.started = True
        self.p = 1
        self.rbtn1.setChecked(True)
        self.score = [0, 0]
        self.lcd1.display('0')
        self.lcd2.display('0')
        self.started = False

    def throw_chip(self):
        i = int(self.sender().objectName())
        if self.started:
            x = 0
            while x < 6:
                if self.matrix[i][x] != 0:
                    self.matrix[i][x - 1] = self.p
                    self.check_end(i, x - 1)
                    break
                x += 1
            if x == 6:
                self.matrix[i][5] = self.p
                self.check_end(i, 5)
            if self.p == 1:
                self.p = 2
                self.rbtn2.setChecked(True)
            else:
                self.p = 1
                self.rbtn1.setChecked(True)
        else:
            if self.plist1.currentText() != self.plist2.currentText():
                self.started = True
                if self.p == 1:
                    self.matrix[i][5] = 1
                    self.p = 2
                    self.rbtn2.setChecked(True)
                else:
                    self.matrix[i][5] = 2
                    self.p = 1
                    self.rbtn1.setChecked(True)
            else:
                mb = QMessageBox(text='Выберите разных пользователей, чтобы начать игру!')
                mb.setWindowTitle('Ошибка выбора пользователей:')
                mb.exec()

    def chosep_1(self):
        if not self.started:
            self.p = 1
        else:
            if self.p == 2:
                self.rbtn2.setChecked(True)
            else:
                self.rbtn1.setChecked(True)

    def chosep_2(self):
        if not self.started:
            self.p = 2
        else:
            if self.p == 1:
                self.rbtn1.setChecked(True)
            else:
                self.rbtn2.setChecked(True)

    def chosep1(self):
        if not self.started:
            self.names[0] = self.plist1.currentText()
            for i in self.users:
                if i[0] == self.names[0]:
                    self.dec[0] = i[4]
                    self.col[0] = (int(i[1]), int(i[2]), int(i[3]))
                    break
            if (self.users[self.plist1.currentIndex()][9] == self.names[0] + ' ' + self.names[1] + '.txt' or
                self.users[self.plist1.currentIndex()][9] == self.names[1] + ' ' + self.names[0] + '.txt' or
                self.users[self.plist2.currentIndex()][9] == self.names[0] + ' ' + self.names[1] + '.txt' or
                self.users[self.plist2.currentIndex()][9] == self.names[1] + ' ' + self.names[0] + '.txt'):
                self.d = QDialog()
                self.d.setWindowTitle('Смена игрока')
                self.d.resize(260, 80)
                self.d.lbl = QLabel(self.d, text='Желаете открыть сохранённую игру?')
                self.d.lbl.move(10, 10)
                self.d.yes = QPushButton(self.d, text='Да')
                self.d.yes.clicked.connect(self.open_game)
                self.d.yes.move(10, 50)
                self.d.no = QPushButton(self.d, text='Нет')
                self.d.no.clicked.connect(self.d.close)
                self.d.no.move(100, 50)
                self.d.exec()
        else:
            for i in range(len(self.users)):
                if self.users[i][0] == self.names[0]:
                    self.plist1.setCurrentIndex(i)

    def chosep2(self):
        if not self.started:
            self.names[1] = self.plist2.currentText()
            for i in self.users:
                if i[0] == self.names[1]:
                    self.dec[1] = i[4]
                    self.col[1] = (int(i[1]), int(i[2]), int(i[3]))
                    break
            if (self.users[self.plist1.currentIndex()][9] == self.names[0] + ' ' + self.names[1] + '.txt' or
                self.users[self.plist1.currentIndex()][9] == self.names[1] + ' ' + self.names[0] + '.txt' or
                self.users[self.plist2.currentIndex()][9] == self.names[0] + ' ' + self.names[1] + '.txt' or
                self.users[self.plist2.currentIndex()][9] == self.names[1] + ' ' + self.names[0] + '.txt'):
                self.d = QDialog()
                self.d.setWindowTitle('Смена игрока')
                self.d.resize(260, 80)
                self.d.lbl = QLabel(self.d, text='Желаете открыть сохранённую игру?')
                self.d.lbl.move(10, 10)
                self.d.yes = QPushButton(self.d, text='Да')
                self.d.yes.clicked.connect(self.open_game)
                self.d.yes.move(10, 50)
                self.d.no = QPushButton(self.d, text='Нет')
                self.d.no.clicked.connect(self.d.close)
                self.d.no.move(100, 50)
                self.d.exec()
        else:
            for i in range(len(self.users)):
                if self.users[i][0] == self.names[1]:
                    self.plist2.setCurrentIndex(i)

    def paintEvent(self, event):
        qp = QPainter()
        qp.begin(self)
        qp.setBrush(QColor(100, 100, 100))
        qp.drawRect(10, 190, 1110, 800)
        for i in range(8):
            for j in range(6):
                self.drawChip(20 + 139 * i, 200 + 130 * j, self.matrix[i][j], qp)
        qp.end()
        self.update()

    def drawChip(self, x, y, p, qp):
        if p == 0:
            qp.setBrush(QColor(200, 200, 200))
            qp.drawEllipse(x, y, 120, 120)
        else:
            qp.setBrush(QColor(*self.col[p - 1]))
            qp.drawEllipse(x, y, 120, 120)
            if self.dec[p - 1] != ' ':
                pass


import traceback
def excepthook(exc_type, exc_value, exc_tb):
    tb = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
    print("Oбнаружена ошибка !:", tb)
sys.excepthook = excepthook


if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWin()
    win.show()
    sys.exit(app.exec())