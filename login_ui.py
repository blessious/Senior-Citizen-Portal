# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)
import resources_rc
import resources_rc
import resources_rc

class Ui_Login(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(368, 367)
        Form.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, \n"
"    stop:0 rgba(200, 230, 255, 255), stop:1 rgba(255, 255, 255, 255));\n"
"")
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(300, 20, 61, 61))
        self.label.setStyleSheet(u"background: none;")
        self.label.setPixmap(QPixmap(u":/icon/icons/100.png"))
        self.label.setScaledContents(True)
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(40, 40, 261, 31))
        font = QFont()
        font.setFamilies([u"Solomon Sans Black"])
        font.setPointSize(16)
        font.setBold(True)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet(u"background: none;\n"
"color: rgb(11, 42, 122);")
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(40, 80, 241, 31))
        font1 = QFont()
        font1.setFamilies([u"Poppins"])
        font1.setPointSize(11)
        font1.setBold(True)
        self.label_3.setFont(font1)
        self.label_3.setStyleSheet(u"background: none;\n"
"color: rgb(11, 42, 122);")
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(40, 150, 241, 31))
        self.label_4.setFont(font1)
        self.label_4.setStyleSheet(u"background: none;\n"
"color: rgb(11, 42, 122);")
        self.checkBox = QCheckBox(Form)
        self.checkBox.setObjectName(u"checkBox")
        self.checkBox.setGeometry(QRect(40, 220, 111, 20))
        font2 = QFont()
        font2.setFamilies([u"Solomon Sans Bold"])
        font2.setBold(True)
        self.checkBox.setFont(font2)
        self.checkBox.setStyleSheet(u"background: none;\n"
"color: rgb(11, 42, 122);")
        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(40, 250, 251, 31))
        font3 = QFont()
        font3.setFamilies([u"Solomon Sans Black"])
        font3.setBold(True)
        self.pushButton.setFont(font3)
        self.pushButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton.setStyleSheet(u"QPushButton{\n"
"color:white;\n"
"background-color: rgb(0, 89, 253);\n"
"border-radius: 8px;     \n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgb(25, 124, 253);\n"
"   background-color: rgb(25, 124, 253); \n"
"    color: white;                \n"
"}")
        self.lineEdit = QLineEdit(Form)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(40, 110, 251, 31))
        font4 = QFont()
        font4.setFamilies([u"Poppins"])
        font4.setPointSize(10)
        self.lineEdit.setFont(font4)
        self.lineEdit.setStyleSheet(u"background: transparent;\n"
"border: 2px solid rgb(0, 89, 253);\n"
"border-radius: 8px;     \n"
"padding: 2px;       \n"
" width: 0px;         \n"
" height: 0px;           \n"
"color: black;")
        self.lineEdit_2 = QLineEdit(Form)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setGeometry(QRect(40, 180, 251, 31))
        self.lineEdit_2.setFont(font4)
        self.lineEdit_2.setStyleSheet(u"background: transparent;\n"
"border: 2px solid rgb(0, 89, 253);\n"
"border-radius: 8px;     \n"
"padding: 2px;       \n"
" width: 0px;         \n"
" height: 0px;           \n"
"color: black;")
        self.lineEdit_2.setEchoMode(QLineEdit.EchoMode.Password)
        self.guest_btn = QPushButton(Form)
        self.guest_btn.setObjectName(u"guest_btn")
        self.guest_btn.setGeometry(QRect(40, 290, 251, 31))
        font5 = QFont()
        font5.setFamilies([u"Solomon Sans Bold"])
        font5.setPointSize(10)
        font5.setBold(True)
        font5.setUnderline(True)
        self.guest_btn.setFont(font5)
        self.guest_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.guest_btn.setStyleSheet(u"background: transparent;\n"
"border: transparent;\n"
"color: rgb(11, 42, 122);")

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Login", None))
        self.label.setText("")
        self.label_2.setText(QCoreApplication.translate("Form", u"Senior Citizens Portal", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Username", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Password", None))
        self.checkBox.setText(QCoreApplication.translate("Form", u"Remember me", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"Login", None))
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("Form", u"Enter username here", None))
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("Form", u"Enter password here", None))
        self.guest_btn.setText(QCoreApplication.translate("Form", u"Login as Guest?", None))
    # retranslateUi

