# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'splash_screen.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QMainWindow,
    QProgressBar, QSizePolicy, QWidget)
import resources_rc
import resources_rc

class Ui_SplashScreen(object):
    def setupUi(self, SplashScreen):
        if not SplashScreen.objectName():
            SplashScreen.setObjectName(u"SplashScreen")
        SplashScreen.resize(680, 374)
        self.centralwidget = QWidget(SplashScreen)
        self.centralwidget.setObjectName(u"centralwidget")
        self.dropShadowFrame = QFrame(self.centralwidget)
        self.dropShadowFrame.setObjectName(u"dropShadowFrame")
        self.dropShadowFrame.setGeometry(QRect(10, 10, 661, 341))
        self.dropShadowFrame.setStyleSheet(u"QFrame {	\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(16, 149, 16, 255), stop:1 rgba(255, 255, 255, 255));\n"
"	color: rgb(220, 220, 220);\n"
"	border-radius: 10px;\n"
"}")
        self.dropShadowFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.label_title = QLabel(self.dropShadowFrame)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setGeometry(QRect(80, 100, 341, 51))
        font = QFont()
        font.setFamilies([u"Poppins"])
        font.setPointSize(28)
        font.setBold(True)
        self.label_title.setFont(font)
        self.label_title.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: none;")
        self.label_description = QLabel(self.dropShadowFrame)
        self.label_description.setObjectName(u"label_description")
        self.label_description.setGeometry(QRect(100, 180, 281, 31))
        font1 = QFont()
        font1.setFamilies([u"Poppins"])
        font1.setPointSize(12)
        self.label_description.setFont(font1)
        self.label_description.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: none;")
        self.progressBar = QProgressBar(self.dropShadowFrame)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(50, 280, 561, 23))
        font2 = QFont()
        font2.setFamilies([u"Poppins"])
        self.progressBar.setFont(font2)
        self.progressBar.setStyleSheet(u"QProgressBar {\n"
"	background-color: rgb(98, 114, 164);\n"
"	color: rrgb(0, 0, 0);\n"
"	border-style: none;\n"
"	border-radius: 10px;\n"
"	text-align: center;\n"
"}\n"
"QProgressBar::chunk{\n"
"	border-radius: 10px;\n"
"	background-color: rgb(33, 170, 9);\n"
"}")
        self.progressBar.setValue(24)
        self.label_loading = QLabel(self.dropShadowFrame)
        self.label_loading.setObjectName(u"label_loading")
        self.label_loading.setGeometry(QRect(0, 310, 661, 21))
        font3 = QFont()
        font3.setFamilies([u"Poppins"])
        font3.setPointSize(11)
        self.label_loading.setFont(font3)
        self.label_loading.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: none;")
        self.label_loading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label = QLabel(self.dropShadowFrame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(10, 10, 91, 91))
        self.label.setStyleSheet(u"background-color: none;")
        self.label.setPixmap(QPixmap(u":/icon/icons/100.png"))
        self.label.setScaledContents(True)
        self.label_2 = QLabel(self.dropShadowFrame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(410, 10, 251, 241))
        self.label_2.setStyleSheet(u"background-color: none;")
        self.label_2.setPixmap(QPixmap(u":/icon/icons/senior.png"))
        self.label_2.setScaledContents(True)
        self.label_title_2 = QLabel(self.dropShadowFrame)
        self.label_title_2.setObjectName(u"label_title_2")
        self.label_title_2.setGeometry(QRect(10, 130, 411, 61))
        self.label_title_2.setFont(font)
        self.label_title_2.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: none;")
        self.label_2.raise_()
        self.label_title.raise_()
        self.label_description.raise_()
        self.progressBar.raise_()
        self.label_loading.raise_()
        self.label.raise_()
        self.label_title_2.raise_()
        SplashScreen.setCentralWidget(self.centralwidget)

        self.retranslateUi(SplashScreen)

        QMetaObject.connectSlotsByName(SplashScreen)
    # setupUi

    def retranslateUi(self, SplashScreen):
        SplashScreen.setWindowTitle(QCoreApplication.translate("SplashScreen", u"MainWindow", None))
        self.label_title.setText(QCoreApplication.translate("SplashScreen", u"<html><head/><body><p>Senior Citizen</p><p><br/></p></body></html>", None))
        self.label_description.setText(QCoreApplication.translate("SplashScreen", u"<html><head/><body><p><span style=\" font-weight:600;\">Senior Info</span> at Your Fingertips</p></body></html>", None))
        self.label_loading.setText(QCoreApplication.translate("SplashScreen", u"loading...", None))
        self.label.setText("")
        self.label_title_2.setText(QCoreApplication.translate("SplashScreen", u"<html><head/><body><p>Management System</p></body></html>", None))
    # retranslateUi

