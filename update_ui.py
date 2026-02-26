# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'update_info.ui'
##
## Created by: Qt User Interface Compiler version 6.7.3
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QDialog, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QWidget)
import resources_rc

class Ui_update_dialog(object):
    def setupUi(self, senior_dialog):
        if not senior_dialog.objectName():
            senior_dialog.setObjectName(u"senior_dialog")
        senior_dialog.resize(558, 723)
        senior_dialog.setStyleSheet(u"QDialog{\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgb(255, 250, 216), stop:1 rgba(255, 255, 255, 255));\n"
"\n"
"}\n"
"QLineEdit{\n"
"	border: 2px solid gray;\n"
"	color: black;\n"
"	border-radius: 8px;\n"
"}\n"
"\n"
"QLabel {\n"
"	color: black;\n"
"}")
        self.label = QLabel(senior_dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(20, 30, 421, 41))
        font = QFont()
        font.setFamilies([u"Poppins"])
        font.setPointSize(22)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet(u"color: white;\n"
"background-color: none;")
        self.cancel_btn = QPushButton(senior_dialog)
        self.cancel_btn.setObjectName(u"cancel_btn")
        self.cancel_btn.setGeometry(QRect(410, 670, 101, 41))
        font1 = QFont()
        font1.setFamilies([u"Poppins"])
        font1.setPointSize(10)
        font1.setBold(True)
        self.cancel_btn.setFont(font1)
        self.cancel_btn.setStyleSheet(u"QPushButton {\n"
"    background-color: #B0B0B0;  \n"
"    color: white;            \n"
"    border: 1px solid #A0A0A0; \n"
"    border-radius: 8px;     \n"
"    padding: 10px;            \n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #9E9E9E; \n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #8C8C8C; \n"
"}\n"
"")
        icon = QIcon()
        icon.addFile(u":/icon/icons/cancel_red.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.cancel_btn.setIcon(icon)
        self.cancel_btn.setIconSize(QSize(20, 25))
        self.label_17 = QLabel(senior_dialog)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setGeometry(QRect(20, 410, 91, 28))
        font2 = QFont()
        font2.setFamilies([u"Poppins"])
        font2.setPointSize(12)
        font2.setBold(True)
        self.label_17.setFont(font2)
        self.label_17.setStyleSheet(u"background-color: none;")
        self.comboBox = QComboBox(senior_dialog)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(10, 440, 61, 31))
        font3 = QFont()
        font3.setFamilies([u"Poppins"])
        font3.setPointSize(10)
        self.comboBox.setFont(font3)
        self.comboBox.setStyleSheet(u"#comboBox {\n"
"    color: black;\n"
"    border: 2px solid gray;\n"
"    border-radius: 8px;	\n"
"background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"#comboBox::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Optional: background color for selected item */\n"
"    selection-color: black; /* Optional: text color for selected item */\n"
"}\n"
"")
        self.label_7 = QLabel(senior_dialog)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(280, 330, 72, 23))
        self.label_7.setFont(font2)
        self.label_7.setStyleSheet(u"background-color: none;")
        self.label_8 = QLabel(senior_dialog)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(410, 330, 71, 21))
        self.label_8.setFont(font2)
        self.label_8.setStyleSheet(u"background-color: none;")
        self.comboBox_status = QComboBox(senior_dialog)
        self.comboBox_status.addItem("")
        self.comboBox_status.addItem("")
        self.comboBox_status.addItem("")
        self.comboBox_status.setObjectName(u"comboBox_status")
        self.comboBox_status.setGeometry(QRect(400, 360, 121, 31))
        self.comboBox_status.setMinimumSize(QSize(111, 31))
        self.comboBox_status.setFont(font3)
        self.comboBox_status.setStyleSheet(u"#comboBox_status {\n"
"    color: black;\n"
"    border: 2px solid gray;\n"
"    border-radius: 8px;	\n"
"background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"#comboBox_status::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_status::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox_status:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_status QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Optional: background color for selected item */\n"
"    selection-color: black; /* Optional: text color for selected item */\n"
"}\n"
"")
        self.comboBox_gender = QComboBox(senior_dialog)
        self.comboBox_gender.addItem("")
        self.comboBox_gender.addItem("")
        self.comboBox_gender.setObjectName(u"comboBox_gender")
        self.comboBox_gender.setGeometry(QRect(120, 440, 81, 31))
        self.comboBox_gender.setFont(font3)
        self.comboBox_gender.setStyleSheet(u"#comboBox_gender {\n"
"    color: black;\n"
"    border: 2px solid gray;\n"
"    border-radius: 8px;	\n"
"background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"#comboBox_gender::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_gender::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox_gender:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_gender QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Optional: background color for selected item */\n"
"    selection-color: black; /* Optional: text color for selected item */\n"
"}\n"
"")
        self.label_18 = QLabel(senior_dialog)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setGeometry(QRect(120, 410, 61, 28))
        self.label_18.setFont(font2)
        self.label_18.setStyleSheet(u"background-color: none;")
        self.dateEdit = QDateEdit(senior_dialog)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(280, 360, 115, 32))
        self.dateEdit.setMinimumSize(QSize(115, 32))
        self.dateEdit.setMaximumSize(QSize(115, 32))
        font4 = QFont()
        font4.setFamilies([u"Poppins"])
        self.dateEdit.setFont(font4)
        self.dateEdit.setStyleSheet(u"/* General background and border styling */\n"
"QDateEdit {\n"
"    background-color: rgb(245, 245, 245);\n"
"    border: 2px solid rgb(172, 172, 172);\n"
"    color: black;\n"
"    border-radius: 8px;\n"
"    padding: 2px; /* Optional: Adds some padding inside the border */\n"
"background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* Style for the dropdown calendar part of QDateEdit */\n"
"QDateEdit QCalendarWidget {\n"
"    background-color: rgb(245, 245, 245);\n"
"    border: 2px solid rgb(172, 172, 172);\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QDateEdit QCalendarWidget QAbstractItemView {\n"
"    selection-background-color: rgb(172, 172, 172);\n"
"    selection-color: black;\n"
"}\n"
"\n"
"/* Style for the calendar popup header (including month and year) */\n"
"QDateEdit QCalendarWidget QWidget {\n"
"    color: black; /* Ensures that the text (month and year) is black */\n"
"    background-color: rgb(245, 245, 245); /* Background color */\n"
"    border: none; /* Optional: Removes border if needed */\n"
""
                        "}\n"
"\n"
"/* Custom styling for the drop-down button and arrow */\n"
"QDateEdit::drop-down {\n"
"    border: 0px;\n"
"}\n"
"\n"
"QDateEdit::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png); /* Path to the custom down arrow icon */\n"
"    width: 13px; /* Width of the down arrow */\n"
"    height: 13px; /* Height of the down arrow */\n"
"    margin-right: 15px; /* Margin to the right of the down arrow */\n"
"}\n"
"\n"
"/* Styling when the QDateEdit is pressed */\n"
"QDateEdit:pressed {\n"
"    border: 4px solid #c2dbfe; /* Thicker border when pressed */\n"
"}\n"
"\n"
"/* Styling for the items in the drop-down list */\n"
"QDateEdit QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Background color for selected item */\n"
"    selection-color: black; /* Text color for selected item */\n"
"}\n"
"")
        self.dateEdit.setCalendarPopup(True)
        self.checkBox_socialpension = QCheckBox(senior_dialog)
        self.checkBox_socialpension.setObjectName(u"checkBox_socialpension")
        self.checkBox_socialpension.setGeometry(QRect(380, 440, 146, 27))
        self.checkBox_socialpension.setFont(font2)
        self.checkBox_socialpension.setStyleSheet(u"color: rgb(25, 25, 25);\n"
"background-color: none;")
        self.checkBox_gsis = QCheckBox(senior_dialog)
        self.checkBox_gsis.setObjectName(u"checkBox_gsis")
        self.checkBox_gsis.setGeometry(QRect(300, 440, 63, 27))
        self.checkBox_gsis.setFont(font2)
        self.checkBox_gsis.setStyleSheet(u"\n"
"background-color: none; color: rgb(25, 25, 25);")
        self.checkBox_sss = QCheckBox(senior_dialog)
        self.checkBox_sss.setObjectName(u"checkBox_sss")
        self.checkBox_sss.setGeometry(QRect(220, 440, 56, 27))
        self.checkBox_sss.setFont(font2)
        self.checkBox_sss.setStyleSheet(u"color: rgb(25, 25, 25);\n"
"background-color: none;")
        self.id_pic_frame = QLabel(senior_dialog)
        self.id_pic_frame.setObjectName(u"id_pic_frame")
        self.id_pic_frame.setGeometry(QRect(460, 10, 81, 81))
        self.id_pic_frame.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border: 1px solid black;")
        self.id_pic_frame.setPixmap(QPixmap(u":/icon/icons/blank_id.png"))
        self.id_pic_frame.setScaledContents(True)
        self.id_pic_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.upload_id = QPushButton(senior_dialog)
        self.upload_id.setObjectName(u"upload_id")
        self.upload_id.setGeometry(QRect(370, 60, 81, 31))
        font5 = QFont()
        font5.setFamilies([u"Poppins"])
        font5.setPointSize(9)
        font5.setBold(False)
        self.upload_id.setFont(font5)
        self.upload_id.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #007BFF; /* Blue background color */\n"
"    color: #ffffff;           /* White font color */\n"
"    padding: 5px;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Darker blue background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004085; /* Even darker blue background when pressed */\n"
"}\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/icon/icons/search_outline.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.upload_id.setIcon(icon1)
        self.upload_id.setIconSize(QSize(20, 20))
        self.thumb_frame = QLabel(senior_dialog)
        self.thumb_frame.setObjectName(u"thumb_frame")
        self.thumb_frame.setGeometry(QRect(320, 520, 91, 101))
        self.thumb_frame.setStyleSheet(u"background-color: none;\n"
"\n"
"    color: black;\n"
"	border: 2px solid rgb(172, 172, 172);\n"
"    border-radius: 8px;	\n"
"")
        self.thumb_frame.setPixmap(QPixmap(u":/icon/icons/thumb.png"))
        self.thumb_frame.setScaledContents(True)
        self.thumb_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.signature_frame = QLabel(senior_dialog)
        self.signature_frame.setObjectName(u"signature_frame")
        self.signature_frame.setGeometry(QRect(100, 520, 181, 101))
        self.signature_frame.setStyleSheet(u"background-color: none;\n"
"\n"
"    color: black;\n"
"	border: 2px solid rgb(172, 172, 172);\n"
"    border-radius: 8px;	\n"
"")
        self.signature_frame.setPixmap(QPixmap(u":/icon/icons/signature.png"))
        self.signature_frame.setScaledContents(False)
        self.signature_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.add_thumb = QPushButton(senior_dialog)
        self.add_thumb.setObjectName(u"add_thumb")
        self.add_thumb.setGeometry(QRect(330, 630, 81, 31))
        self.add_thumb.setFont(font5)
        self.add_thumb.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #007BFF; /* Blue background color */\n"
"    color: #ffffff;           /* White font color */\n"
"    padding: 5px;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Darker blue background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004085; /* Even darker blue background when pressed */\n"
"}\n"
"")
        self.add_thumb.setIcon(icon1)
        self.add_thumb.setIconSize(QSize(20, 20))
        self.label_20 = QLabel(senior_dialog)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setGeometry(QRect(310, 490, 111, 28))
        self.label_20.setFont(font2)
        self.label_20.setStyleSheet(u"color: rgb(25, 25, 25);\n"
"background-color: none;")
        self.upload_sign = QPushButton(senior_dialog)
        self.upload_sign.setObjectName(u"upload_sign")
        self.upload_sign.setGeometry(QRect(200, 630, 81, 31))
        self.upload_sign.setFont(font5)
        self.upload_sign.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #007BFF; /* Blue background color */\n"
"    color: #ffffff;           /* White font color */\n"
"    padding: 5px;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Darker blue background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004085; /* Even darker blue background when pressed */\n"
"}\n"
"")
        self.upload_sign.setIcon(icon1)
        self.upload_sign.setIconSize(QSize(20, 20))
        self.label_19 = QLabel(senior_dialog)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setGeometry(QRect(100, 490, 91, 28))
        self.label_19.setFont(font2)
        self.label_19.setStyleSheet(u"color: rgb(25, 25, 25);\n"
"background-color: none;")
        self.label_2 = QLabel(senior_dialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(0, -5, 561, 101))
        self.label_2.setStyleSheet(u"background-color: rgb(255, 158, 0)")
        self.label_9 = QLabel(senior_dialog)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(10, 170, 259, 23))
        self.label_9.setMinimumSize(QSize(259, 23))
        self.label_9.setMaximumSize(QSize(259, 23))
        self.label_9.setFont(font2)
        self.label_9.setStyleSheet(u"background-color: none;")
        self.lineEdit_lastname = QLineEdit(senior_dialog)
        self.lineEdit_lastname.setObjectName(u"lineEdit_lastname")
        self.lineEdit_lastname.setGeometry(QRect(10, 199, 259, 35))
        self.lineEdit_lastname.setMinimumSize(QSize(259, 35))
        self.lineEdit_lastname.setMaximumSize(QSize(259, 35))
        self.lineEdit_lastname.setFont(font3)
        self.lineEdit_lastname.setStyleSheet(u"background-color: none;\n"
"background-color: rgb(255, 255, 255);")
        self.label_10 = QLabel(senior_dialog)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(280, 170, 259, 23))
        self.label_10.setMinimumSize(QSize(259, 23))
        self.label_10.setMaximumSize(QSize(259, 23))
        self.label_10.setFont(font2)
        self.label_10.setStyleSheet(u"background-color: none;")
        self.lineEdit_firstname = QLineEdit(senior_dialog)
        self.lineEdit_firstname.setObjectName(u"lineEdit_firstname")
        self.lineEdit_firstname.setGeometry(QRect(280, 200, 259, 35))
        self.lineEdit_firstname.setMinimumSize(QSize(259, 35))
        self.lineEdit_firstname.setMaximumSize(QSize(259, 35))
        self.lineEdit_firstname.setFont(font3)
        self.lineEdit_firstname.setStyleSheet(u"background-color: none;\n"
"background-color: rgb(255, 255, 255);")
        self.label_11 = QLabel(senior_dialog)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(10, 250, 259, 23))
        self.label_11.setMinimumSize(QSize(259, 23))
        self.label_11.setMaximumSize(QSize(259, 23))
        self.label_11.setFont(font2)
        self.label_11.setStyleSheet(u"background-color: none;")
        self.lineEdit_middlename = QLineEdit(senior_dialog)
        self.lineEdit_middlename.setObjectName(u"lineEdit_middlename")
        self.lineEdit_middlename.setGeometry(QRect(10, 280, 259, 35))
        self.lineEdit_middlename.setMinimumSize(QSize(259, 35))
        self.lineEdit_middlename.setMaximumSize(QSize(259, 35))
        self.lineEdit_middlename.setFont(font3)
        self.lineEdit_middlename.setStyleSheet(u"background-color: none;\n"
"background-color: rgb(255, 255, 255);")
        self.label_12 = QLabel(senior_dialog)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setGeometry(QRect(280, 246, 259, 23))
        self.label_12.setMinimumSize(QSize(259, 23))
        self.label_12.setMaximumSize(QSize(259, 23))
        self.label_12.setFont(font2)
        self.label_12.setStyleSheet(u"background-color: none;")
        self.lineEdit_suffix = QLineEdit(senior_dialog)
        self.lineEdit_suffix.setObjectName(u"lineEdit_suffix")
        self.lineEdit_suffix.setGeometry(QRect(280, 280, 259, 35))
        self.lineEdit_suffix.setMinimumSize(QSize(259, 35))
        self.lineEdit_suffix.setMaximumSize(QSize(259, 35))
        self.lineEdit_suffix.setFont(font3)
        self.lineEdit_suffix.setStyleSheet(u"background-color: none;\n"
"background-color: rgb(255, 255, 255);")
        self.comboBox_address = QComboBox(senior_dialog)
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.addItem("")
        self.comboBox_address.setObjectName(u"comboBox_address")
        self.comboBox_address.setGeometry(QRect(10, 361, 261, 32))
        self.comboBox_address.setMinimumSize(QSize(261, 32))
        self.comboBox_address.setMaximumSize(QSize(261, 32))
        font6 = QFont()
        font6.setFamilies([u"Poppins"])
        font6.setPointSize(10)
        font6.setBold(False)
        self.comboBox_address.setFont(font6)
        self.comboBox_address.setStyleSheet(u"#comboBox_address {\n"
"    border: 1px solid black;\n"
"    color: black;\n"
"	border: 2px solid gray;\n"
"    border-radius: 8px;	\n"
"background-color: none;\n"
"}\n"
"\n"
"#comboBox_address::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_address::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox_address:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Background color for selected item */\n"
"    selection-color: black; /* Text color for selected item */\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
""
                        "#comboBox_address QAbstractItemView QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar::add-line:vertical,\n"
"#comboBox_address QAbstractItemView QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar::add-page:vertical,\n"
"#comboBox_address QAbstractItemView QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar::add-line:horizontal,\n"
"#comboBox_address QA"
                        "bstractItemView QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_address QAbstractItemView QScrollBar::add-page:horizontal,\n"
"#comboBox_address QAbstractItemView QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"")
        self.label_13 = QLabel(senior_dialog)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(10, 330, 259, 23))
        self.label_13.setMinimumSize(QSize(259, 23))
        self.label_13.setMaximumSize(QSize(259, 23))
        self.label_13.setFont(font2)
        self.label_13.setStyleSheet(u"background-color: none;")
        self.update_btn = QPushButton(senior_dialog)
        self.update_btn.setObjectName(u"update_btn")
        self.update_btn.setGeometry(QRect(300, 670, 101, 41))
        self.update_btn.setFont(font1)
        self.update_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #28A745; /* Button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 8px;\n"
"	\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #218838; /* Darker background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #1E7E34; /* Background color when pressed */\n"
"}\n"
"")
        icon2 = QIcon()
        icon2.addFile(u":/icon/icons/sync.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.update_btn.setIcon(icon2)
        self.update_btn.setIconSize(QSize(25, 25))
        self.label_14 = QLabel(senior_dialog)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(10, 100, 259, 23))
        self.label_14.setMinimumSize(QSize(259, 23))
        self.label_14.setMaximumSize(QSize(259, 23))
        self.label_14.setFont(font2)
        self.label_14.setStyleSheet(u"background-color: none;")
        self.lineEdit_brgy_id = QLineEdit(senior_dialog)
        self.lineEdit_brgy_id.setObjectName(u"lineEdit_brgy_id")
        self.lineEdit_brgy_id.setGeometry(QRect(10, 130, 259, 35))
        self.lineEdit_brgy_id.setMinimumSize(QSize(259, 35))
        self.lineEdit_brgy_id.setMaximumSize(QSize(259, 35))
        self.lineEdit_brgy_id.setFont(font3)
        self.lineEdit_brgy_id.setStyleSheet(u"background-color: none;\n"
"background-color: rgb(255, 255, 255);")
        self.lineEdit_brgy_id.setReadOnly(True)
        self.label_2.raise_()
        self.label_9.raise_()
        self.lineEdit_lastname.raise_()
        self.label_10.raise_()
        self.lineEdit_firstname.raise_()
        self.label_11.raise_()
        self.lineEdit_middlename.raise_()
        self.label_12.raise_()
        self.lineEdit_suffix.raise_()
        self.comboBox_address.raise_()
        self.label_13.raise_()
        self.label.raise_()
        self.cancel_btn.raise_()
        self.label_17.raise_()
        self.comboBox.raise_()
        self.label_7.raise_()
        self.label_8.raise_()
        self.comboBox_status.raise_()
        self.comboBox_gender.raise_()
        self.label_18.raise_()
        self.dateEdit.raise_()
        self.checkBox_socialpension.raise_()
        self.checkBox_gsis.raise_()
        self.checkBox_sss.raise_()
        self.id_pic_frame.raise_()
        self.upload_id.raise_()
        self.thumb_frame.raise_()
        self.signature_frame.raise_()
        self.add_thumb.raise_()
        self.label_20.raise_()
        self.upload_sign.raise_()
        self.label_19.raise_()
        self.update_btn.raise_()
        self.label_14.raise_()
        self.lineEdit_brgy_id.raise_()

        self.retranslateUi(senior_dialog)

        QMetaObject.connectSlotsByName(senior_dialog)
    # setupUi

    def retranslateUi(self, senior_dialog):
        senior_dialog.setWindowTitle(QCoreApplication.translate("senior_dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("senior_dialog", u"Update Senior Details", None))
        self.cancel_btn.setText(QCoreApplication.translate("senior_dialog", u" Cancel", None))
        self.label_17.setText(QCoreApplication.translate("senior_dialog", u"Indigent", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("senior_dialog", u"Yes", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("senior_dialog", u"No", None))

        self.label_7.setText(QCoreApplication.translate("senior_dialog", u"Birthday", None))
        self.label_8.setText(QCoreApplication.translate("senior_dialog", u"Status", None))
        self.comboBox_status.setItemText(0, QCoreApplication.translate("senior_dialog", u"LIVING", None))
        self.comboBox_status.setItemText(1, QCoreApplication.translate("senior_dialog", u"DECEASED", None))
        self.comboBox_status.setItemText(2, QCoreApplication.translate("senior_dialog", u"TRANSFERRED", None))

        self.comboBox_gender.setItemText(0, QCoreApplication.translate("senior_dialog", u"Male", None))
        self.comboBox_gender.setItemText(1, QCoreApplication.translate("senior_dialog", u"Female", None))

        self.label_18.setText(QCoreApplication.translate("senior_dialog", u"Gender", None))
        self.checkBox_socialpension.setText(QCoreApplication.translate("senior_dialog", u"Social Pension", None))
        self.checkBox_gsis.setText(QCoreApplication.translate("senior_dialog", u"GSIS", None))
        self.checkBox_sss.setText(QCoreApplication.translate("senior_dialog", u"SSS", None))
        self.id_pic_frame.setText("")
        self.upload_id.setText(QCoreApplication.translate("senior_dialog", u"Upload", None))
        self.thumb_frame.setText("")
        self.signature_frame.setText("")
        self.add_thumb.setText(QCoreApplication.translate("senior_dialog", u"Upload", None))
        self.label_20.setText(QCoreApplication.translate("senior_dialog", u"Thumb Mark", None))
        self.upload_sign.setText(QCoreApplication.translate("senior_dialog", u"Upload", None))
        self.label_19.setText(QCoreApplication.translate("senior_dialog", u"Signature", None))
        self.label_2.setText("")
        self.label_9.setText(QCoreApplication.translate("senior_dialog", u"  Last name", None))
        self.lineEdit_lastname.setPlaceholderText(QCoreApplication.translate("senior_dialog", u"Enter last name", None))
        self.label_10.setText(QCoreApplication.translate("senior_dialog", u"  First name", None))
        self.lineEdit_firstname.setPlaceholderText(QCoreApplication.translate("senior_dialog", u"Enter first name", None))
        self.label_11.setText(QCoreApplication.translate("senior_dialog", u"  Middle name", None))
        self.lineEdit_middlename.setPlaceholderText(QCoreApplication.translate("senior_dialog", u"Enter middle name", None))
        self.label_12.setText(QCoreApplication.translate("senior_dialog", u"  Suffix", None))
        self.lineEdit_suffix.setPlaceholderText(QCoreApplication.translate("senior_dialog", u"Enter suffix", None))
        self.comboBox_address.setItemText(0, QCoreApplication.translate("senior_dialog", u"Agot", None))
        self.comboBox_address.setItemText(1, QCoreApplication.translate("senior_dialog", u"Agumaymayan", None))
        self.comboBox_address.setItemText(2, QCoreApplication.translate("senior_dialog", u"Amoingon", None))
        self.comboBox_address.setItemText(3, QCoreApplication.translate("senior_dialog", u"Apitong", None))
        self.comboBox_address.setItemText(4, QCoreApplication.translate("senior_dialog", u"Balagasan", None))
        self.comboBox_address.setItemText(5, QCoreApplication.translate("senior_dialog", u"Balaring", None))
        self.comboBox_address.setItemText(6, QCoreApplication.translate("senior_dialog", u"Balimbing", None))
        self.comboBox_address.setItemText(7, QCoreApplication.translate("senior_dialog", u"Balogo", None))
        self.comboBox_address.setItemText(8, QCoreApplication.translate("senior_dialog", u"Bamban", None))
        self.comboBox_address.setItemText(9, QCoreApplication.translate("senior_dialog", u"Bangbangalon", None))
        self.comboBox_address.setItemText(10, QCoreApplication.translate("senior_dialog", u"Bantad", None))
        self.comboBox_address.setItemText(11, QCoreApplication.translate("senior_dialog", u"Bantay", None))
        self.comboBox_address.setItemText(12, QCoreApplication.translate("senior_dialog", u"Bayuti", None))
        self.comboBox_address.setItemText(13, QCoreApplication.translate("senior_dialog", u"Binunga", None))
        self.comboBox_address.setItemText(14, QCoreApplication.translate("senior_dialog", u"Boi", None))
        self.comboBox_address.setItemText(15, QCoreApplication.translate("senior_dialog", u"Boton", None))
        self.comboBox_address.setItemText(16, QCoreApplication.translate("senior_dialog", u"Buliasnin", None))
        self.comboBox_address.setItemText(17, QCoreApplication.translate("senior_dialog", u"Bunganay", None))
        self.comboBox_address.setItemText(18, QCoreApplication.translate("senior_dialog", u"Caganhao", None))
        self.comboBox_address.setItemText(19, QCoreApplication.translate("senior_dialog", u"Canat", None))
        self.comboBox_address.setItemText(20, QCoreApplication.translate("senior_dialog", u"Catubugan", None))
        self.comboBox_address.setItemText(21, QCoreApplication.translate("senior_dialog", u"Cawit", None))
        self.comboBox_address.setItemText(22, QCoreApplication.translate("senior_dialog", u"Daig", None))
        self.comboBox_address.setItemText(23, QCoreApplication.translate("senior_dialog", u"Daypay", None))
        self.comboBox_address.setItemText(24, QCoreApplication.translate("senior_dialog", u"Duyay", None))
        self.comboBox_address.setItemText(25, QCoreApplication.translate("senior_dialog", u"Hinapulan", None))
        self.comboBox_address.setItemText(26, QCoreApplication.translate("senior_dialog", u"Ihatub", None))
        self.comboBox_address.setItemText(27, QCoreApplication.translate("senior_dialog", u"Isok ", None))
        self.comboBox_address.setItemText(28, QCoreApplication.translate("senior_dialog", u"Isok II Poblacion", None))
        self.comboBox_address.setItemText(29, QCoreApplication.translate("senior_dialog", u"Laylay", None))
        self.comboBox_address.setItemText(30, QCoreApplication.translate("senior_dialog", u"Lupac", None))
        self.comboBox_address.setItemText(31, QCoreApplication.translate("senior_dialog", u"Mahinhin", None))
        self.comboBox_address.setItemText(32, QCoreApplication.translate("senior_dialog", u"Mainit", None))
        self.comboBox_address.setItemText(33, QCoreApplication.translate("senior_dialog", u"Malbog", None))
        self.comboBox_address.setItemText(34, QCoreApplication.translate("senior_dialog", u"Maligaya", None))
        self.comboBox_address.setItemText(35, QCoreApplication.translate("senior_dialog", u"Malusak", None))
        self.comboBox_address.setItemText(36, QCoreApplication.translate("senior_dialog", u"Mansiwat", None))
        self.comboBox_address.setItemText(37, QCoreApplication.translate("senior_dialog", u"Mataas na Bayan", None))
        self.comboBox_address.setItemText(38, QCoreApplication.translate("senior_dialog", u"Maybo", None))
        self.comboBox_address.setItemText(39, QCoreApplication.translate("senior_dialog", u"Mercado", None))
        self.comboBox_address.setItemText(40, QCoreApplication.translate("senior_dialog", u"Murallon", None))
        self.comboBox_address.setItemText(41, QCoreApplication.translate("senior_dialog", u"Ogbac", None))
        self.comboBox_address.setItemText(42, QCoreApplication.translate("senior_dialog", u"Pawa", None))
        self.comboBox_address.setItemText(43, QCoreApplication.translate("senior_dialog", u"Pili", None))
        self.comboBox_address.setItemText(44, QCoreApplication.translate("senior_dialog", u"Poctoy", None))
        self.comboBox_address.setItemText(45, QCoreApplication.translate("senior_dialog", u"Poras", None))
        self.comboBox_address.setItemText(46, QCoreApplication.translate("senior_dialog", u"Puting Buhangin", None))
        self.comboBox_address.setItemText(47, QCoreApplication.translate("senior_dialog", u"Puyog", None))
        self.comboBox_address.setItemText(48, QCoreApplication.translate("senior_dialog", u"Sabong", None))
        self.comboBox_address.setItemText(49, QCoreApplication.translate("senior_dialog", u"San Miguel", None))
        self.comboBox_address.setItemText(50, QCoreApplication.translate("senior_dialog", u"Santol", None))
        self.comboBox_address.setItemText(51, QCoreApplication.translate("senior_dialog", u"Sawi", None))
        self.comboBox_address.setItemText(52, QCoreApplication.translate("senior_dialog", u"Tabi", None))
        self.comboBox_address.setItemText(53, QCoreApplication.translate("senior_dialog", u"Tabigue", None))
        self.comboBox_address.setItemText(54, QCoreApplication.translate("senior_dialog", u"Tagwak", None))
        self.comboBox_address.setItemText(55, QCoreApplication.translate("senior_dialog", u"Tambunan", None))
        self.comboBox_address.setItemText(56, QCoreApplication.translate("senior_dialog", u"Tampus", None))
        self.comboBox_address.setItemText(57, QCoreApplication.translate("senior_dialog", u"Tanza", None))
        self.comboBox_address.setItemText(58, QCoreApplication.translate("senior_dialog", u"Tugos", None))
        self.comboBox_address.setItemText(59, QCoreApplication.translate("senior_dialog", u"Tumagabok", None))
        self.comboBox_address.setItemText(60, QCoreApplication.translate("senior_dialog", u"Tumapon", None))

        self.comboBox_address.setCurrentText("")
        self.comboBox_address.setPlaceholderText(QCoreApplication.translate("senior_dialog", u"Select address", None))
        self.label_13.setText(QCoreApplication.translate("senior_dialog", u"  Address", None))
        self.update_btn.setText(QCoreApplication.translate("senior_dialog", u"Update", None))
        self.label_14.setText(QCoreApplication.translate("senior_dialog", u"Senior ID", None))
        self.lineEdit_brgy_id.setText("")
        self.lineEdit_brgy_id.setPlaceholderText("")
    # retranslateUi

