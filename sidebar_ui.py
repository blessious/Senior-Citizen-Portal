# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sidebar.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1238, 826)
        MainWindow.setStyleSheet(u"background-color: rgb(245, 250, 254);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_for_staked = QWidget(self.centralwidget)
        self.widget_for_staked.setObjectName(u"widget_for_staked")
        self.widget_for_staked.setMaximumSize(QSize(981, 671))
        self.stackedWidget = QStackedWidget(self.widget_for_staked)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(0, 0, 981, 671))
        self.stackedWidget.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.stackedWidget.addWidget(self.page_2)

        self.gridLayout.addWidget(self.widget_for_staked, 1, 2, 1, 1)

        self.icon_only_widget = QWidget(self.centralwidget)
        self.icon_only_widget.setObjectName(u"icon_only_widget")
        self.icon_only_widget.setMaximumSize(QSize(68, 801))
        self.icon_only_widget.setStyleSheet(u"QWidget{\n"
"background-color: rgb(31, 149, 239);\n"
"}\n"
"\n"
"QPushButton{\n"
"	color:white;\n"
"	height: 50px;\n"
"}")
        self.verticalLayout_4 = QVBoxLayout(self.icon_only_widget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, -1, 0, -1)
        self.label = QLabel(self.icon_only_widget)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(50, 50))
        self.label.setPixmap(QPixmap(u":/icons/50x50.png"))
        self.label.setScaledContents(True)

        self.verticalLayout_4.addWidget(self.label)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, -1, 10, -1)
        self.pushButton = QPushButton(self.icon_only_widget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        icon = QIcon()
        icon.addFile(u":/icons/dashboard_white.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon)
        self.pushButton.setIconSize(QSize(25, 25))
        self.pushButton.setCheckable(True)
        self.pushButton.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.icon_only_widget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/icons/records_white.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon1)
        self.pushButton_2.setIconSize(QSize(25, 25))
        self.pushButton_2.setCheckable(True)
        self.pushButton_2.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.icon_only_widget)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/icons/settings_white.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_3.setIcon(icon2)
        self.pushButton_3.setIconSize(QSize(25, 25))
        self.pushButton_3.setCheckable(True)
        self.pushButton_3.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.pushButton_3)


        self.verticalLayout_4.addLayout(self.verticalLayout)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.pushButton_4 = QPushButton(self.icon_only_widget)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/icons/logout_white.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon3)
        self.pushButton_4.setIconSize(QSize(25, 25))

        self.verticalLayout_4.addWidget(self.pushButton_4)


        self.gridLayout.addWidget(self.icon_only_widget, 0, 0, 2, 1)

        self.icon_name_widget = QWidget(self.centralwidget)
        self.icon_name_widget.setObjectName(u"icon_name_widget")
        self.icon_name_widget.setMaximumSize(QSize(140, 801))
        self.icon_name_widget.setStyleSheet(u"QWidget{\n"
"background-color: rgb(31, 149, 239);\n"
"}\n"
"\n"
"QPushButton{\n"
"	color:white;\n"
"	text-align:left;\n"
"	border:none;\n"
"\n"
"}")
        self.verticalLayout_5 = QVBoxLayout(self.icon_name_widget)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(-1, -1, 0, -1)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_6 = QLabel(self.icon_name_widget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(50, 50))
        self.label_6.setPixmap(QPixmap(u":/icons/50x50.png"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label_6)

        self.label_3 = QLabel(self.icon_name_widget)
        self.label_3.setObjectName(u"label_3")
        font = QFont()
        font.setFamilies([u"Poppins SemiBold"])
        font.setPointSize(17)
        font.setBold(True)
        font.setItalic(False)
        self.label_3.setFont(font)

        self.horizontalLayout.addWidget(self.label_3)


        self.verticalLayout_5.addLayout(self.horizontalLayout)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setSpacing(42)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(-1, 10, -1, -1)
        self.pushButton_18 = QPushButton(self.icon_name_widget)
        self.pushButton_18.setObjectName(u"pushButton_18")
        font1 = QFont()
        font1.setFamilies([u"Poppins SemiBold"])
        font1.setPointSize(10)
        self.pushButton_18.setFont(font1)
        self.pushButton_18.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        self.pushButton_18.setIcon(icon)
        self.pushButton_18.setIconSize(QSize(25, 25))
        self.pushButton_18.setCheckable(True)
        self.pushButton_18.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.pushButton_18)

        self.pushButton_19 = QPushButton(self.icon_name_widget)
        self.pushButton_19.setObjectName(u"pushButton_19")
        self.pushButton_19.setFont(font1)
        self.pushButton_19.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        self.pushButton_19.setIcon(icon1)
        self.pushButton_19.setIconSize(QSize(25, 25))
        self.pushButton_19.setCheckable(True)
        self.pushButton_19.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.pushButton_19)

        self.pushButton_20 = QPushButton(self.icon_name_widget)
        self.pushButton_20.setObjectName(u"pushButton_20")
        self.pushButton_20.setFont(font1)
        self.pushButton_20.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        self.pushButton_20.setIcon(icon2)
        self.pushButton_20.setIconSize(QSize(25, 25))
        self.pushButton_20.setCheckable(True)
        self.pushButton_20.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.pushButton_20)


        self.verticalLayout_5.addLayout(self.verticalLayout_3)

        self.verticalSpacer_2 = QSpacerItem(20, 496, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_2)

        self.pushButton_5 = QPushButton(self.icon_name_widget)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setFont(font1)
        self.pushButton_5.setStyleSheet(u"padding-bottom: 12px;")
        self.pushButton_5.setIcon(icon3)
        self.pushButton_5.setIconSize(QSize(25, 25))

        self.verticalLayout_5.addWidget(self.pushButton_5)


        self.gridLayout.addWidget(self.icon_name_widget, 0, 1, 2, 1)

        self.header_widget = QWidget(self.centralwidget)
        self.header_widget.setObjectName(u"header_widget")
        self.header_widget.setMaximumSize(QSize(961, 101))
        self.label_4 = QLabel(self.header_widget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(70, 20, 141, 31))
        font2 = QFont()
        font2.setFamilies([u"Poppins SemiBold"])
        font2.setPointSize(15)
        self.label_4.setFont(font2)
        self.label_5 = QLabel(self.header_widget)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(70, 50, 241, 20))
        font3 = QFont()
        font3.setFamilies([u"Montserrat"])
        font3.setPointSize(10)
        font3.setBold(False)
        self.label_5.setFont(font3)
        self.pushButton_9 = QPushButton(self.header_widget)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setGeometry(QRect(10, 20, 31, 23))
        self.pushButton_9.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/icons/lines_black.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_9.setIcon(icon4)
        self.pushButton_9.setIconSize(QSize(25, 25))
        self.pushButton_9.setCheckable(True)
        self.pushButton_10 = QPushButton(self.header_widget)
        self.pushButton_10.setObjectName(u"pushButton_10")
        self.pushButton_10.setGeometry(QRect(920, 0, 41, 31))
        self.pushButton_10.setStyleSheet(u"QPushButton{\n"
"	border:none;\n"
"\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/icons/admin_black.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_10.setIcon(icon5)
        self.pushButton_10.setIconSize(QSize(35, 35))

        self.gridLayout.addWidget(self.header_widget, 0, 2, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.pushButton_9.toggled.connect(self.icon_only_widget.setHidden)
        self.pushButton_9.toggled.connect(self.icon_name_widget.setVisible)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText("")
        self.pushButton.setText("")
        self.pushButton_2.setText("")
        self.pushButton_3.setText("")
        self.pushButton_4.setText("")
        self.label_6.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Menu", None))
        self.pushButton_18.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.pushButton_19.setText(QCoreApplication.translate("MainWindow", u"Records", None))
        self.pushButton_20.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"Sign Out", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Hello, Admin", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Welcome to Senior Citizen Masterlist", None))
        self.pushButton_9.setText("")
        self.pushButton_10.setText("")
    # retranslateUi

