# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sidebar2myFGVW.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDateEdit,
    QFrame, QGridLayout, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QSplitter, QStackedWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1447, 799)
        icon = QIcon()
        icon.addFile(u":/icon/icons/50x50.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setStyleSheet(u"background-color:rgb(244, 244, 244);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_7 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.icon_only_widget = QWidget(self.centralwidget)
        self.icon_only_widget.setObjectName(u"icon_only_widget")
        self.icon_only_widget.setMinimumSize(QSize(0, 0))
        self.icon_only_widget.setStyleSheet(u"background-color: rgb(85, 170, 255);")
        self.verticalLayout_3 = QVBoxLayout(self.icon_only_widget)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(9, 15, 9, 9)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.logo1 = QLabel(self.icon_only_widget)
        self.logo1.setObjectName(u"logo1")
        self.logo1.setMinimumSize(QSize(50, 50))
        self.logo1.setMaximumSize(QSize(50, 50))
        self.logo1.setPixmap(QPixmap(u":/icon/icons/50x50.png"))
        self.logo1.setScaledContents(True)

        self.horizontalLayout_2.addWidget(self.logo1)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, 25, -1, -1)
        self.verticalSpacer_6 = QSpacerItem(20, 25, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout.addItem(self.verticalSpacer_6)

        self.dashboard_btn_1 = QPushButton(self.icon_only_widget)
        self.dashboard_btn_1.setObjectName(u"dashboard_btn_1")
        self.dashboard_btn_1.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;                       /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(14, 106, 183); /* Darker blue when pressed */\n"
"}\n"
"\n"
"/* Toggled state */\n"
"QPushButton:checked {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue to indicate toggled state */\n"
"    color: #ffffff;                      /* Maintain white text color */\n"
"}\n"
"\n"
"/* Hovered state when toggled */\n"
"QPushButton:checked:hover {\n"
"    background-color: rgb(16, 120, 200); /* Slightly different blue when hovered while toggled */\n"
"}\n"
"\n"
"/* Pressed st"
                        "ate when toggled */\n"
"QPushButton:checked:pressed {\n"
"    background-color: rgb(12, 95, 170);  /* Even darker blue when pressed while toggled */\n"
"}\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/icon/icons/dashboard.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dashboard_btn_1.setIcon(icon1)
        self.dashboard_btn_1.setIconSize(QSize(25, 25))
        self.dashboard_btn_1.setCheckable(True)
        self.dashboard_btn_1.setChecked(True)
        self.dashboard_btn_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.dashboard_btn_1)

        self.records_btn_1 = QPushButton(self.icon_only_widget)
        self.records_btn_1.setObjectName(u"records_btn_1")
        self.records_btn_1.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;                       /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(14, 106, 183); /* Darker blue when pressed */\n"
"}\n"
"\n"
"/* Toggled state */\n"
"QPushButton:checked {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue to indicate toggled state */\n"
"    color: #ffffff;                      /* Maintain white text color */\n"
"}\n"
"\n"
"/* Hovered state when toggled */\n"
"QPushButton:checked:hover {\n"
"    background-color: rgb(16, 120, 200); /* Slightly different blue when hovered while toggled */\n"
"}\n"
"\n"
"/* Pressed st"
                        "ate when toggled */\n"
"QPushButton:checked:pressed {\n"
"    background-color: rgb(12, 95, 170);  /* Even darker blue when pressed while toggled */\n"
"}\n"
"")
        icon2 = QIcon()
        icon2.addFile(u":/icon/icons/list.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.records_btn_1.setIcon(icon2)
        self.records_btn_1.setIconSize(QSize(25, 25))
        self.records_btn_1.setCheckable(True)
        self.records_btn_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.records_btn_1)

        self.settings_btn_1 = QPushButton(self.icon_only_widget)
        self.settings_btn_1.setObjectName(u"settings_btn_1")
        self.settings_btn_1.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;                       /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(14, 106, 183); /* Darker blue when pressed */\n"
"}\n"
"\n"
"/* Toggled state */\n"
"QPushButton:checked {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue to indicate toggled state */\n"
"    color: #ffffff;                      /* Maintain white text color */\n"
"}\n"
"\n"
"/* Hovered state when toggled */\n"
"QPushButton:checked:hover {\n"
"    background-color: rgb(16, 120, 200); /* Slightly different blue when hovered while toggled */\n"
"}\n"
"\n"
"/* Pressed st"
                        "ate when toggled */\n"
"QPushButton:checked:pressed {\n"
"    background-color: rgb(12, 95, 170);  /* Even darker blue when pressed while toggled */\n"
"}\n"
"")
        icon3 = QIcon()
        icon3.addFile(u":/icon/icons/documents.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.settings_btn_1.setIcon(icon3)
        self.settings_btn_1.setIconSize(QSize(25, 25))
        self.settings_btn_1.setCheckable(True)
        self.settings_btn_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.settings_btn_1)


        self.verticalLayout_3.addLayout(self.verticalLayout)

        self.verticalSpacer = QSpacerItem(20, 509, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.logout_btn_1 = QPushButton(self.icon_only_widget)
        self.logout_btn_1.setObjectName(u"logout_btn_1")
        self.logout_btn_1.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff; /* Text color */\n"
"    padding: 5px; /* Padding inside the button */\n"
"    border-radius: 3px; /* Rounded corners */\n"
"    font-family: 'Poppins'; /* Font family */\n"
"    font-size: 11pt; /* Font size */\n"
"    border: none; /* Remove border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Background color when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(15, 105, 179); /* Background color when pressed */\n"
"    color: #e0e0e0; /* Text color when pressed */\n"
"}\n"
"\n"
"/* Disabled state */\n"
"QPushButton:disabled {\n"
"    background-color: rgb(200, 200, 200); /* Background color when disabled */\n"
"    color: #a0a0a0; /* Text color when disabled */\n"
"}\n"
"\n"
"/* Focused state */\n"
"QPushButton:focus {\n"
"    outline: none; /* Remove de"
                        "fault outline */\n"
"}\n"
"")
        icon4 = QIcon()
        icon4.addFile(u":/icon/icons/logout.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.logout_btn_1.setIcon(icon4)
        self.logout_btn_1.setIconSize(QSize(30, 30))

        self.verticalLayout_3.addWidget(self.logout_btn_1)


        self.horizontalLayout_7.addWidget(self.icon_only_widget)

        self.full_menu_widget = QWidget(self.centralwidget)
        self.full_menu_widget.setObjectName(u"full_menu_widget")
        self.full_menu_widget.setStyleSheet(u"background-color: rgb(85, 170, 255);\n"
"color: white;\n"
"padding-left: 0px;")
        self.gridLayout_2 = QGridLayout(self.full_menu_widget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalSpacer_2 = QSpacerItem(20, 488, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer_2, 3, 0, 1, 1)

        self.verticalSpacer_5 = QSpacerItem(20, 25, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.gridLayout_2.addItem(self.verticalSpacer_5, 1, 0, 1, 1)

        self.logout_btn_2 = QPushButton(self.full_menu_widget)
        self.logout_btn_2.setObjectName(u"logout_btn_2")
        font = QFont()
        font.setFamilies([u"Poppins"])
        font.setPointSize(11)
        font.setBold(True)
        self.logout_btn_2.setFont(font)
        self.logout_btn_2.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff; /* Text color */\n"
"    padding: 5px; /* Padding inside the button */\n"
"    border-radius: 3px; /* Rounded corners */\n"
"    font-family: 'Poppins'; /* Font family */\n"
"    font-size: 11pt; /* Font size */\n"
"    border: none; /* Remove border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Background color when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(15, 105, 179); /* Background color when pressed */\n"
"    color: #e0e0e0; /* Text color when pressed */\n"
"}\n"
"\n"
"/* Disabled state */\n"
"QPushButton:disabled {\n"
"    background-color: rgb(200, 200, 200); /* Background color when disabled */\n"
"    color: #a0a0a0; /* Text color when disabled */\n"
"}\n"
"\n"
"/* Focused state */\n"
"QPushButton:focus {\n"
"    outline: none; /* Remove de"
                        "fault outline */\n"
"}\n"
"")
        self.logout_btn_2.setIcon(icon4)
        self.logout_btn_2.setIconSize(QSize(30, 30))

        self.gridLayout_2.addWidget(self.logout_btn_2, 4, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.logo_2 = QLabel(self.full_menu_widget)
        self.logo_2.setObjectName(u"logo_2")
        self.logo_2.setMaximumSize(QSize(50, 50))
        self.logo_2.setPixmap(QPixmap(u":/icon/icons/50x50.png"))
        self.logo_2.setScaledContents(True)

        self.horizontalLayout.addWidget(self.logo_2)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, 9, -1, 9)
        self.lgu_boac = QLabel(self.full_menu_widget)
        self.lgu_boac.setObjectName(u"lgu_boac")
        font1 = QFont()
        font1.setFamilies([u"Poppins"])
        font1.setPointSize(14)
        font1.setBold(True)
        self.lgu_boac.setFont(font1)

        self.verticalLayout_4.addWidget(self.lgu_boac)

        self.senior_citizen_portal = QLabel(self.full_menu_widget)
        self.senior_citizen_portal.setObjectName(u"senior_citizen_portal")
        font2 = QFont()
        font2.setFamilies([u"Poppins Light"])
        self.senior_citizen_portal.setFont(font2)

        self.verticalLayout_4.addWidget(self.senior_citizen_portal)


        self.horizontalLayout.addLayout(self.verticalLayout_4)


        self.gridLayout_2.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setSpacing(15)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(-1, 13, -1, -1)
        self.dashboard_btn_2 = QPushButton(self.full_menu_widget)
        self.dashboard_btn_2.setObjectName(u"dashboard_btn_2")
        font3 = QFont()
        font3.setFamilies([u"Poppins"])
        font3.setPointSize(12)
        font3.setBold(True)
        self.dashboard_btn_2.setFont(font3)
        self.dashboard_btn_2.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;                       /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(14, 106, 183); /* Darker blue when pressed */\n"
"}\n"
"\n"
"/* Toggled state */\n"
"QPushButton:checked {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue to indicate toggled state */\n"
"    color: #ffffff;                      /* Maintain white text color */\n"
"}\n"
"\n"
"/* Hovered state when toggled */\n"
"QPushButton:checked:hover {\n"
"    background-color: rgb(16, 120, 200); /* Slightly different blue when hovered while toggled */\n"
"}\n"
"\n"
"/* Pressed st"
                        "ate when toggled */\n"
"QPushButton:checked:pressed {\n"
"    background-color: rgb(12, 95, 170);  /* Even darker blue when pressed while toggled */\n"
"}\n"
"")
        self.dashboard_btn_2.setIcon(icon1)
        self.dashboard_btn_2.setIconSize(QSize(25, 25))
        self.dashboard_btn_2.setCheckable(True)
        self.dashboard_btn_2.setChecked(True)
        self.dashboard_btn_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.dashboard_btn_2)

        self.records_btn_2 = QPushButton(self.full_menu_widget)
        self.records_btn_2.setObjectName(u"records_btn_2")
        self.records_btn_2.setFont(font3)
        self.records_btn_2.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    padding-left: -20px;                /* This should be corrected to a positive value if intended */\n"
"    border: none;                       /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(14, 106, 183); /* Darker blue when pressed */\n"
"}\n"
"\n"
"/* Toggled state */\n"
"QPushButton:checked {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue to indicate toggled state */\n"
"    color: #ffffff;                      /* Maintain white text color */\n"
"}\n"
"\n"
"/* Hovered state when toggled */\n"
"QPushButton:checked:hover {\n"
"    background-colo"
                        "r: rgb(16, 120, 200); /* Slightly different blue when hovered while toggled */\n"
"}\n"
"\n"
"/* Pressed state when toggled */\n"
"QPushButton:checked:pressed {\n"
"    background-color: rgb(12, 95, 170);  /* Even darker blue when pressed while toggled */\n"
"}\n"
"")
        self.records_btn_2.setIcon(icon2)
        self.records_btn_2.setIconSize(QSize(25, 25))
        self.records_btn_2.setCheckable(True)
        self.records_btn_2.setChecked(False)
        self.records_btn_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.records_btn_2)

        self.settings_btn_2 = QPushButton(self.full_menu_widget)
        self.settings_btn_2.setObjectName(u"settings_btn_2")
        self.settings_btn_2.setFont(font3)
        self.settings_btn_2.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(85, 170, 255); /* New button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    padding-left: -2px;                 /* This should be corrected to a positive value if intended */\n"
"    border: none;                       /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(14, 106, 183); /* Darker blue when pressed */\n"
"}\n"
"\n"
"/* Toggled state */\n"
"QPushButton:checked {\n"
"    background-color: rgb(18, 132, 219); /* Brighter blue to indicate toggled state */\n"
"    color: #ffffff;                      /* Maintain white text color */\n"
"}\n"
"\n"
"/* Hovered state when toggled */\n"
"QPushButton:checked:hover {\n"
"    background-colo"
                        "r: rgb(16, 120, 200); /* Slightly different blue when hovered while toggled */\n"
"}\n"
"\n"
"/* Pressed state when toggled */\n"
"QPushButton:checked:pressed {\n"
"    background-color: rgb(12, 95, 170);  /* Even darker blue when pressed while toggled */\n"
"}\n"
"")
        self.settings_btn_2.setIcon(icon3)
        self.settings_btn_2.setIconSize(QSize(25, 25))
        self.settings_btn_2.setCheckable(True)
        self.settings_btn_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.settings_btn_2)


        self.gridLayout_2.addLayout(self.verticalLayout_2, 2, 0, 1, 1)


        self.horizontalLayout_7.addWidget(self.full_menu_widget)

        self.rightside_widget_holder = QWidget(self.centralwidget)
        self.rightside_widget_holder.setObjectName(u"rightside_widget_holder")
        self.rightside_widget_holder.setStyleSheet(u"background-color: rgb(252, 252, 252);")
        self.verticalLayout_5 = QVBoxLayout(self.rightside_widget_holder)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.widget = QWidget(self.rightside_widget_holder)
        self.widget.setObjectName(u"widget")
        self.widget.setMinimumSize(QSize(0, 79))
        self.widget.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color:rgb(237, 246, 255);\n"
"")
        self.gridLayout_6 = QGridLayout(self.widget)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_6.setContentsMargins(-1, 20, -1, -1)
        self.collapse_btn = QPushButton(self.widget)
        self.collapse_btn.setObjectName(u"collapse_btn")
        self.collapse_btn.setMinimumSize(QSize(50, 50))
        self.collapse_btn.setMaximumSize(QSize(50, 50))
        self.collapse_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color:rgb(206, 206, 206); /* Darker background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"        background-color:rgb(236, 236, 236); /* Background color when pressed */\n"
"}\n"
"")
        icon5 = QIcon()
        icon5.addFile(u":/icon/icons/lines_black.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.collapse_btn.setIcon(icon5)
        self.collapse_btn.setCheckable(True)
        self.collapse_btn.setAutoExclusive(False)

        self.gridLayout_6.addWidget(self.collapse_btn, 0, 0, 1, 1)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.date_label = QLabel(self.widget)
        self.date_label.setObjectName(u"date_label")
        self.date_label.setMaximumSize(QSize(154, 16))
        font4 = QFont()
        font4.setFamilies([u"Poppins"])
        font4.setPointSize(12)
        font4.setBold(False)
        self.date_label.setFont(font4)

        self.verticalLayout_7.addWidget(self.date_label)

        self.time_label = QLabel(self.widget)
        self.time_label.setObjectName(u"time_label")
        self.time_label.setMaximumSize(QSize(154, 16))
        self.time_label.setFont(font4)

        self.verticalLayout_7.addWidget(self.time_label)


        self.gridLayout_6.addLayout(self.verticalLayout_7, 0, 3, 1, 1)

        self.profile_btn = QPushButton(self.widget)
        self.profile_btn.setObjectName(u"profile_btn")
        self.profile_btn.setStyleSheet(u"QPushButton{\n"
"	border: none;\n"
"}\n"
"\n"
"\n"
"")
        icon6 = QIcon()
        icon6.addFile(u":/icon/icons/admin.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.profile_btn.setIcon(icon6)
        self.profile_btn.setIconSize(QSize(45, 45))
        self.profile_btn.setCheckable(False)

        self.gridLayout_6.addWidget(self.profile_btn, 0, 4, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(550, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_2, 0, 2, 1, 1)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.username_label = QLabel(self.widget)
        self.username_label.setObjectName(u"username_label")
        self.username_label.setMinimumSize(QSize(500, 43))
        font5 = QFont()
        font5.setFamilies([u"Poppins"])
        font5.setPointSize(20)
        font5.setBold(True)
        font5.setItalic(False)
        self.username_label.setFont(font5)
        self.username_label.setStyleSheet(u"background-color: none;")

        self.verticalLayout_6.addWidget(self.username_label)


        self.gridLayout_6.addLayout(self.verticalLayout_6, 0, 1, 1, 1)


        self.verticalLayout_5.addWidget(self.widget)

        self.stackedWidget = QStackedWidget(self.rightside_widget_holder)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"background-color:rgb(237, 246, 255);")
        self.dashboard_frame = QWidget()
        self.dashboard_frame.setObjectName(u"dashboard_frame")
        self.gridLayout_4 = QGridLayout(self.dashboard_frame)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.widget_2 = QWidget(self.dashboard_frame)
        self.widget_2.setObjectName(u"widget_2")
        self.gridLayout_10 = QGridLayout(self.widget_2)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.line_2 = QFrame(self.widget_2)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_10.addWidget(self.line_2, 1, 0, 1, 1)

        self.widget_11 = QWidget(self.widget_2)
        self.widget_11.setObjectName(u"widget_11")
        self.widget_11.setMinimumSize(QSize(801, 151))
        self.widget_11.setMaximumSize(QSize(16777215, 151))
        self.gridLayout_9 = QGridLayout(self.widget_11)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.widget_5 = QWidget(self.widget_11)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setMinimumSize(QSize(250, 111))
        self.widget_5.setMaximumSize(QSize(250, 111))
        self.widget_5.setStyleSheet(u"\n"
"background-color: rgb(121, 180, 110);")
        self.label_8 = QLabel(self.widget_5)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(120, 30, 101, 21))
        font6 = QFont()
        font6.setFamilies([u"Poppins"])
        font6.setPointSize(16)
        font6.setBold(False)
        self.label_8.setFont(font6)
        self.label_9 = QLabel(self.widget_5)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(20, 20, 71, 71))
        self.label_9.setPixmap(QPixmap(u":/icon/icons/tanda.png"))
        self.label_9.setScaledContents(True)
        self.total_dashboard = QLabel(self.widget_5)
        self.total_dashboard.setObjectName(u"total_dashboard")
        self.total_dashboard.setGeometry(QRect(120, 70, 131, 31))
        font7 = QFont()
        font7.setFamilies([u"SF Pro Display"])
        font7.setPointSize(20)
        font7.setBold(True)
        self.total_dashboard.setFont(font7)
        self.line_7 = QFrame(self.widget_5)
        self.line_7.setObjectName(u"line_7")
        self.line_7.setGeometry(QRect(100, 30, 1, 61))
        self.line_7.setStyleSheet(u"background-color: rgb(61, 61, 61);\n"
"border: none;")
        self.line_7.setFrameShape(QFrame.Shape.VLine)
        self.line_7.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_9.addWidget(self.widget_5, 0, 3, 1, 1)

        self.widget_13 = QWidget(self.widget_11)
        self.widget_13.setObjectName(u"widget_13")
        self.widget_13.setMinimumSize(QSize(250, 111))
        self.widget_13.setMaximumSize(QSize(250, 111))
        self.widget_13.setStyleSheet(u"background-color:  #E6E6FA;\n"
"")
        self.label_29 = QLabel(self.widget_13)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setGeometry(QRect(120, 20, 121, 21))
        self.label_29.setFont(font6)
        self.label_30 = QLabel(self.widget_13)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setGeometry(QRect(15, 20, 71, 71))
        self.label_30.setPixmap(QPixmap(u":/icon/icons/pension.png"))
        self.label_30.setScaledContents(True)
        self.pension_total = QLabel(self.widget_13)
        self.pension_total.setObjectName(u"pension_total")
        self.pension_total.setGeometry(QRect(120, 70, 131, 31))
        self.pension_total.setFont(font7)
        self.label_32 = QLabel(self.widget_13)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setGeometry(QRect(120, 40, 121, 21))
        self.label_32.setFont(font6)
        self.line_6 = QFrame(self.widget_13)
        self.line_6.setObjectName(u"line_6")
        self.line_6.setGeometry(QRect(90, 30, 1, 61))
        self.line_6.setStyleSheet(u"background-color: rgb(61, 61, 61);\n"
"border: none;")
        self.line_6.setFrameShape(QFrame.Shape.VLine)
        self.line_6.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_9.addWidget(self.widget_13, 0, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_9.addItem(self.horizontalSpacer_3, 0, 4, 1, 1)

        self.widget_10 = QWidget(self.widget_11)
        self.widget_10.setObjectName(u"widget_10")
        self.widget_10.setMinimumSize(QSize(250, 111))
        self.widget_10.setMaximumSize(QSize(250, 111))
        self.widget_10.setStyleSheet(u"background-color: rgb(255, 170, 255);")
        self.label_19 = QLabel(self.widget_10)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setGeometry(QRect(130, 30, 101, 21))
        self.label_19.setFont(font6)
        self.label_20 = QLabel(self.widget_10)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setGeometry(QRect(20, 20, 71, 71))
        self.label_20.setPixmap(QPixmap(u":/icon/icons/female.png"))
        self.label_20.setScaledContents(True)
        self.female_total = QLabel(self.widget_10)
        self.female_total.setObjectName(u"female_total")
        self.female_total.setGeometry(QRect(130, 70, 111, 31))
        self.female_total.setFont(font7)
        self.line_5 = QFrame(self.widget_10)
        self.line_5.setObjectName(u"line_5")
        self.line_5.setGeometry(QRect(100, 30, 1, 61))
        self.line_5.setStyleSheet(u"background-color: rgb(61, 61, 61);\n"
"border: none;")
        self.line_5.setFrameShape(QFrame.Shape.VLine)
        self.line_5.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_9.addWidget(self.widget_10, 0, 1, 1, 1)

        self.widget_9 = QWidget(self.widget_11)
        self.widget_9.setObjectName(u"widget_9")
        self.widget_9.setMinimumSize(QSize(250, 111))
        self.widget_9.setMaximumSize(QSize(250, 111))
        self.widget_9.setStyleSheet(u"background-color: rgb(85, 170, 255);")
        self.label_14 = QLabel(self.widget_9)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(130, 30, 101, 21))
        self.label_14.setFont(font6)
        self.label_17 = QLabel(self.widget_9)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setGeometry(QRect(20, 20, 71, 71))
        self.label_17.setPixmap(QPixmap(u":/icon/icons/male.png"))
        self.label_17.setScaledContents(True)
        self.male_total = QLabel(self.widget_9)
        self.male_total.setObjectName(u"male_total")
        self.male_total.setGeometry(QRect(130, 70, 111, 31))
        self.male_total.setFont(font7)
        self.line_4 = QFrame(self.widget_9)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setGeometry(QRect(100, 30, 1, 61))
        self.line_4.setStyleSheet(u"background-color: rgb(61, 61, 61);\n"
"border: none;")
        self.line_4.setFrameShape(QFrame.Shape.VLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_9.addWidget(self.widget_9, 0, 0, 1, 1)

        self.widget_13.raise_()
        self.widget_9.raise_()
        self.widget_10.raise_()
        self.widget_5.raise_()

        self.gridLayout_10.addWidget(self.widget_11, 0, 0, 1, 1)

        self.widget_12 = QWidget(self.widget_2)
        self.widget_12.setObjectName(u"widget_12")
        self.verticalLayout_10 = QVBoxLayout(self.widget_12)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.label_28 = QLabel(self.widget_12)
        self.label_28.setObjectName(u"label_28")
        font8 = QFont()
        font8.setFamilies([u"SF Pro Display"])
        font8.setPointSize(12)
        font8.setBold(True)
        self.label_28.setFont(font8)

        self.verticalLayout_10.addWidget(self.label_28)

        self.table_birthday = QTableWidget(self.widget_12)
        if (self.table_birthday.columnCount() < 3):
            self.table_birthday.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font);
        self.table_birthday.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font);
        self.table_birthday.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font);
        self.table_birthday.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        if (self.table_birthday.rowCount() < 1):
            self.table_birthday.setRowCount(1)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.table_birthday.setItem(0, 0, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.table_birthday.setItem(0, 1, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.table_birthday.setItem(0, 2, __qtablewidgetitem5)
        self.table_birthday.setObjectName(u"table_birthday")
        self.table_birthday.setMinimumSize(QSize(500, 0))
        self.table_birthday.setMaximumSize(QSize(500, 16777215))
        font9 = QFont()
        font9.setFamilies([u"Poppins"])
        font9.setPointSize(11)
        self.table_birthday.setFont(font9)
        self.table_birthday.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color:  #7dc7f0;\n"
"    color: black;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"  "
                        "  margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #E3F2FD;  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color is readable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: #E3F2FD;  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")

        self.verticalLayout_10.addWidget(self.table_birthday)


        self.gridLayout_10.addWidget(self.widget_12, 2, 0, 1, 1)


        self.gridLayout_4.addWidget(self.widget_2, 1, 0, 1, 1)

        self.line_3 = QFrame(self.dashboard_frame)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_4.addWidget(self.line_3, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.dashboard_frame)
        self.record_frame = QWidget()
        self.record_frame.setObjectName(u"record_frame")
        self.record_frame.setStyleSheet(u"")
        self.gridLayout_3 = QGridLayout(self.record_frame)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.widget_3 = QWidget(self.record_frame)
        self.widget_3.setObjectName(u"widget_3")
        self.gridLayout_8 = QGridLayout(self.widget_3)
        self.gridLayout_8.setSpacing(0)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.gridLayout_8.setContentsMargins(0, 0, 0, 0)
        self.widget_4 = QWidget(self.widget_3)
        self.widget_4.setObjectName(u"widget_4")
        self.gridLayout = QGridLayout(self.widget_4)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 9, 0, 0)
        self.header_masterlist = QWidget(self.widget_4)
        self.header_masterlist.setObjectName(u"header_masterlist")
        self.header_masterlist.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.gridLayout_7 = QGridLayout(self.header_masterlist)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.label_3 = QLabel(self.header_masterlist)
        self.label_3.setObjectName(u"label_3")
        font10 = QFont()
        font10.setFamilies([u"SF Pro Display"])
        font10.setPointSize(18)
        font10.setBold(True)
        self.label_3.setFont(font10)
        self.label_3.setStyleSheet(u"color: black;")

        self.gridLayout_7.addWidget(self.label_3, 0, 0, 1, 2)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.label_12 = QLabel(self.header_masterlist)
        self.label_12.setObjectName(u"label_12")
        font11 = QFont()
        font11.setFamilies([u"Poppins"])
        font11.setPointSize(10)
        font11.setBold(True)
        self.label_12.setFont(font11)

        self.verticalLayout_9.addWidget(self.label_12)

        self.to_calendar = QDateEdit(self.header_masterlist)
        self.to_calendar.setObjectName(u"to_calendar")
        self.to_calendar.setMinimumSize(QSize(110, 23))
        self.to_calendar.setMaximumSize(QSize(110, 23))
        font12 = QFont()
        font12.setFamilies([u"Poppins"])
        font12.setPointSize(10)
        self.to_calendar.setFont(font12)
        self.to_calendar.setStyleSheet(u"    QSpinBox {\n"
"        min-width: 65px;  /* Set minimum width for the year spin box */\n"
"    }")
        self.to_calendar.setCalendarPopup(True)

        self.verticalLayout_9.addWidget(self.to_calendar)


        self.gridLayout_7.addLayout(self.verticalLayout_9, 0, 4, 2, 1)

        self.comboBox_age = QComboBox(self.header_masterlist)
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.addItem("")
        self.comboBox_age.setObjectName(u"comboBox_age")
        self.comboBox_age.setFont(font12)
        self.comboBox_age.setStyleSheet(u"#comboBox_age {\n"
"    border: 1px solid black;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_age::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_age::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox_age:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Background color for selected item */\n"
"    selection-color: black; /* Text color for selected item */\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    mi"
                        "n-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar::add-line:vertical,\n"
"#comboBox_age QAbstractItemView QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar::add-page:vertical,\n"
"#comboBox_age QAbstractItemView QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_age QAbstractItemView QScrollBar::add-line:horizontal,\n"
"#comboBox_age QAbstractItemView QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
""
                        "#comboBox_age QAbstractItemView QScrollBar::add-page:horizontal,\n"
"#comboBox_age QAbstractItemView QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"")

        self.gridLayout_7.addWidget(self.comboBox_age, 3, 2, 1, 1)

        self.date_range = QLabel(self.header_masterlist)
        self.date_range.setObjectName(u"date_range")
        self.date_range.setMinimumSize(QSize(230, 0))
        self.date_range.setMaximumSize(QSize(230, 16777215))
        self.date_range.setFont(font11)

        self.gridLayout_7.addWidget(self.date_range, 3, 3, 1, 2)

        self.clear_btn = QPushButton(self.header_masterlist)
        self.clear_btn.setObjectName(u"clear_btn")
        self.clear_btn.setMaximumSize(QSize(161, 36))
        font13 = QFont()
        font13.setFamilies([u"Poppins"])
        font13.setPointSize(11)
        font13.setBold(False)
        self.clear_btn.setFont(font13)
        self.clear_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(122, 122, 122); /* Button background color */\n"
"    color: #ffffff;                      /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: rgb(150, 150, 150); /* Lighter gray for hover */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(100, 100, 100); /* Darker gray for pressed */\n"
"}\n"
"")
        icon7 = QIcon()
        icon7.addFile(u":/icon/icons/clear.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.clear_btn.setIcon(icon7)

        self.gridLayout_7.addWidget(self.clear_btn, 2, 9, 2, 1)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_7 = QLabel(self.header_masterlist)
        self.label_7.setObjectName(u"label_7")
        font14 = QFont()
        font14.setFamilies([u"Poppins"])
        font14.setPointSize(16)
        font14.setBold(True)
        font14.setUnderline(False)
        self.label_7.setFont(font14)
        self.label_7.setStyleSheet(u"color: rgb(0, 170, 0);")

        self.horizontalLayout_8.addWidget(self.label_7)

        self.total_num = QLabel(self.header_masterlist)
        self.total_num.setObjectName(u"total_num")
        font15 = QFont()
        font15.setFamilies([u"Poppins"])
        font15.setPointSize(20)
        font15.setBold(True)
        self.total_num.setFont(font15)
        self.total_num.setStyleSheet(u"color: rgb(0, 170, 0);")

        self.horizontalLayout_8.addWidget(self.total_num)


        self.gridLayout_7.addLayout(self.horizontalLayout_8, 0, 6, 2, 1)

        self.label_13 = QLabel(self.header_masterlist)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setFont(font11)

        self.gridLayout_7.addWidget(self.label_13, 1, 2, 2, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.print_btn = QPushButton(self.header_masterlist)
        self.print_btn.setObjectName(u"print_btn")
        self.print_btn.setMinimumSize(QSize(85, 30))
        self.print_btn.setMaximumSize(QSize(85, 30))
        font16 = QFont()
        font16.setFamilies([u"Poppins"])
        font16.setPointSize(10)
        font16.setBold(False)
        self.print_btn.setFont(font16)
        self.print_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        icon8 = QIcon()
        icon8.addFile(u":/icon/icons/export_outline.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.print_btn.setIcon(icon8)
        self.print_btn.setIconSize(QSize(22, 22))

        self.horizontalLayout_4.addWidget(self.print_btn)

        self.search_lineedit = QLineEdit(self.header_masterlist)
        self.search_lineedit.setObjectName(u"search_lineedit")
        self.search_lineedit.setMinimumSize(QSize(145, 29))
        self.search_lineedit.setFont(font12)
        self.search_lineedit.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.search_lineedit)

        self.search_btn = QPushButton(self.header_masterlist)
        self.search_btn.setObjectName(u"search_btn")
        self.search_btn.setStyleSheet(u"border: none;")
        icon9 = QIcon()
        icon9.addFile(u":/icon/icons/search_black.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.search_btn.setIcon(icon9)

        self.horizontalLayout_4.addWidget(self.search_btn)


        self.gridLayout_7.addLayout(self.horizontalLayout_4, 0, 8, 1, 2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(self.header_masterlist)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(104, 0))
        self.label_4.setMaximumSize(QSize(104, 36))
        self.label_4.setFont(font)

        self.horizontalLayout_3.addWidget(self.label_4)

        self.comboBox_gender = QComboBox(self.header_masterlist)
        self.comboBox_gender.addItem("")
        self.comboBox_gender.addItem("")
        self.comboBox_gender.addItem("")
        self.comboBox_gender.setObjectName(u"comboBox_gender")
        self.comboBox_gender.setMinimumSize(QSize(79, 27))
        self.comboBox_gender.setMaximumSize(QSize(79, 27))
        self.comboBox_gender.setFont(font16)
        self.comboBox_gender.setStyleSheet(u"#comboBox_gender {\n"
"    color: black;\n"
"	border: 1px solid black;\n"
"\n"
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

        self.horizontalLayout_3.addWidget(self.comboBox_gender)


        self.gridLayout_7.addLayout(self.horizontalLayout_3, 2, 5, 2, 1)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_5 = QLabel(self.header_masterlist)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMaximumSize(QSize(124, 36))
        self.label_5.setFont(font)

        self.horizontalLayout_6.addWidget(self.label_5)

        self.comboBox_barangay = QComboBox(self.header_masterlist)
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.addItem("")
        self.comboBox_barangay.setObjectName(u"comboBox_barangay")
        self.comboBox_barangay.setMinimumSize(QSize(161, 26))
        self.comboBox_barangay.setMaximumSize(QSize(161, 27))
        self.comboBox_barangay.setFont(font16)
        self.comboBox_barangay.setStyleSheet(u"#comboBox_barangay {\n"
"    border: 1px solid black;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_barangay::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_barangay::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox_barangay:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Background color for selected item */\n"
"    selection-color: black; /* Text color for selected item */\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::handle:vertical {\n"
"    ba"
                        "ckground-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::add-line:vertical,\n"
"#comboBox_barangay QAbstractItemView QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::add-page:vertical,\n"
"#comboBox_barangay QAbstractItemView QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::add-line:horizontal,\n"
"#comboBox_barangay QAbstractItemView QScrollBar::sub-line:horizontal {\n"
"    background"
                        ": none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::add-page:horizontal,\n"
"#comboBox_barangay QAbstractItemView QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"")

        self.horizontalLayout_6.addWidget(self.comboBox_barangay)


        self.gridLayout_7.addLayout(self.horizontalLayout_6, 2, 6, 2, 3)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_11 = QLabel(self.header_masterlist)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font11)

        self.verticalLayout_8.addWidget(self.label_11)

        self.from_calendar = QDateEdit(self.header_masterlist)
        self.from_calendar.setObjectName(u"from_calendar")
        self.from_calendar.setMinimumSize(QSize(110, 23))
        self.from_calendar.setMaximumSize(QSize(110, 23))
        self.from_calendar.setFont(font12)
        self.from_calendar.setStyleSheet(u"    QSpinBox {\n"
"        min-width: 65px;  /* Set minimum width for the year spin box */\n"
"    }")
        self.from_calendar.setCalendarPopup(True)

        self.verticalLayout_8.addWidget(self.from_calendar)


        self.gridLayout_7.addLayout(self.verticalLayout_8, 0, 3, 2, 1)

        self.horizontalSpacer = QSpacerItem(120, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_7.addItem(self.horizontalSpacer, 3, 1, 1, 1)

        self.splitter_2 = QSplitter(self.header_masterlist)
        self.splitter_2.setObjectName(u"splitter_2")
        self.splitter_2.setOrientation(Qt.Orientation.Horizontal)
        self.add_btn = QPushButton(self.splitter_2)
        self.add_btn.setObjectName(u"add_btn")
        self.add_btn.setMinimumSize(QSize(70, 30))
        self.add_btn.setMaximumSize(QSize(70, 30))
        self.add_btn.setFont(font13)
        self.add_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #28A745; /* Button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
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
        icon10 = QIcon()
        icon10.addFile(u":/icon/icons/add_outline.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_btn.setIcon(icon10)
        self.add_btn.setIconSize(QSize(20, 20))
        self.splitter_2.addWidget(self.add_btn)
        self.edit_btn = QPushButton(self.splitter_2)
        self.edit_btn.setObjectName(u"edit_btn")
        self.edit_btn.setMinimumSize(QSize(57, 30))
        self.edit_btn.setMaximumSize(QSize(57, 30))
        self.edit_btn.setFont(font13)
        self.edit_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #FFA726; /* Button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #FF9800; /* Darker background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #FB8C00; /* Background color when pressed */\n"
"}\n"
"")
        icon11 = QIcon()
        icon11.addFile(u":/icon/icons/edit_outline.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.edit_btn.setIcon(icon11)
        self.edit_btn.setIconSize(QSize(20, 20))
        self.splitter_2.addWidget(self.edit_btn)
        self.delete_btn = QPushButton(self.splitter_2)
        self.delete_btn.setObjectName(u"delete_btn")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.delete_btn.sizePolicy().hasHeightForWidth())
        self.delete_btn.setSizePolicy(sizePolicy)
        self.delete_btn.setMinimumSize(QSize(77, 30))
        self.delete_btn.setMaximumSize(QSize(77, 30))
        self.delete_btn.setFont(font13)
        self.delete_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: #DC3545; /* Button background color */\n"
"    color: #ffffff;                     /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #C82333; /* Darker background when hovered */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color:#BD2130; /* Background color when pressed */\n"
"}\n"
"")
        icon12 = QIcon()
        icon12.addFile(u":/icon/icons/delete.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.delete_btn.setIcon(icon12)
        self.splitter_2.addWidget(self.delete_btn)

        self.gridLayout_7.addWidget(self.splitter_2, 2, 0, 2, 1)

        self.horizontalSpacer_4 = QSpacerItem(17, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.gridLayout_7.addItem(self.horizontalSpacer_4, 0, 7, 1, 1)


        self.gridLayout.addWidget(self.header_masterlist, 0, 0, 1, 1)

        self.tableWidget = QTableWidget(self.widget_4)
        if (self.tableWidget.columnCount() < 15):
            self.tableWidget.setColumnCount(15)
        font17 = QFont()
        font17.setFamilies([u"Poppins"])
        font17.setPointSize(11)
        font17.setWeight(QFont.DemiBold)
        font17.setKerning(True)
        __qtablewidgetitem6 = QTableWidgetItem()
        __qtablewidgetitem6.setFont(font17);
        __qtablewidgetitem6.setBackground(QColor(66, 66, 66));
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem6)
        font18 = QFont()
        font18.setFamilies([u"Poppins"])
        font18.setPointSize(11)
        font18.setWeight(QFont.DemiBold)
        __qtablewidgetitem7 = QTableWidgetItem()
        __qtablewidgetitem7.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        __qtablewidgetitem8.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        __qtablewidgetitem9.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        __qtablewidgetitem10.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        __qtablewidgetitem11.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(5, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        __qtablewidgetitem12.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(6, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        __qtablewidgetitem13.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(7, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        __qtablewidgetitem14.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(8, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        __qtablewidgetitem15.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(9, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        __qtablewidgetitem16.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(10, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        __qtablewidgetitem17.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(11, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        __qtablewidgetitem18.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(12, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        __qtablewidgetitem19.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(13, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        __qtablewidgetitem20.setFont(font18);
        self.tableWidget.setHorizontalHeaderItem(14, __qtablewidgetitem20)
        if (self.tableWidget.rowCount() < 18):
            self.tableWidget.setRowCount(18)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(0, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(1, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(2, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(3, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(4, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(5, __qtablewidgetitem26)
        __qtablewidgetitem27 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(6, __qtablewidgetitem27)
        __qtablewidgetitem28 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(7, __qtablewidgetitem28)
        __qtablewidgetitem29 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(8, __qtablewidgetitem29)
        __qtablewidgetitem30 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(9, __qtablewidgetitem30)
        __qtablewidgetitem31 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(10, __qtablewidgetitem31)
        __qtablewidgetitem32 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(11, __qtablewidgetitem32)
        __qtablewidgetitem33 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(12, __qtablewidgetitem33)
        __qtablewidgetitem34 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(13, __qtablewidgetitem34)
        __qtablewidgetitem35 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(14, __qtablewidgetitem35)
        __qtablewidgetitem36 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(15, __qtablewidgetitem36)
        __qtablewidgetitem37 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(16, __qtablewidgetitem37)
        __qtablewidgetitem38 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(17, __qtablewidgetitem38)
        self.tableWidget.setObjectName(u"tableWidget")
        font19 = QFont()
        font19.setFamilies([u"Arial"])
        font19.setPointSize(12)
        self.tableWidget.setFont(font19)
        self.tableWidget.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.tableWidget.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"	border: none;\n"
"gridline-color: rgb(189, 189, 189)  /* Color of the gridlines between cells */\n"
"\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgb(111, 188, 255);\n"
"    color: black;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTabl"
                        "eWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgb(148, 205, 255);  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color is readable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: rgb(148, 205, 255);  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")
        self.tableWidget.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked)
        self.tableWidget.setAlternatingRowColors(False)
        self.tableWidget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableWidget.setSortingEnabled(True)
        self.tableWidget.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget.horizontalHeader().setProperty(u"showSortIndicator", True)

        self.gridLayout.addWidget(self.tableWidget, 1, 0, 1, 1)


        self.gridLayout_8.addWidget(self.widget_4, 1, 0, 1, 1)


        self.gridLayout_3.addWidget(self.widget_3, 1, 0, 1, 1)

        self.horizontal_line = QFrame(self.record_frame)
        self.horizontal_line.setObjectName(u"horizontal_line")
        self.horizontal_line.setStyleSheet(u"")
        self.horizontal_line.setFrameShape(QFrame.Shape.HLine)
        self.horizontal_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_3.addWidget(self.horizontal_line, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.record_frame)
        self.settings_frame = QWidget()
        self.settings_frame.setObjectName(u"settings_frame")
        self.settings_frame.setStyleSheet(u"color:black;")
        self.gridLayout_5 = QGridLayout(self.settings_frame)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.widget_6 = QWidget(self.settings_frame)
        self.widget_6.setObjectName(u"widget_6")
        self.gridLayout_12 = QGridLayout(self.widget_6)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.widget_7 = QWidget(self.widget_6)
        self.widget_7.setObjectName(u"widget_7")
        self.gridLayout_13 = QGridLayout(self.widget_7)
        self.gridLayout_13.setObjectName(u"gridLayout_13")
        self.header_masterlist_2 = QWidget(self.widget_7)
        self.header_masterlist_2.setObjectName(u"header_masterlist_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.header_masterlist_2.sizePolicy().hasHeightForWidth())
        self.header_masterlist_2.setSizePolicy(sizePolicy1)
        self.header_masterlist_2.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.horizontalLayout_5 = QHBoxLayout(self.header_masterlist_2)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_15 = QLabel(self.header_masterlist_2)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setFont(font15)
        self.label_15.setStyleSheet(u"color: black;")

        self.horizontalLayout_5.addWidget(self.label_15)

        self.label_6 = QLabel(self.header_masterlist_2)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(100, 36))
        self.label_6.setFont(font)

        self.horizontalLayout_5.addWidget(self.label_6)

        self.comboBox_month = QComboBox(self.header_masterlist_2)
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.addItem("")
        self.comboBox_month.setObjectName(u"comboBox_month")
        self.comboBox_month.setMinimumSize(QSize(161, 26))
        self.comboBox_month.setMaximumSize(QSize(161, 27))
        self.comboBox_month.setFont(font16)
        self.comboBox_month.setStyleSheet(u"#comboBox_month {\n"
"    border: 1px solid black;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_month QLineEdit {\n"
"    color: black;\n"
"}\n"
"#comboBox_month::drop-down {\n"
"    border: 0px;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_month::down-arrow {\n"
"    image: url(:/icon/icons/arrow-down-sign-to-navigate.png);\n"
"    width: 13px;\n"
"    height: 13px;\n"
"    margin-right: 15px;\n"
"}\n"
"\n"
"#comboBox_month:on {\n"
"    border: 4px solid #c2dbfe;\n"
"    color: black;\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView {\n"
"    color: black; /* Text color for the items in the dropdown list */\n"
"    border: 1px solid gray;\n"
"    selection-background-color: #c2dbfe; /* Background color for selected item */\n"
"    selection-color: black; /* Text color for selected item */\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView Q"
                        "ScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView QScrollBar::add-line:vertical,\n"
"#comboBox_month QAbstractItemView QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView QScrollBar::add-page:vertical,\n"
"#comboBox_month QAbstractItemView QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"#comboBox_barangay QAbstractItemView QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView QScrollBar::add-line:horizontal,\n"
"#comboBox_month QAbstractItemView QScrollBar::sub-line:horizontal"
                        " {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"#comboBox_month QAbstractItemView QScrollBar::add-page:horizontal,\n"
"#comboBox_month QAbstractItemView QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"")
        self.comboBox_month.setDuplicatesEnabled(False)

        self.horizontalLayout_5.addWidget(self.comboBox_month)

        self.payroll_btn = QPushButton(self.header_masterlist_2)
        self.payroll_btn.setObjectName(u"payroll_btn")
        self.payroll_btn.setMinimumSize(QSize(165, 30))
        self.payroll_btn.setMaximumSize(QSize(85, 30))
        self.payroll_btn.setFont(font16)
        self.payroll_btn.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        self.payroll_btn.setIcon(icon8)
        self.payroll_btn.setIconSize(QSize(25, 25))

        self.horizontalLayout_5.addWidget(self.payroll_btn)


        self.gridLayout_13.addWidget(self.header_masterlist_2, 0, 0, 1, 1)

        self.widget_8 = QWidget(self.widget_7)
        self.widget_8.setObjectName(u"widget_8")
        self.widget_14 = QWidget(self.widget_8)
        self.widget_14.setObjectName(u"widget_14")
        self.widget_14.setGeometry(QRect(380, 300, 361, 281))
        self.widget_14.setMinimumSize(QSize(361, 281))
        self.widget_14.setMaximumSize(QSize(361, 281))
        self.widget_14.setStyleSheet(u"")
        self.label_18 = QLabel(self.widget_14)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setGeometry(QRect(20, 10, 218, 28))
        sizePolicy.setHeightForWidth(self.label_18.sizePolicy().hasHeightForWidth())
        self.label_18.setSizePolicy(sizePolicy)
        self.label_18.setMinimumSize(QSize(218, 28))
        self.label_18.setMaximumSize(QSize(218, 28))
        font20 = QFont()
        font20.setFamilies([u"Poppins"])
        font20.setPointSize(12)
        self.label_18.setFont(font20)
        self.print_btn_gsis = QPushButton(self.widget_14)
        self.print_btn_gsis.setObjectName(u"print_btn_gsis")
        self.print_btn_gsis.setGeometry(QRect(260, 10, 85, 30))
        self.print_btn_gsis.setMinimumSize(QSize(85, 30))
        self.print_btn_gsis.setMaximumSize(QSize(85, 30))
        self.print_btn_gsis.setFont(font16)
        self.print_btn_gsis.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        self.print_btn_gsis.setIcon(icon8)
        self.print_btn_gsis.setIconSize(QSize(25, 25))
        self.tableWidget_gsis = QTableWidget(self.widget_14)
        if (self.tableWidget_gsis.columnCount() < 4):
            self.tableWidget_gsis.setColumnCount(4)
        __qtablewidgetitem39 = QTableWidgetItem()
        __qtablewidgetitem39.setFont(font);
        self.tableWidget_gsis.setHorizontalHeaderItem(0, __qtablewidgetitem39)
        __qtablewidgetitem40 = QTableWidgetItem()
        __qtablewidgetitem40.setFont(font);
        self.tableWidget_gsis.setHorizontalHeaderItem(1, __qtablewidgetitem40)
        __qtablewidgetitem41 = QTableWidgetItem()
        __qtablewidgetitem41.setFont(font);
        self.tableWidget_gsis.setHorizontalHeaderItem(2, __qtablewidgetitem41)
        __qtablewidgetitem42 = QTableWidgetItem()
        __qtablewidgetitem42.setFont(font);
        self.tableWidget_gsis.setHorizontalHeaderItem(3, __qtablewidgetitem42)
        if (self.tableWidget_gsis.rowCount() < 18):
            self.tableWidget_gsis.setRowCount(18)
        __qtablewidgetitem43 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(0, __qtablewidgetitem43)
        __qtablewidgetitem44 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(1, __qtablewidgetitem44)
        __qtablewidgetitem45 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(2, __qtablewidgetitem45)
        __qtablewidgetitem46 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(3, __qtablewidgetitem46)
        __qtablewidgetitem47 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(4, __qtablewidgetitem47)
        __qtablewidgetitem48 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(5, __qtablewidgetitem48)
        __qtablewidgetitem49 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(6, __qtablewidgetitem49)
        __qtablewidgetitem50 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(7, __qtablewidgetitem50)
        __qtablewidgetitem51 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(8, __qtablewidgetitem51)
        __qtablewidgetitem52 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(9, __qtablewidgetitem52)
        __qtablewidgetitem53 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(10, __qtablewidgetitem53)
        __qtablewidgetitem54 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(11, __qtablewidgetitem54)
        __qtablewidgetitem55 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(12, __qtablewidgetitem55)
        __qtablewidgetitem56 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(13, __qtablewidgetitem56)
        __qtablewidgetitem57 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(14, __qtablewidgetitem57)
        __qtablewidgetitem58 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(15, __qtablewidgetitem58)
        __qtablewidgetitem59 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(16, __qtablewidgetitem59)
        __qtablewidgetitem60 = QTableWidgetItem()
        self.tableWidget_gsis.setVerticalHeaderItem(17, __qtablewidgetitem60)
        __qtablewidgetitem61 = QTableWidgetItem()
        self.tableWidget_gsis.setItem(0, 0, __qtablewidgetitem61)
        __qtablewidgetitem62 = QTableWidgetItem()
        self.tableWidget_gsis.setItem(0, 1, __qtablewidgetitem62)
        __qtablewidgetitem63 = QTableWidgetItem()
        self.tableWidget_gsis.setItem(1, 0, __qtablewidgetitem63)
        self.tableWidget_gsis.setObjectName(u"tableWidget_gsis")
        self.tableWidget_gsis.setEnabled(True)
        self.tableWidget_gsis.setGeometry(QRect(10, 44, 350, 231))
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.tableWidget_gsis.sizePolicy().hasHeightForWidth())
        self.tableWidget_gsis.setSizePolicy(sizePolicy2)
        self.tableWidget_gsis.setMinimumSize(QSize(350, 231))
        self.tableWidget_gsis.setMaximumSize(QSize(350, 231))
        font21 = QFont()
        font21.setFamilies([u"Arial"])
        font21.setPointSize(11)
        self.tableWidget_gsis.setFont(font21)
        self.tableWidget_gsis.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.tableWidget_gsis.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"	border: none;\n"
"	gridline-color: black;  /* Color of the gridlines between cells */\n"
"}\n"
"\n"
"        QTableWidget::item:first-child {\n"
"            border-left: 1px solid black;  /* Ensure the first column has a left border */\n"
"        }\n"
"\n"
"QHeaderView::section {\n"
"    background-color:  #7dc7f0;\n"
"    color: black;\n"
"    padding: 5px;\n"
"    background-color: rgb(111, 188, 255);\n"
"	border: 1px solid black;  /* Border for table headers */\n"
"\n"
"}\n"
"\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:ve"
                        "rtical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #E3F2FD;  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color"
                        " is readable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: #E3F2FD;  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")
        self.tableWidget_gsis.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked)
        self.tableWidget_gsis.setAlternatingRowColors(False)
        self.tableWidget_gsis.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget_gsis.setShowGrid(True)
        self.tableWidget_gsis.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableWidget_gsis.setSortingEnabled(True)
        self.tableWidget_gsis.horizontalHeader().setVisible(True)
        self.tableWidget_gsis.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget_gsis.horizontalHeader().setProperty(u"showSortIndicator", True)
        self.tableWidget_gsis.horizontalHeader().setStretchLastSection(False)
        self.tableWidget_gsis.verticalHeader().setVisible(False)
        self.tableWidget_gsis.verticalHeader().setCascadingSectionResizes(False)
        self.tableWidget_gsis.verticalHeader().setHighlightSections(True)
        self.tableWidget_gsis.verticalHeader().setProperty(u"showSortIndicator", False)
        self.widget_15 = QWidget(self.widget_8)
        self.widget_15.setObjectName(u"widget_15")
        self.widget_15.setGeometry(QRect(0, 300, 361, 281))
        self.widget_15.setMinimumSize(QSize(361, 281))
        self.widget_15.setMaximumSize(QSize(361, 281))
        self.widget_15.setStyleSheet(u"")
        self.label_10 = QLabel(self.widget_15)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(10, 10, 218, 28))
        sizePolicy.setHeightForWidth(self.label_10.sizePolicy().hasHeightForWidth())
        self.label_10.setSizePolicy(sizePolicy)
        self.label_10.setMinimumSize(QSize(218, 28))
        self.label_10.setMaximumSize(QSize(218, 28))
        self.label_10.setFont(font20)
        self.tableWidget_sss = QTableWidget(self.widget_15)
        if (self.tableWidget_sss.columnCount() < 4):
            self.tableWidget_sss.setColumnCount(4)
        __qtablewidgetitem64 = QTableWidgetItem()
        __qtablewidgetitem64.setFont(font);
        self.tableWidget_sss.setHorizontalHeaderItem(0, __qtablewidgetitem64)
        __qtablewidgetitem65 = QTableWidgetItem()
        __qtablewidgetitem65.setFont(font);
        self.tableWidget_sss.setHorizontalHeaderItem(1, __qtablewidgetitem65)
        __qtablewidgetitem66 = QTableWidgetItem()
        __qtablewidgetitem66.setFont(font);
        self.tableWidget_sss.setHorizontalHeaderItem(2, __qtablewidgetitem66)
        __qtablewidgetitem67 = QTableWidgetItem()
        __qtablewidgetitem67.setFont(font);
        self.tableWidget_sss.setHorizontalHeaderItem(3, __qtablewidgetitem67)
        if (self.tableWidget_sss.rowCount() < 18):
            self.tableWidget_sss.setRowCount(18)
        __qtablewidgetitem68 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(0, __qtablewidgetitem68)
        __qtablewidgetitem69 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(1, __qtablewidgetitem69)
        __qtablewidgetitem70 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(2, __qtablewidgetitem70)
        __qtablewidgetitem71 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(3, __qtablewidgetitem71)
        __qtablewidgetitem72 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(4, __qtablewidgetitem72)
        __qtablewidgetitem73 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(5, __qtablewidgetitem73)
        __qtablewidgetitem74 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(6, __qtablewidgetitem74)
        __qtablewidgetitem75 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(7, __qtablewidgetitem75)
        __qtablewidgetitem76 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(8, __qtablewidgetitem76)
        __qtablewidgetitem77 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(9, __qtablewidgetitem77)
        __qtablewidgetitem78 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(10, __qtablewidgetitem78)
        __qtablewidgetitem79 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(11, __qtablewidgetitem79)
        __qtablewidgetitem80 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(12, __qtablewidgetitem80)
        __qtablewidgetitem81 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(13, __qtablewidgetitem81)
        __qtablewidgetitem82 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(14, __qtablewidgetitem82)
        __qtablewidgetitem83 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(15, __qtablewidgetitem83)
        __qtablewidgetitem84 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(16, __qtablewidgetitem84)
        __qtablewidgetitem85 = QTableWidgetItem()
        self.tableWidget_sss.setVerticalHeaderItem(17, __qtablewidgetitem85)
        __qtablewidgetitem86 = QTableWidgetItem()
        self.tableWidget_sss.setItem(0, 0, __qtablewidgetitem86)
        __qtablewidgetitem87 = QTableWidgetItem()
        self.tableWidget_sss.setItem(0, 1, __qtablewidgetitem87)
        __qtablewidgetitem88 = QTableWidgetItem()
        self.tableWidget_sss.setItem(1, 0, __qtablewidgetitem88)
        self.tableWidget_sss.setObjectName(u"tableWidget_sss")
        self.tableWidget_sss.setEnabled(True)
        self.tableWidget_sss.setGeometry(QRect(0, 44, 350, 231))
        sizePolicy2.setHeightForWidth(self.tableWidget_sss.sizePolicy().hasHeightForWidth())
        self.tableWidget_sss.setSizePolicy(sizePolicy2)
        self.tableWidget_sss.setMinimumSize(QSize(350, 231))
        self.tableWidget_sss.setMaximumSize(QSize(350, 231))
        self.tableWidget_sss.setFont(font21)
        self.tableWidget_sss.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.tableWidget_sss.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"	border: none;\n"
"	gridline-color: black;  /* Color of the gridlines between cells */\n"
"}\n"
"\n"
"        QTableWidget::item:first-child {\n"
"            border-left: 1px solid black;  /* Ensure the first column has a left border */\n"
"        }\n"
"\n"
"QHeaderView::section {\n"
"    background-color:  #7dc7f0;\n"
"    color: black;\n"
"    padding: 5px;\n"
"    background-color: rgb(111, 188, 255);\n"
"	border: 1px solid black;  /* Border for table headers */\n"
"\n"
"}\n"
"\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:ve"
                        "rtical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #E3F2FD;  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color"
                        " is readable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: #E3F2FD;  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")
        self.tableWidget_sss.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked)
        self.tableWidget_sss.setAlternatingRowColors(False)
        self.tableWidget_sss.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget_sss.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableWidget_sss.setSortingEnabled(True)
        self.tableWidget_sss.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget_sss.horizontalHeader().setProperty(u"showSortIndicator", True)
        self.tableWidget_sss.verticalHeader().setVisible(False)
        self.print_btn_sss = QPushButton(self.widget_15)
        self.print_btn_sss.setObjectName(u"print_btn_sss")
        self.print_btn_sss.setGeometry(QRect(250, 10, 85, 30))
        self.print_btn_sss.setMinimumSize(QSize(85, 30))
        self.print_btn_sss.setMaximumSize(QSize(85, 30))
        self.print_btn_sss.setFont(font16)
        self.print_btn_sss.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        self.print_btn_sss.setIcon(icon8)
        self.print_btn_sss.setIconSize(QSize(25, 25))
        self.widget_16 = QWidget(self.widget_8)
        self.widget_16.setObjectName(u"widget_16")
        self.widget_16.setGeometry(QRect(0, 10, 361, 281))
        self.widget_16.setStyleSheet(u"")
        self.print_btn_barangay = QPushButton(self.widget_16)
        self.print_btn_barangay.setObjectName(u"print_btn_barangay")
        self.print_btn_barangay.setGeometry(QRect(260, 10, 85, 30))
        self.print_btn_barangay.setMinimumSize(QSize(85, 30))
        self.print_btn_barangay.setMaximumSize(QSize(85, 30))
        self.print_btn_barangay.setFont(font16)
        self.print_btn_barangay.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        self.print_btn_barangay.setIcon(icon8)
        self.print_btn_barangay.setIconSize(QSize(25, 25))
        self.tableWidget_summary = QTableWidget(self.widget_16)
        if (self.tableWidget_summary.columnCount() < 4):
            self.tableWidget_summary.setColumnCount(4)
        __qtablewidgetitem89 = QTableWidgetItem()
        __qtablewidgetitem89.setFont(font);
        self.tableWidget_summary.setHorizontalHeaderItem(0, __qtablewidgetitem89)
        __qtablewidgetitem90 = QTableWidgetItem()
        __qtablewidgetitem90.setFont(font);
        self.tableWidget_summary.setHorizontalHeaderItem(1, __qtablewidgetitem90)
        __qtablewidgetitem91 = QTableWidgetItem()
        __qtablewidgetitem91.setFont(font);
        self.tableWidget_summary.setHorizontalHeaderItem(2, __qtablewidgetitem91)
        __qtablewidgetitem92 = QTableWidgetItem()
        __qtablewidgetitem92.setFont(font);
        self.tableWidget_summary.setHorizontalHeaderItem(3, __qtablewidgetitem92)
        if (self.tableWidget_summary.rowCount() < 18):
            self.tableWidget_summary.setRowCount(18)
        __qtablewidgetitem93 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(0, __qtablewidgetitem93)
        __qtablewidgetitem94 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(1, __qtablewidgetitem94)
        __qtablewidgetitem95 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(2, __qtablewidgetitem95)
        __qtablewidgetitem96 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(3, __qtablewidgetitem96)
        __qtablewidgetitem97 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(4, __qtablewidgetitem97)
        __qtablewidgetitem98 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(5, __qtablewidgetitem98)
        __qtablewidgetitem99 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(6, __qtablewidgetitem99)
        __qtablewidgetitem100 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(7, __qtablewidgetitem100)
        __qtablewidgetitem101 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(8, __qtablewidgetitem101)
        __qtablewidgetitem102 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(9, __qtablewidgetitem102)
        __qtablewidgetitem103 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(10, __qtablewidgetitem103)
        __qtablewidgetitem104 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(11, __qtablewidgetitem104)
        __qtablewidgetitem105 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(12, __qtablewidgetitem105)
        __qtablewidgetitem106 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(13, __qtablewidgetitem106)
        __qtablewidgetitem107 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(14, __qtablewidgetitem107)
        __qtablewidgetitem108 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(15, __qtablewidgetitem108)
        __qtablewidgetitem109 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(16, __qtablewidgetitem109)
        __qtablewidgetitem110 = QTableWidgetItem()
        self.tableWidget_summary.setVerticalHeaderItem(17, __qtablewidgetitem110)
        __qtablewidgetitem111 = QTableWidgetItem()
        self.tableWidget_summary.setItem(0, 0, __qtablewidgetitem111)
        __qtablewidgetitem112 = QTableWidgetItem()
        self.tableWidget_summary.setItem(0, 1, __qtablewidgetitem112)
        __qtablewidgetitem113 = QTableWidgetItem()
        self.tableWidget_summary.setItem(1, 0, __qtablewidgetitem113)
        self.tableWidget_summary.setObjectName(u"tableWidget_summary")
        self.tableWidget_summary.setEnabled(True)
        self.tableWidget_summary.setGeometry(QRect(10, 44, 350, 231))
        sizePolicy2.setHeightForWidth(self.tableWidget_summary.sizePolicy().hasHeightForWidth())
        self.tableWidget_summary.setSizePolicy(sizePolicy2)
        self.tableWidget_summary.setMinimumSize(QSize(350, 231))
        self.tableWidget_summary.setMaximumSize(QSize(350, 231))
        self.tableWidget_summary.setFont(font21)
        self.tableWidget_summary.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.tableWidget_summary.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"	border: none;\n"
"	gridline-color: black;  /* Color of the gridlines between cells */\n"
"}\n"
"\n"
"        QTableWidget::item:first-child {\n"
"            border-left: 1px solid black;  /* Ensure the first column has a left border */\n"
"        }\n"
"\n"
"QHeaderView::section {\n"
"    background-color:  #7dc7f0;\n"
"    color: black;\n"
"    padding: 5px;\n"
"    background-color: rgb(111, 188, 255);\n"
"	border: 1px solid black;  /* Border for table headers */\n"
"\n"
"}\n"
"\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:ve"
                        "rtical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #E3F2FD;  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color"
                        " is readable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: #E3F2FD;  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")
        self.tableWidget_summary.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked)
        self.tableWidget_summary.setAlternatingRowColors(False)
        self.tableWidget_summary.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget_summary.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableWidget_summary.setSortingEnabled(True)
        self.tableWidget_summary.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget_summary.horizontalHeader().setProperty(u"showSortIndicator", True)
        self.tableWidget_summary.verticalHeader().setVisible(False)
        self.label = QLabel(self.widget_16)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(20, 10, 218, 28))
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setMinimumSize(QSize(218, 28))
        self.label.setMaximumSize(QSize(218, 28))
        self.label.setFont(font20)
        self.widget_17 = QWidget(self.widget_8)
        self.widget_17.setObjectName(u"widget_17")
        self.widget_17.setGeometry(QRect(760, 10, 381, 281))
        self.widget_17.setMinimumSize(QSize(361, 281))
        self.widget_17.setStyleSheet(u"")
        self.label_16 = QLabel(self.widget_17)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setGeometry(QRect(20, 10, 250, 28))
        sizePolicy.setHeightForWidth(self.label_16.sizePolicy().hasHeightForWidth())
        self.label_16.setSizePolicy(sizePolicy)
        self.label_16.setMinimumSize(QSize(250, 28))
        self.label_16.setMaximumSize(QSize(250, 28))
        self.label_16.setFont(font20)
        self.print_btn_socpen = QPushButton(self.widget_17)
        self.print_btn_socpen.setObjectName(u"print_btn_socpen")
        self.print_btn_socpen.setGeometry(QRect(280, 10, 85, 30))
        self.print_btn_socpen.setMinimumSize(QSize(85, 30))
        self.print_btn_socpen.setMaximumSize(QSize(85, 30))
        self.print_btn_socpen.setFont(font16)
        self.print_btn_socpen.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        self.print_btn_socpen.setIcon(icon8)
        self.print_btn_socpen.setIconSize(QSize(25, 25))
        self.tableWidget_socpen = QTableWidget(self.widget_17)
        if (self.tableWidget_socpen.columnCount() < 3):
            self.tableWidget_socpen.setColumnCount(3)
        __qtablewidgetitem114 = QTableWidgetItem()
        __qtablewidgetitem114.setFont(font);
        self.tableWidget_socpen.setHorizontalHeaderItem(0, __qtablewidgetitem114)
        __qtablewidgetitem115 = QTableWidgetItem()
        __qtablewidgetitem115.setFont(font);
        self.tableWidget_socpen.setHorizontalHeaderItem(1, __qtablewidgetitem115)
        __qtablewidgetitem116 = QTableWidgetItem()
        __qtablewidgetitem116.setFont(font);
        self.tableWidget_socpen.setHorizontalHeaderItem(2, __qtablewidgetitem116)
        if (self.tableWidget_socpen.rowCount() < 18):
            self.tableWidget_socpen.setRowCount(18)
        __qtablewidgetitem117 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(0, __qtablewidgetitem117)
        __qtablewidgetitem118 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(1, __qtablewidgetitem118)
        __qtablewidgetitem119 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(2, __qtablewidgetitem119)
        __qtablewidgetitem120 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(3, __qtablewidgetitem120)
        __qtablewidgetitem121 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(4, __qtablewidgetitem121)
        __qtablewidgetitem122 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(5, __qtablewidgetitem122)
        __qtablewidgetitem123 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(6, __qtablewidgetitem123)
        __qtablewidgetitem124 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(7, __qtablewidgetitem124)
        __qtablewidgetitem125 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(8, __qtablewidgetitem125)
        __qtablewidgetitem126 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(9, __qtablewidgetitem126)
        __qtablewidgetitem127 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(10, __qtablewidgetitem127)
        __qtablewidgetitem128 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(11, __qtablewidgetitem128)
        __qtablewidgetitem129 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(12, __qtablewidgetitem129)
        __qtablewidgetitem130 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(13, __qtablewidgetitem130)
        __qtablewidgetitem131 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(14, __qtablewidgetitem131)
        __qtablewidgetitem132 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(15, __qtablewidgetitem132)
        __qtablewidgetitem133 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(16, __qtablewidgetitem133)
        __qtablewidgetitem134 = QTableWidgetItem()
        self.tableWidget_socpen.setVerticalHeaderItem(17, __qtablewidgetitem134)
        __qtablewidgetitem135 = QTableWidgetItem()
        self.tableWidget_socpen.setItem(0, 0, __qtablewidgetitem135)
        __qtablewidgetitem136 = QTableWidgetItem()
        self.tableWidget_socpen.setItem(0, 1, __qtablewidgetitem136)
        __qtablewidgetitem137 = QTableWidgetItem()
        self.tableWidget_socpen.setItem(1, 0, __qtablewidgetitem137)
        self.tableWidget_socpen.setObjectName(u"tableWidget_socpen")
        self.tableWidget_socpen.setEnabled(True)
        self.tableWidget_socpen.setGeometry(QRect(10, 44, 365, 231))
        sizePolicy2.setHeightForWidth(self.tableWidget_socpen.sizePolicy().hasHeightForWidth())
        self.tableWidget_socpen.setSizePolicy(sizePolicy2)
        self.tableWidget_socpen.setMinimumSize(QSize(365, 231))
        self.tableWidget_socpen.setMaximumSize(QSize(365, 231))
        self.tableWidget_socpen.setFont(font21)
        self.tableWidget_socpen.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.tableWidget_socpen.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"	border: none;\n"
"	gridline-color: black;  /* Color of the gridlines between cells */\n"
"}\n"
"\n"
"        QTableWidget::item:first-child {\n"
"            border-left: 1px solid black;  /* Ensure the first column has a left border */\n"
"        }\n"
"\n"
"QHeaderView::section {\n"
"    background-color:  #7dc7f0;\n"
"    color: black;\n"
"    padding: 5px;\n"
"    background-color: rgb(111, 188, 255);\n"
"	border: 1px solid black;  /* Border for table headers */\n"
"\n"
"}\n"
"\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:ve"
                        "rtical {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #E3F2FD;  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color"
                        " is readable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: #E3F2FD;  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")
        self.tableWidget_socpen.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked)
        self.tableWidget_socpen.setAlternatingRowColors(False)
        self.tableWidget_socpen.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget_socpen.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableWidget_socpen.setSortingEnabled(True)
        self.tableWidget_socpen.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget_socpen.horizontalHeader().setProperty(u"showSortIndicator", True)
        self.tableWidget_socpen.verticalHeader().setVisible(False)
        self.widget_18 = QWidget(self.widget_8)
        self.widget_18.setObjectName(u"widget_18")
        self.widget_18.setGeometry(QRect(380, 10, 361, 281))
        self.widget_18.setMinimumSize(QSize(361, 281))
        self.widget_18.setMaximumSize(QSize(361, 281))
        self.widget_18.setStyleSheet(u"")
        self.print_btn_age = QPushButton(self.widget_18)
        self.print_btn_age.setObjectName(u"print_btn_age")
        self.print_btn_age.setGeometry(QRect(240, 10, 85, 30))
        self.print_btn_age.setMinimumSize(QSize(85, 30))
        self.print_btn_age.setMaximumSize(QSize(85, 30))
        self.print_btn_age.setFont(font16)
        self.print_btn_age.setStyleSheet(u"/* Normal state */\n"
"QPushButton {\n"
"    background-color: rgb(0, 149, 223); /* Button background color */\n"
"    color: #ffffff;            /* Font color set to white */\n"
"    padding: 5px;\n"
"    border-radius: 3px;\n"
"    border: none;              /* Remove default border */\n"
"}\n"
"\n"
"/* Hovered state */\n"
"QPushButton:hover {\n"
"    background-color: #0056b3; /* Slightly darker blue for hover effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"\n"
"/* Pressed state */\n"
"QPushButton:pressed {\n"
"    background-color: #004080; /* Even darker blue for pressed effect */\n"
"    border: none;              /* Maintain the clean look */\n"
"}\n"
"")
        self.print_btn_age.setIcon(icon8)
        self.print_btn_age.setIconSize(QSize(25, 25))
        self.tableWidget_age = QTableWidget(self.widget_18)
        if (self.tableWidget_age.columnCount() < 4):
            self.tableWidget_age.setColumnCount(4)
        __qtablewidgetitem138 = QTableWidgetItem()
        __qtablewidgetitem138.setFont(font);
        self.tableWidget_age.setHorizontalHeaderItem(0, __qtablewidgetitem138)
        __qtablewidgetitem139 = QTableWidgetItem()
        __qtablewidgetitem139.setFont(font);
        self.tableWidget_age.setHorizontalHeaderItem(1, __qtablewidgetitem139)
        __qtablewidgetitem140 = QTableWidgetItem()
        __qtablewidgetitem140.setFont(font);
        self.tableWidget_age.setHorizontalHeaderItem(2, __qtablewidgetitem140)
        __qtablewidgetitem141 = QTableWidgetItem()
        __qtablewidgetitem141.setFont(font);
        self.tableWidget_age.setHorizontalHeaderItem(3, __qtablewidgetitem141)
        if (self.tableWidget_age.rowCount() < 5):
            self.tableWidget_age.setRowCount(5)
        __qtablewidgetitem142 = QTableWidgetItem()
        self.tableWidget_age.setVerticalHeaderItem(0, __qtablewidgetitem142)
        __qtablewidgetitem143 = QTableWidgetItem()
        self.tableWidget_age.setVerticalHeaderItem(1, __qtablewidgetitem143)
        __qtablewidgetitem144 = QTableWidgetItem()
        self.tableWidget_age.setVerticalHeaderItem(2, __qtablewidgetitem144)
        __qtablewidgetitem145 = QTableWidgetItem()
        self.tableWidget_age.setVerticalHeaderItem(3, __qtablewidgetitem145)
        __qtablewidgetitem146 = QTableWidgetItem()
        self.tableWidget_age.setVerticalHeaderItem(4, __qtablewidgetitem146)
        __qtablewidgetitem147 = QTableWidgetItem()
        self.tableWidget_age.setItem(0, 0, __qtablewidgetitem147)
        __qtablewidgetitem148 = QTableWidgetItem()
        self.tableWidget_age.setItem(0, 1, __qtablewidgetitem148)
        __qtablewidgetitem149 = QTableWidgetItem()
        self.tableWidget_age.setItem(1, 0, __qtablewidgetitem149)
        __qtablewidgetitem150 = QTableWidgetItem()
        self.tableWidget_age.setItem(2, 0, __qtablewidgetitem150)
        __qtablewidgetitem151 = QTableWidgetItem()
        self.tableWidget_age.setItem(3, 0, __qtablewidgetitem151)
        __qtablewidgetitem152 = QTableWidgetItem()
        self.tableWidget_age.setItem(4, 0, __qtablewidgetitem152)
        self.tableWidget_age.setObjectName(u"tableWidget_age")
        self.tableWidget_age.setEnabled(True)
        self.tableWidget_age.setGeometry(QRect(10, 44, 320, 231))
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.tableWidget_age.sizePolicy().hasHeightForWidth())
        self.tableWidget_age.setSizePolicy(sizePolicy3)
        self.tableWidget_age.setMinimumSize(QSize(320, 231))
        self.tableWidget_age.setMaximumSize(QSize(320, 231))
        self.tableWidget_age.setFont(font21)
        self.tableWidget_age.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.tableWidget_age.setStyleSheet(u"QTableWidget {\n"
"    color: black;\n"
"	text-align: center;\n"
"	border: none;\n"
"	gridline-color: black;  /* Color of the gridlines between cells */\n"
"}\n"
"\n"
"        QTableWidget::item:first-child {\n"
"            border-left: 1px solid black;  /* Ensure the first column has a left border */\n"
"        }\n"
"\n"
"QHeaderView::section {\n"
"    background-color:  #7dc7f0;\n"
"    color: black;\n"
"    padding: 5px;\n"
"    background-color: rgb(111, 188, 255);\n"
"	border: 1px solid black;  /* Border for table headers */\n"
"\n"
"}\n"
"QTableWidget {\n"
"    alternate-background-color: rgb(238, 252, 255);\n"
"}\n"
"\n"
"QTableWidget QScrollBar:vertical {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:vertical {\n"
"    background-color: #C0C0C0;\n"
"    min-height: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:vertical, \n"
"QTableWidget QScrollBar::sub-line:vertica"
                        "l {\n"
"    background: none;\n"
"    height: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:vertical, \n"
"QTableWidget QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget QScrollBar:horizontal {\n"
"    border: none;\n"
"    background-color: #F5F5F5;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::handle:horizontal {\n"
"    background-color: #C0C0C0;\n"
"    min-width: 30px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-line:horizontal, \n"
"QTableWidget QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"QTableWidget QScrollBar::add-page:horizontal, \n"
"QTableWidget QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #E3F2FD;  /* Light BLUE color for selected items */\n"
"    color: black;  /* Ensure text color is r"
                        "eadable against the light green background */\n"
"}\n"
"\n"
"QTableWidget::item:selected:!selected:focus {\n"
"    background-color: #E3F2FD;  /* Keep the light BLUE color when focus is not on selected items */\n"
"}\n"
"")
        self.tableWidget_age.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked)
        self.tableWidget_age.setAlternatingRowColors(False)
        self.tableWidget_age.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget_age.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableWidget_age.setSortingEnabled(False)
        self.tableWidget_age.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget_age.horizontalHeader().setProperty(u"showSortIndicator", False)
        self.tableWidget_age.verticalHeader().setVisible(False)
        self.label_2 = QLabel(self.widget_18)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(20, 10, 218, 28))
        sizePolicy.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy)
        self.label_2.setMinimumSize(QSize(218, 28))
        self.label_2.setMaximumSize(QSize(218, 28))
        self.label_2.setFont(font20)

        self.gridLayout_13.addWidget(self.widget_8, 1, 0, 1, 1)


        self.gridLayout_12.addWidget(self.widget_7, 1, 0, 1, 1)

        self.line = QFrame(self.widget_6)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_12.addWidget(self.line, 0, 0, 1, 1)


        self.gridLayout_5.addWidget(self.widget_6, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.settings_frame)

        self.verticalLayout_5.addWidget(self.stackedWidget)


        self.horizontalLayout_7.addWidget(self.rightside_widget_holder)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.collapse_btn.toggled.connect(self.icon_only_widget.setVisible)
        self.collapse_btn.toggled.connect(self.full_menu_widget.setHidden)
        self.dashboard_btn_1.toggled.connect(self.dashboard_btn_2.setChecked)
        self.records_btn_1.toggled.connect(self.records_btn_2.setChecked)
        self.settings_btn_1.toggled.connect(self.settings_btn_2.setChecked)
        self.logout_btn_1.toggled.connect(self.logout_btn_2.setChecked)
        self.dashboard_btn_2.toggled.connect(self.dashboard_btn_1.setChecked)
        self.records_btn_2.toggled.connect(self.records_btn_1.setChecked)
        self.settings_btn_2.toggled.connect(self.settings_btn_1.setChecked)
        self.logout_btn_2.toggled.connect(self.logout_btn_1.setChecked)

        self.records_btn_2.setDefault(False)
        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Senior Citizen Portal", None))
        self.logo1.setText("")
        self.dashboard_btn_1.setText("")
        self.records_btn_1.setText("")
        self.settings_btn_1.setText("")
        self.logout_btn_1.setText("")
        self.logout_btn_2.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
        self.logo_2.setText("")
        self.lgu_boac.setText(QCoreApplication.translate("MainWindow", u"LGU BOAC", None))
        self.senior_citizen_portal.setText(QCoreApplication.translate("MainWindow", u"Senior Citizen Portal", None))
        self.dashboard_btn_2.setText(QCoreApplication.translate("MainWindow", u"  Dashboard", None))
        self.records_btn_2.setText(QCoreApplication.translate("MainWindow", u"  Records", None))
        self.settings_btn_2.setText(QCoreApplication.translate("MainWindow", u"  Summary", None))
        self.collapse_btn.setText("")
        self.date_label.setText(QCoreApplication.translate("MainWindow", u"<date>", None))
        self.time_label.setText(QCoreApplication.translate("MainWindow", u"<time>", None))
        self.profile_btn.setText("")
        self.username_label.setText(QCoreApplication.translate("MainWindow", u"Senior Citizen Management System", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"TOTAL", None))
        self.label_9.setText("")
        self.total_dashboard.setText(QCoreApplication.translate("MainWindow", u"88", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"SOCIAL ", None))
        self.label_30.setText("")
        self.pension_total.setText(QCoreApplication.translate("MainWindow", u"88", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"PENSIONER", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"FEMALE", None))
        self.label_20.setText("")
        self.female_total.setText(QCoreApplication.translate("MainWindow", u"88", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"MALE", None))
        self.label_17.setText("")
        self.male_total.setText(QCoreApplication.translate("MainWindow", u"88", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Birthday Notice", None))
        ___qtablewidgetitem = self.table_birthday.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Name", None));
        ___qtablewidgetitem1 = self.table_birthday.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Birthday", None));
        ___qtablewidgetitem2 = self.table_birthday.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Age", None));

        __sortingEnabled = self.table_birthday.isSortingEnabled()
        self.table_birthday.setSortingEnabled(False)
        ___qtablewidgetitem3 = self.table_birthday.item(0, 0)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Blessious Joseph T. Landoy", None));
        ___qtablewidgetitem4 = self.table_birthday.item(0, 1)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"1999-10-19", None));
        ___qtablewidgetitem5 = self.table_birthday.item(0, 2)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"24", None));
        self.table_birthday.setSortingEnabled(__sortingEnabled)

        self.label_3.setText(QCoreApplication.translate("MainWindow", u" Masterlist", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"To:", None))
        self.comboBox_age.setItemText(0, "")
        self.comboBox_age.setItemText(1, QCoreApplication.translate("MainWindow", u"60", None))
        self.comboBox_age.setItemText(2, QCoreApplication.translate("MainWindow", u"61", None))
        self.comboBox_age.setItemText(3, QCoreApplication.translate("MainWindow", u"62", None))
        self.comboBox_age.setItemText(4, QCoreApplication.translate("MainWindow", u"63", None))
        self.comboBox_age.setItemText(5, QCoreApplication.translate("MainWindow", u"64", None))
        self.comboBox_age.setItemText(6, QCoreApplication.translate("MainWindow", u"65", None))
        self.comboBox_age.setItemText(7, QCoreApplication.translate("MainWindow", u"66", None))
        self.comboBox_age.setItemText(8, QCoreApplication.translate("MainWindow", u"67", None))
        self.comboBox_age.setItemText(9, QCoreApplication.translate("MainWindow", u"68", None))
        self.comboBox_age.setItemText(10, QCoreApplication.translate("MainWindow", u"69", None))
        self.comboBox_age.setItemText(11, QCoreApplication.translate("MainWindow", u"70", None))
        self.comboBox_age.setItemText(12, QCoreApplication.translate("MainWindow", u"71", None))
        self.comboBox_age.setItemText(13, QCoreApplication.translate("MainWindow", u"72", None))
        self.comboBox_age.setItemText(14, QCoreApplication.translate("MainWindow", u"73", None))
        self.comboBox_age.setItemText(15, QCoreApplication.translate("MainWindow", u"74", None))
        self.comboBox_age.setItemText(16, QCoreApplication.translate("MainWindow", u"75", None))
        self.comboBox_age.setItemText(17, QCoreApplication.translate("MainWindow", u"76", None))
        self.comboBox_age.setItemText(18, QCoreApplication.translate("MainWindow", u"77", None))
        self.comboBox_age.setItemText(19, QCoreApplication.translate("MainWindow", u"78", None))
        self.comboBox_age.setItemText(20, QCoreApplication.translate("MainWindow", u"79", None))
        self.comboBox_age.setItemText(21, QCoreApplication.translate("MainWindow", u"80", None))
        self.comboBox_age.setItemText(22, QCoreApplication.translate("MainWindow", u"81", None))
        self.comboBox_age.setItemText(23, QCoreApplication.translate("MainWindow", u"82", None))
        self.comboBox_age.setItemText(24, QCoreApplication.translate("MainWindow", u"83", None))
        self.comboBox_age.setItemText(25, QCoreApplication.translate("MainWindow", u"84", None))
        self.comboBox_age.setItemText(26, QCoreApplication.translate("MainWindow", u"85", None))
        self.comboBox_age.setItemText(27, QCoreApplication.translate("MainWindow", u"86", None))
        self.comboBox_age.setItemText(28, QCoreApplication.translate("MainWindow", u"87", None))
        self.comboBox_age.setItemText(29, QCoreApplication.translate("MainWindow", u"88", None))
        self.comboBox_age.setItemText(30, QCoreApplication.translate("MainWindow", u"89", None))
        self.comboBox_age.setItemText(31, QCoreApplication.translate("MainWindow", u"90", None))
        self.comboBox_age.setItemText(32, QCoreApplication.translate("MainWindow", u"91", None))
        self.comboBox_age.setItemText(33, QCoreApplication.translate("MainWindow", u"92", None))
        self.comboBox_age.setItemText(34, QCoreApplication.translate("MainWindow", u"93", None))
        self.comboBox_age.setItemText(35, QCoreApplication.translate("MainWindow", u"94", None))
        self.comboBox_age.setItemText(36, QCoreApplication.translate("MainWindow", u"95", None))
        self.comboBox_age.setItemText(37, QCoreApplication.translate("MainWindow", u"96", None))
        self.comboBox_age.setItemText(38, QCoreApplication.translate("MainWindow", u"97", None))
        self.comboBox_age.setItemText(39, QCoreApplication.translate("MainWindow", u"98", None))
        self.comboBox_age.setItemText(40, QCoreApplication.translate("MainWindow", u"99", None))
        self.comboBox_age.setItemText(41, QCoreApplication.translate("MainWindow", u"100", None))
        self.comboBox_age.setItemText(42, QCoreApplication.translate("MainWindow", u"101", None))
        self.comboBox_age.setItemText(43, QCoreApplication.translate("MainWindow", u"102", None))
        self.comboBox_age.setItemText(44, QCoreApplication.translate("MainWindow", u"103", None))
        self.comboBox_age.setItemText(45, QCoreApplication.translate("MainWindow", u"104", None))
        self.comboBox_age.setItemText(46, QCoreApplication.translate("MainWindow", u"105", None))
        self.comboBox_age.setItemText(47, QCoreApplication.translate("MainWindow", u"106", None))
        self.comboBox_age.setItemText(48, QCoreApplication.translate("MainWindow", u"107", None))
        self.comboBox_age.setItemText(49, QCoreApplication.translate("MainWindow", u"108", None))
        self.comboBox_age.setItemText(50, QCoreApplication.translate("MainWindow", u"109", None))
        self.comboBox_age.setItemText(51, QCoreApplication.translate("MainWindow", u"110", None))

        self.date_range.setText(QCoreApplication.translate("MainWindow", u"Date Range:", None))
        self.clear_btn.setText(QCoreApplication.translate("MainWindow", u"Clear Filter", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Total:", None))
        self.total_num.setText(QCoreApplication.translate("MainWindow", u"345", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Turning", None))
        self.print_btn.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.search_lineedit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here...", None))
        self.search_btn.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Select Gender", None))
        self.comboBox_gender.setItemText(0, "")
        self.comboBox_gender.setItemText(1, QCoreApplication.translate("MainWindow", u"Male", None))
        self.comboBox_gender.setItemText(2, QCoreApplication.translate("MainWindow", u"Female", None))

        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Select Barangay", None))
        self.comboBox_barangay.setItemText(0, "")
        self.comboBox_barangay.setItemText(1, QCoreApplication.translate("MainWindow", u"Agot", None))
        self.comboBox_barangay.setItemText(2, QCoreApplication.translate("MainWindow", u"Agumaymayan", None))
        self.comboBox_barangay.setItemText(3, QCoreApplication.translate("MainWindow", u"Amoingon", None))
        self.comboBox_barangay.setItemText(4, QCoreApplication.translate("MainWindow", u"Apitong", None))
        self.comboBox_barangay.setItemText(5, QCoreApplication.translate("MainWindow", u"Balagasan", None))
        self.comboBox_barangay.setItemText(6, QCoreApplication.translate("MainWindow", u"Balaring", None))
        self.comboBox_barangay.setItemText(7, QCoreApplication.translate("MainWindow", u"Balimbing", None))
        self.comboBox_barangay.setItemText(8, QCoreApplication.translate("MainWindow", u"Balogo", None))
        self.comboBox_barangay.setItemText(9, QCoreApplication.translate("MainWindow", u"Bamban", None))
        self.comboBox_barangay.setItemText(10, QCoreApplication.translate("MainWindow", u"Bangbangalon", None))
        self.comboBox_barangay.setItemText(11, QCoreApplication.translate("MainWindow", u"Bantad", None))
        self.comboBox_barangay.setItemText(12, QCoreApplication.translate("MainWindow", u"Bantay", None))
        self.comboBox_barangay.setItemText(13, QCoreApplication.translate("MainWindow", u"Bayuti", None))
        self.comboBox_barangay.setItemText(14, QCoreApplication.translate("MainWindow", u"Binunga", None))
        self.comboBox_barangay.setItemText(15, QCoreApplication.translate("MainWindow", u"Boi", None))
        self.comboBox_barangay.setItemText(16, QCoreApplication.translate("MainWindow", u"Boton", None))
        self.comboBox_barangay.setItemText(17, QCoreApplication.translate("MainWindow", u"Buliasnin", None))
        self.comboBox_barangay.setItemText(18, QCoreApplication.translate("MainWindow", u"Bunganay", None))
        self.comboBox_barangay.setItemText(19, QCoreApplication.translate("MainWindow", u"Caganhao", None))
        self.comboBox_barangay.setItemText(20, QCoreApplication.translate("MainWindow", u"Canat", None))
        self.comboBox_barangay.setItemText(21, QCoreApplication.translate("MainWindow", u"Catubugan", None))
        self.comboBox_barangay.setItemText(22, QCoreApplication.translate("MainWindow", u"Cawit", None))
        self.comboBox_barangay.setItemText(23, QCoreApplication.translate("MainWindow", u"Daig", None))
        self.comboBox_barangay.setItemText(24, QCoreApplication.translate("MainWindow", u"Daypay", None))
        self.comboBox_barangay.setItemText(25, QCoreApplication.translate("MainWindow", u"Duyay", None))
        self.comboBox_barangay.setItemText(26, QCoreApplication.translate("MainWindow", u"Hinapulan", None))
        self.comboBox_barangay.setItemText(27, QCoreApplication.translate("MainWindow", u"Ihatub", None))
        self.comboBox_barangay.setItemText(28, QCoreApplication.translate("MainWindow", u"Isok ", None))
        self.comboBox_barangay.setItemText(29, QCoreApplication.translate("MainWindow", u"Isok II Poblacion", None))
        self.comboBox_barangay.setItemText(30, QCoreApplication.translate("MainWindow", u"Laylay", None))
        self.comboBox_barangay.setItemText(31, QCoreApplication.translate("MainWindow", u"Lupac", None))
        self.comboBox_barangay.setItemText(32, QCoreApplication.translate("MainWindow", u"Mahinhin", None))
        self.comboBox_barangay.setItemText(33, QCoreApplication.translate("MainWindow", u"Mainit", None))
        self.comboBox_barangay.setItemText(34, QCoreApplication.translate("MainWindow", u"Malbog", None))
        self.comboBox_barangay.setItemText(35, QCoreApplication.translate("MainWindow", u"Maligaya", None))
        self.comboBox_barangay.setItemText(36, QCoreApplication.translate("MainWindow", u"Malusak", None))
        self.comboBox_barangay.setItemText(37, QCoreApplication.translate("MainWindow", u"Mansiwat", None))
        self.comboBox_barangay.setItemText(38, QCoreApplication.translate("MainWindow", u"Mataas na Bayan", None))
        self.comboBox_barangay.setItemText(39, QCoreApplication.translate("MainWindow", u"Maybo", None))
        self.comboBox_barangay.setItemText(40, QCoreApplication.translate("MainWindow", u"Mercado", None))
        self.comboBox_barangay.setItemText(41, QCoreApplication.translate("MainWindow", u"Murallon", None))
        self.comboBox_barangay.setItemText(42, QCoreApplication.translate("MainWindow", u"Ogbac", None))
        self.comboBox_barangay.setItemText(43, QCoreApplication.translate("MainWindow", u"Pawa", None))
        self.comboBox_barangay.setItemText(44, QCoreApplication.translate("MainWindow", u"Pili", None))
        self.comboBox_barangay.setItemText(45, QCoreApplication.translate("MainWindow", u"Poctoy", None))
        self.comboBox_barangay.setItemText(46, QCoreApplication.translate("MainWindow", u"Poras", None))
        self.comboBox_barangay.setItemText(47, QCoreApplication.translate("MainWindow", u"Puting Buhangin", None))
        self.comboBox_barangay.setItemText(48, QCoreApplication.translate("MainWindow", u"Puyog", None))
        self.comboBox_barangay.setItemText(49, QCoreApplication.translate("MainWindow", u"Sabong", None))
        self.comboBox_barangay.setItemText(50, QCoreApplication.translate("MainWindow", u"San Miguel", None))
        self.comboBox_barangay.setItemText(51, QCoreApplication.translate("MainWindow", u"Santol", None))
        self.comboBox_barangay.setItemText(52, QCoreApplication.translate("MainWindow", u"Sawi", None))
        self.comboBox_barangay.setItemText(53, QCoreApplication.translate("MainWindow", u"Tabi", None))
        self.comboBox_barangay.setItemText(54, QCoreApplication.translate("MainWindow", u"Tabigue", None))
        self.comboBox_barangay.setItemText(55, QCoreApplication.translate("MainWindow", u"Tagwak", None))
        self.comboBox_barangay.setItemText(56, QCoreApplication.translate("MainWindow", u"Tambunan", None))
        self.comboBox_barangay.setItemText(57, QCoreApplication.translate("MainWindow", u"Tampus", None))
        self.comboBox_barangay.setItemText(58, QCoreApplication.translate("MainWindow", u"Tanza", None))
        self.comboBox_barangay.setItemText(59, QCoreApplication.translate("MainWindow", u"Tugos", None))
        self.comboBox_barangay.setItemText(60, QCoreApplication.translate("MainWindow", u"Tumagabok", None))
        self.comboBox_barangay.setItemText(61, QCoreApplication.translate("MainWindow", u"Tumapon", None))

        self.label_11.setText(QCoreApplication.translate("MainWindow", u"From:", None))
        self.add_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.edit_btn.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.delete_btn.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        ___qtablewidgetitem6 = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Senior No.", None));
        ___qtablewidgetitem7 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"ID No.", None));
        ___qtablewidgetitem8 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"First Name", None));
        ___qtablewidgetitem9 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"Last Name", None));
        ___qtablewidgetitem10 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"Suffix", None));
        ___qtablewidgetitem11 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"Middle Name", None));
        ___qtablewidgetitem12 = self.tableWidget.horizontalHeaderItem(6)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"Gender", None));
        ___qtablewidgetitem13 = self.tableWidget.horizontalHeaderItem(7)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"Address", None));
        ___qtablewidgetitem14 = self.tableWidget.horizontalHeaderItem(8)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"Birthday", None));
        ___qtablewidgetitem15 = self.tableWidget.horizontalHeaderItem(9)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"Age", None));
        ___qtablewidgetitem16 = self.tableWidget.horizontalHeaderItem(10)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"Status", None));
        ___qtablewidgetitem17 = self.tableWidget.horizontalHeaderItem(11)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"GSIS", None));
        ___qtablewidgetitem18 = self.tableWidget.horizontalHeaderItem(12)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("MainWindow", u"SSS", None));
        ___qtablewidgetitem19 = self.tableWidget.horizontalHeaderItem(13)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("MainWindow", u"Social Pension", None));
        ___qtablewidgetitem20 = self.tableWidget.horizontalHeaderItem(14)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("MainWindow", u"Indigent", None));
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Summary of Masterlist", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Select month", None))
        self.comboBox_month.setItemText(0, "")
        self.comboBox_month.setItemText(1, QCoreApplication.translate("MainWindow", u"January", None))
        self.comboBox_month.setItemText(2, QCoreApplication.translate("MainWindow", u"February", None))
        self.comboBox_month.setItemText(3, QCoreApplication.translate("MainWindow", u"March", None))
        self.comboBox_month.setItemText(4, QCoreApplication.translate("MainWindow", u"April", None))
        self.comboBox_month.setItemText(5, QCoreApplication.translate("MainWindow", u"May", None))
        self.comboBox_month.setItemText(6, QCoreApplication.translate("MainWindow", u"June", None))
        self.comboBox_month.setItemText(7, QCoreApplication.translate("MainWindow", u"July", None))
        self.comboBox_month.setItemText(8, QCoreApplication.translate("MainWindow", u"August", None))
        self.comboBox_month.setItemText(9, QCoreApplication.translate("MainWindow", u"September", None))
        self.comboBox_month.setItemText(10, QCoreApplication.translate("MainWindow", u"October", None))
        self.comboBox_month.setItemText(11, QCoreApplication.translate("MainWindow", u"November", None))
        self.comboBox_month.setItemText(12, QCoreApplication.translate("MainWindow", u"December", None))

        self.comboBox_month.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select a month", None))
        self.payroll_btn.setText(QCoreApplication.translate("MainWindow", u"Generate Payroll", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"GSIS Per Barangay", None))
        self.print_btn_gsis.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        ___qtablewidgetitem21 = self.tableWidget_gsis.horizontalHeaderItem(0)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("MainWindow", u"Barangay", None));
        ___qtablewidgetitem22 = self.tableWidget_gsis.horizontalHeaderItem(1)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("MainWindow", u"Male", None));
        ___qtablewidgetitem23 = self.tableWidget_gsis.horizontalHeaderItem(2)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("MainWindow", u"Female", None));
        ___qtablewidgetitem24 = self.tableWidget_gsis.horizontalHeaderItem(3)
        ___qtablewidgetitem24.setText(QCoreApplication.translate("MainWindow", u"Total", None));

        __sortingEnabled1 = self.tableWidget_gsis.isSortingEnabled()
        self.tableWidget_gsis.setSortingEnabled(False)
        ___qtablewidgetitem25 = self.tableWidget_gsis.item(0, 0)
        ___qtablewidgetitem25.setText(QCoreApplication.translate("MainWindow", u"Mataas na Bayan", None));
        self.tableWidget_gsis.setSortingEnabled(__sortingEnabled1)

        self.label_10.setText(QCoreApplication.translate("MainWindow", u"SSS Per Barangay", None))
        ___qtablewidgetitem26 = self.tableWidget_sss.horizontalHeaderItem(0)
        ___qtablewidgetitem26.setText(QCoreApplication.translate("MainWindow", u"Barangay", None));
        ___qtablewidgetitem27 = self.tableWidget_sss.horizontalHeaderItem(1)
        ___qtablewidgetitem27.setText(QCoreApplication.translate("MainWindow", u"Male", None));
        ___qtablewidgetitem28 = self.tableWidget_sss.horizontalHeaderItem(2)
        ___qtablewidgetitem28.setText(QCoreApplication.translate("MainWindow", u"Female", None));
        ___qtablewidgetitem29 = self.tableWidget_sss.horizontalHeaderItem(3)
        ___qtablewidgetitem29.setText(QCoreApplication.translate("MainWindow", u"Total", None));

        __sortingEnabled2 = self.tableWidget_sss.isSortingEnabled()
        self.tableWidget_sss.setSortingEnabled(False)
        ___qtablewidgetitem30 = self.tableWidget_sss.item(0, 0)
        ___qtablewidgetitem30.setText(QCoreApplication.translate("MainWindow", u"Mataas na Bayan", None));
        self.tableWidget_sss.setSortingEnabled(__sortingEnabled2)

        self.print_btn_sss.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.print_btn_barangay.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        ___qtablewidgetitem31 = self.tableWidget_summary.horizontalHeaderItem(0)
        ___qtablewidgetitem31.setText(QCoreApplication.translate("MainWindow", u"Barangay", None));
        ___qtablewidgetitem32 = self.tableWidget_summary.horizontalHeaderItem(1)
        ___qtablewidgetitem32.setText(QCoreApplication.translate("MainWindow", u"Male", None));
        ___qtablewidgetitem33 = self.tableWidget_summary.horizontalHeaderItem(2)
        ___qtablewidgetitem33.setText(QCoreApplication.translate("MainWindow", u"Female", None));
        ___qtablewidgetitem34 = self.tableWidget_summary.horizontalHeaderItem(3)
        ___qtablewidgetitem34.setText(QCoreApplication.translate("MainWindow", u"Total", None));

        __sortingEnabled3 = self.tableWidget_summary.isSortingEnabled()
        self.tableWidget_summary.setSortingEnabled(False)
        ___qtablewidgetitem35 = self.tableWidget_summary.item(0, 0)
        ___qtablewidgetitem35.setText(QCoreApplication.translate("MainWindow", u"Mataas na Bayan", None));
        self.tableWidget_summary.setSortingEnabled(__sortingEnabled3)

        self.label.setText(QCoreApplication.translate("MainWindow", u"Senior Citizen Per Barangay", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Social Pensioner Per Barangay", None))
        self.print_btn_socpen.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        ___qtablewidgetitem36 = self.tableWidget_socpen.horizontalHeaderItem(0)
        ___qtablewidgetitem36.setText(QCoreApplication.translate("MainWindow", u"Barangay", None));
        ___qtablewidgetitem37 = self.tableWidget_socpen.horizontalHeaderItem(1)
        ___qtablewidgetitem37.setText(QCoreApplication.translate("MainWindow", u"Soc Pen", None));
        ___qtablewidgetitem38 = self.tableWidget_socpen.horizontalHeaderItem(2)
        ___qtablewidgetitem38.setText(QCoreApplication.translate("MainWindow", u"Total", None));

        __sortingEnabled4 = self.tableWidget_socpen.isSortingEnabled()
        self.tableWidget_socpen.setSortingEnabled(False)
        ___qtablewidgetitem39 = self.tableWidget_socpen.item(0, 0)
        ___qtablewidgetitem39.setText(QCoreApplication.translate("MainWindow", u"Mataas na Bayan", None));
        self.tableWidget_socpen.setSortingEnabled(__sortingEnabled4)

        self.print_btn_age.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        ___qtablewidgetitem40 = self.tableWidget_age.horizontalHeaderItem(0)
        ___qtablewidgetitem40.setText(QCoreApplication.translate("MainWindow", u"Age", None));
        ___qtablewidgetitem41 = self.tableWidget_age.horizontalHeaderItem(1)
        ___qtablewidgetitem41.setText(QCoreApplication.translate("MainWindow", u"Male", None));
        ___qtablewidgetitem42 = self.tableWidget_age.horizontalHeaderItem(2)
        ___qtablewidgetitem42.setText(QCoreApplication.translate("MainWindow", u"Female", None));
        ___qtablewidgetitem43 = self.tableWidget_age.horizontalHeaderItem(3)
        ___qtablewidgetitem43.setText(QCoreApplication.translate("MainWindow", u"Total", None));

        __sortingEnabled5 = self.tableWidget_age.isSortingEnabled()
        self.tableWidget_age.setSortingEnabled(False)
        ___qtablewidgetitem44 = self.tableWidget_age.item(0, 0)
        ___qtablewidgetitem44.setText(QCoreApplication.translate("MainWindow", u"60-69", None));
        ___qtablewidgetitem45 = self.tableWidget_age.item(1, 0)
        ___qtablewidgetitem45.setText(QCoreApplication.translate("MainWindow", u"70- 79", None));
        ___qtablewidgetitem46 = self.tableWidget_age.item(2, 0)
        ___qtablewidgetitem46.setText(QCoreApplication.translate("MainWindow", u"80-89", None));
        ___qtablewidgetitem47 = self.tableWidget_age.item(3, 0)
        ___qtablewidgetitem47.setText(QCoreApplication.translate("MainWindow", u"90-99", None));
        ___qtablewidgetitem48 = self.tableWidget_age.item(4, 0)
        ___qtablewidgetitem48.setText(QCoreApplication.translate("MainWindow", u"100-109", None));
        self.tableWidget_age.setSortingEnabled(__sortingEnabled5)

        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Male and Female Per Age", None))
    # retranslateUi

