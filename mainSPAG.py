import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QDialog, QTableWidgetItem, QMessageBox, QFileDialog, QPushButton, QComboBox, QFileDialog
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtCore import QDate, QTimer, QDateTime, Qt, QByteArray
from sidebar2_ui import Ui_MainWindow
from add_ui import Ui_senior_dialog
from update_ui import Ui_update_dialog
from datetime import datetime
from PySide6.QtGui import QFont



from database_connection import DatabaseConnection
import io
from PySide6.QtGui import QKeySequence
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Border, Side, Alignment
from PySide6 import QtCore

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # Additional setup if needed
        self.ui.icon_only_widget.hide()
        self.setWindowTitle("Senior Citizen Portal")
        self.setWindowIcon(QIcon("C:\\Users\\admin\Pictures\\Saved Pictures\\logo.ico"))
        # Initialize database connection
        self.db = DatabaseConnection()

        # Connect buttons to functions
        self.ui.dashboard_btn_1.clicked.connect(self.on_dashboard_btn_1_toggled)
        self.ui.dashboard_btn_2.clicked.connect(self.on_dashboard_btn_2_toggled)
        self.ui.records_btn_1.clicked.connect(self.on_records_btn_1_toggled)
        self.ui.records_btn_2.clicked.connect(self.on_records_btn_2_toggled)
        self.ui.settings_btn_1.clicked.connect(self.on_settings_btn_1_toggled)
        self.ui.settings_btn_2.clicked.connect(self.on_settings_btn_2_toggled)
        self.ui.add_btn.clicked.connect(self.show_add_dialog)
        self.ui.edit_btn.clicked.connect(self.show_edit_dialog)
        self.ui.delete_btn.clicked.connect(self.hide_selected_row)  # Connect delete button
        self.ui.print_btn.clicked.connect(self.export_to_excel_masterlist)
        self.ui.print_btn_barangay.clicked.connect(self.export_to_excel_barangay)
        self.ui.print_btn_age.clicked.connect(self.export_to_excel_age)
        self.ui.print_btn_socpen.clicked.connect(self.export_to_excel_socpen)
        self.ui.logout_btn_2.clicked.connect(self.show_logout_confirmation)
        
        self.table_birthday = self.ui.table_birthday
        self.table_birthday.resizeColumnsToContents()




        # Connect the dateChanged signal to the update_label method
        self.ui.from_calendar.dateChanged.connect(self.update_label)
        self.ui.to_calendar.dateChanged.connect(self.update_label)

        # Connect comboBox signals to filter method
        self.ui.comboBox_barangay.currentIndexChanged.connect(self.filter_table)
        self.ui.comboBox_gender.currentIndexChanged.connect(self.filter_table)
        self.ui.comboBox_age.currentIndexChanged.connect(self.filter_table)
        self.ui.search_lineedit.textChanged.connect(self.filter_table)

        self.ui.from_calendar.dateChanged.connect(self.filter_table)
        self.ui.to_calendar.dateChanged.connect(self.filter_table)

        self.ui.clear_btn.clicked.connect(self.clear_filters)
        self.result_table = self.ui.tableWidget
        self.tableWidget_summary = self.ui.tableWidget_summary
        self.tableWidget_age = self.ui.tableWidget_age
        self.tableWidget_socpen = self.ui.tableWidget_socpen
        self.tableWidget_sss = self.ui.tableWidget_sss  
        self.tableWidget_gsis = self.ui.tableWidget_gsis
        self.total_num_label = self.ui.total_num  # Reference to the QLabel for total number
        self.edit_info = self.ui.edit_btn
        self.total_dashboard = self.ui.total_dashboard
        # Add references for new labels
        self.date_label = self.ui.date_label  # Reference to the QLabel for date
        self.time_label = self.ui.time_label    # Reference to the QLabel for time

        # Load data when the application starts
        self.show_data(self.db.fetch_seniors())
        self.show_summary_data(self.db.fetch_summary())
        self.show_summary_age(self.db.fetch_summary_age())
        self.show_birthday_this_month(self.db.fetch_birthdays_this_month())
        self.show_socpen_summary_data(self.db.fetch_social_pension_summary())
        self.show_sss_summary_data(self.db.fetch_sss_summary())
        self.show_gsis_summary_data(self.db.fetch_gsis_summary())


        # Set up a timer to update the date and time every second
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_date_time)
        self.timer.start(1000)  # Update every second
        self.male_total = self.ui.male_total



        ################## Set from_calendar to January 1, 1900 ###################
        self.ui.from_calendar.setDate(QtCore.QDate(1800, 1, 1))
        
        
     ##################### Set to_calendar to the current date ####################################
        self.ui.to_calendar.setDate(QtCore.QDate.currentDate())
        self.ui.date_range.setText("Date Range:")


    def show_logout_confirmation(self):
        # Create a confirmation dialog
        reply = QMessageBox.question(self, 'Logout Confirmation', 
                                    'Are you sure you want to log out?', 
                                    QMessageBox.Yes | QMessageBox.No, 
                                    QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            # Hide the current main window
            self.close()

            # Show the login screen
            self.show_login_screen()  # Call the method to show the login screen
        else:
            print("Logout cancelled.")


    def show_login_screen(self):
        import sys
        import mysql.connector
        from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
        from PySide6.QtCore import Qt
        from login_ui import Ui_Login
        from main import MainWindow
        from PySide6.QtGui import QIcon, QPixmap
        from PySide6.QtWidgets import QWidget
        from login_ui import Ui_Login  # Import your UI class for the login screen
        # Create a QWidget to hold the login UI
        self.dialog = QWidget()  # Create a QWidget instance to serve as the dialog

        # Set up the login UI in the dialog
        self.dialog_ui = Ui_Login()  # Create the Ui_Login instance
        self.dialog_ui.setupUi(self.dialog)  # Setup the UI

        # Show the dialog
        self.dialog.show()  # Display the login window





    def show_message_box(self, title, message, icon_type):
        msg = QMessageBox()
        msg.setIcon(icon_type)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()


    def show_edit_dialog(self):
        # Retrieve data from the selected row
        selected_items = self.result_table.selectedItems()
        
        # Check if any row is selected
        if not selected_items:
            # Show a QMessageBox if no row is selected
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Warning)
            msg.setWindowTitle("Selection Error")
            msg.setText("Please select a row to edit.")
            msg.exec()
            return  # Exit the method if no row is selected

        # Get the first item and use its row as the selected row
        selected_row = selected_items[0].row()

        # Create and show the dialog if a row is selected
        self.dialog = QDialog(self)
        self.dialog_ui = Ui_update_dialog()
        self.dialog_ui.setupUi(self.dialog)

        # Set dialog UI elements
        self.first_name_dialog = self.dialog_ui.lineEdit_firstname
        self.brgy_id_dialog = self.dialog_ui.lineEdit_brgy_id
        self.last_name_dialog = self.dialog_ui.lineEdit_lastname
        self.suffix_dialog = self.dialog_ui.lineEdit_suffix
        self.middle_name_dialog = self.dialog_ui.lineEdit_middlename
        self.gender_dialog = self.dialog_ui.comboBox_gender
        self.address_dialog = self.dialog_ui.comboBox_address
        self.checkBox_sss = self.dialog_ui.checkBox_sss
        self.checkBox_gsis = self.dialog_ui.checkBox_gsis
        self.checkBox_socialpension = self.dialog_ui.checkBox_socialpension
        self.indigent_dialog = self.dialog_ui.comboBox
        self.status_dialog = self.dialog_ui.comboBox_status
        self.birthday_dialog = self.dialog_ui.dateEdit

        # Connect buttons
        self.dialog_ui.cancel_btn.clicked.connect(self.dialog.reject)
        self.dialog_ui.upload_id.clicked.connect(self.open_file_dialog_id)
        self.dialog_ui.upload_sign.clicked.connect(self.open_file_dialog_signature)
        self.dialog_ui.add_thumb.clicked.connect(self.open_file_dialog_thumb)
        self.dialog_ui.update_btn.clicked.connect(self.update_senior_info)

        # Retrieve data from the selected row
        self.brgy_id_dialog.setText(self.result_table.item(selected_row, 0).text())  # Display Barangay ID
        self.first_name_dialog.setText(self.result_table.item(selected_row, 1).text())  # First Name
        self.last_name_dialog.setText(self.result_table.item(selected_row, 2).text())  # Last Name
        self.suffix_dialog.setText(self.result_table.item(selected_row, 3).text())  # Suffix
        self.middle_name_dialog.setText(self.result_table.item(selected_row, 4).text())  # Middle Name
        self.gender_dialog.setCurrentText(self.result_table.item(selected_row, 5).text())  # Gender
        self.address_dialog.setCurrentText(self.result_table.item(selected_row, 6).text())  # Address
        self.birthday_dialog.setDate(QDate.fromString(self.result_table.item(selected_row, 7).text(), 'yyyy-MM-dd'))  # Birthday

        # Set checkbox states based on the table values
        self.checkBox_gsis.setChecked(self.result_table.item(selected_row, 8).text() == "Yes")  # GSIS
        self.checkBox_sss.setChecked(self.result_table.item(selected_row, 9).text() == "Yes")   # SSS
        self.checkBox_socialpension.setChecked(self.result_table.item(selected_row, 10).text() == "Yes")  # Social Pension

        self.indigent_dialog.setCurrentText(self.result_table.item(selected_row, 11).text())  # Indigent
        self.status_dialog.setCurrentText(self.result_table.item(selected_row, 12).text())  # Status

        # Fetch images from the database
        brgy_id = self.brgy_id_dialog.text()  # Fetch the Barangay ID 
        images = self.db.get_senior_images(brgy_id)  # Retrieve images based on brgy id
        if images:
            id_pic_data, signature_data, thumb_data = images
            self.id_pic_data = id_pic_data  # Store retrieved data
            self.signature_data = signature_data
            self.thumb_data = thumb_data

            # Display ID pic
            if id_pic_data:
                pixmap_id = QPixmap()
                pixmap_id.loadFromData(id_pic_data)
                self.dialog_ui.id_pic_frame.setPixmap(pixmap_id.scaled(
                    self.dialog_ui.id_pic_frame.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                ))

            # Display Signature
            if signature_data:
                pixmap_signature = QPixmap()
                pixmap_signature.loadFromData(signature_data)
                self.dialog_ui.signature_frame.setPixmap(pixmap_signature.scaled(
                    self.dialog_ui.signature_frame.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                ))

            # Display Thumbmark
            if thumb_data:
                pixmap_thumb = QPixmap()
                pixmap_thumb.loadFromData(thumb_data)
                self.dialog_ui.thumb_frame.setPixmap(pixmap_thumb.scaled(
                    self.dialog_ui.thumb_frame.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                ))

        # Execute the dialog
        self.dialog.exec()





    #                       UPDATE LABEL DATE RANGE 
    def update_label(self):
        from_date = self.ui.from_calendar.date()
        to_date = self.ui.to_calendar.date()

        if from_date < to_date:
            from_date_str = from_date.toString("M/d/yyyy")
            to_date_str = to_date.toString("M/d/yyyy")
            self.ui.date_range.setText(f"Date Range: {from_date_str} - {to_date_str}")
        else:
            self.ui.date_range.setText("Error: 'From' date must be earlier than 'To' date.")


    def update_senior_info(self):
        try:
            # Get updated data from dialog
            first_name = self.first_name_dialog.text().strip()
            last_name = self.last_name_dialog.text().strip()
            suffix = self.suffix_dialog.text().strip()
            middle_name = self.middle_name_dialog.text().strip()
            gender = self.gender_dialog.currentText().strip()
            address = self.address_dialog.currentText().strip()
            sss = "Yes" if self.checkBox_sss.isChecked() else "No"
            gsis = "Yes" if self.checkBox_gsis.isChecked() else "No"
            social_pension = "Yes" if self.checkBox_socialpension.isChecked() else "No"
            indigent = self.indigent_dialog.currentText().strip()
            status = self.status_dialog.currentText().strip()
            birthday = self.birthday_dialog.date().toString('yyyy-MM-dd')

            # Validation
            if not first_name or not last_name or not gender:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Input Error")
                msg.setText("Please fill out the required fields (First Name, Last Name, Gender).")
                msg.setStyleSheet("""
                    QMessageBox {
                        color: black;
                        font-family: 'Poppins';
                        font-size: 11pt;
                        background-color: #f0f0f0;
                    }
                    QMessageBox QLabel {
                        color: black;
                    }
                    QMessageBox QPushButton {
                        color: black;
                    }
                    QMessageBox QPushButton:pressed {
                        background-color: #c0c0c0;
                    }
                    QMessageBox QPushButton:default {
                        color: black;
                        border: 1px solid #b0b0b0;
                    }
                """)
                msg.exec()
                return

            selected_items = self.result_table.selectedItems()
            if not selected_items:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Selection Error")
                msg.setText("Please select a row to update.")
                msg.setStyleSheet("""
                    QMessageBox {
                        color: black;
                        font-family: 'Poppins';
                        font-size: 11pt;
                        background-color: #f0f0f0;
                    }
                    QMessageBox QLabel {
                        color: black;
                    }
                    QMessageBox QPushButton {
                        color: black;
                    }
                    QMessageBox QPushButton:pressed {
                        background-color: #c0c0c0;
                    }
                    QMessageBox QPushButton:default {
                        color: black;
                        border: 1px solid #b0b0b0;
                    }
                """)
                msg.exec()
                return

            selected_row = selected_items[0].row()
            current_brgy_id = self.result_table.item(selected_row, 0).text()
            current_address = self.result_table.item(selected_row, 6).text()

            # If address changed, generate new ID
            new_brgy_id = self.generate_id(address) if address != current_address else current_brgy_id

            id_pic_data = self.id_pic_data if hasattr(self, 'id_pic_data') else None
            signature_data = self.signature_data if hasattr(self, 'signature_data') else None
            thumb_data = self.thumb_data if hasattr(self, 'thumb_data') else None

            # Call database
            result = self.db.update_senior(
                first_name, last_name, suffix, middle_name, gender, address,
                sss, gsis, social_pension, indigent, status, birthday,
                id_pic_data, signature_data, thumb_data,
                new_brgy_id, current_brgy_id
            )

            if result > 0:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Information)
                msg.setWindowTitle("Success")
                msg.setText("Senior information updated successfully.")
                msg.setStyleSheet("""
                    QMessageBox {
                        color: black;
                        font-family: 'Poppins';
                        font-size: 11pt;
                        background-color: #f0f0f0;
                    }
                    QMessageBox QLabel {
                        color: black;
                    }
                    QMessageBox QPushButton {
                        color: black;
                    }
                    QMessageBox QPushButton:pressed {
                        background-color: #c0c0c0;
                    }
                    QMessageBox QPushButton:default {
                        color: black;
                        border: 1px solid #b0b0b0;
                    }
                """)
                msg.exec()
                self.filter_table()
                self.dialog.accept()
            else:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Database Error")
                msg.setText("Failed to update. Please make sure the record exists.")
                msg.setStyleSheet("""
                    QMessageBox {
                        color: black;
                        font-family: 'Poppins';
                        font-size: 11pt;
                        background-color: #f0f0f0;
                    }
                    QMessageBox QLabel {
                        color: black;
                    }
                    QMessageBox QPushButton {
                        color: black;
                    }
                    QMessageBox QPushButton:pressed {
                        background-color: #c0c0c0;
                    }
                    QMessageBox QPushButton:default {
                        color: black;
                        border: 1px solid #b0b0b0;
                    }
                """)
                msg.exec()

        except Exception as e:
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Critical)
            msg.setWindowTitle("Error")
            msg.setText(f"Something went wrong: {str(e)}")
            msg.setStyleSheet("""
                QMessageBox {
                    color: black;
                    font-family: 'Poppins';
                    font-size: 11pt;
                    background-color: #f0f0f0;
                }
                QMessageBox QLabel {
                    color: black;
                }
                QMessageBox QPushButton {
                    color: black;
                }
                QMessageBox QPushButton:pressed {
                    background-color: #c0c0c0;
                }
                QMessageBox QPushButton:default {
                    color: black;
                    border: 1px solid #b0b0b0;
                }
            """)
            msg.exec()


    def update_date_time(self):
        current_time = QDateTime.currentDateTime()
        formatted_date = current_time.toString("yyyy-MM-dd")
        formatted_time = current_time.toString("h:mm:ss AP")
        self.date_label.setText(formatted_date)
        self.time_label.setText(formatted_time)

    def filter_table(self):
        address = self.ui.comboBox_barangay.currentText() or None
        gender = self.ui.comboBox_gender.currentText() or None
        search_text = self.ui.search_lineedit.text() or None
        age = self.ui.comboBox_age.currentText()
        
        # Convert age to integer if it's not None
        age = int(age) if age and age.isdigit() else None
        
        # Debugging line to print the selected age
        #print(f"Selected Age: {age}")
        
        # Get the selected date range from the UI
        from_date = self.ui.from_calendar.date().toString("yyyy-MM-dd") if self.ui.from_calendar.date() else None
        to_date = self.ui.to_calendar.date().toString("yyyy-MM-dd") if self.ui.to_calendar.date() else None

        # Fetch data with filters
        result = self.db.fetch_seniors(address=address, gender=gender, search_text=search_text, from_date=from_date, to_date=to_date, age=age)
        self.show_data(result)


    def clear_filters(self):
        # Reset combo boxes and search line edit to default values
        self.ui.comboBox_barangay.setCurrentIndex(0)
        self.ui.comboBox_gender.setCurrentIndex(0)
        self.ui.comboBox_age.setCurrentIndex(0)
        # Set from_calendar to January 1, 1900
        self.ui.from_calendar.setDate(QtCore.QDate(1800, 1, 1))
        
        # Set to_calendar to the current date
        self.ui.to_calendar.setDate(QtCore.QDate.currentDate())

        self.ui.date_range.setText("Date Range:")

        # Fetch and show all data
        result = self.db.fetch_seniors()
        self.show_data(result)


    def keyPressEvent(self, event):
        # Check for Ctrl+N
        if event.modifiers() & Qt.ControlModifier and event.key() == Qt.Key_N:
            self.show_add_dialog()
        else:
            super().keyPressEvent(event)  # Call base class method for other key events

    def show_add_dialog(self):
        # Create and show the dialog
        self.dialog = QDialog(self)
        self.dialog_ui = Ui_senior_dialog()
        self.dialog_ui.setupUi(self.dialog)

        # Access dialog UI elements
        self.first_name_dialog = self.dialog_ui.lineEdit_firstname
        self.last_name_dialog = self.dialog_ui.lineEdit_lastname
        self.suffix_dialog = self.dialog_ui.lineEdit_suffix
        self.middle_name_dialog = self.dialog_ui.lineEdit_middlename
        self.gender_dialog = self.dialog_ui.comboBox_gender
        self.address_dialog = self.dialog_ui.comboBox_address
        self.checkBox_sss = self.dialog_ui.checkBox_sss  # Change to checkbox
        self.checkBox_gsis = self.dialog_ui.checkBox_gsis  # Change to checkbox
        self.checkBox_socialpension = self.dialog_ui.checkBox_socialpension
        self.indigent_dialog = self.dialog_ui.comboBox_indigent
        self.status_dialog = self.dialog_ui.comboBox_status
        self.birthday_dialog = self.dialog_ui.dateEdit


        # Add placeholders for image data
        self.id_pic_data = None
        self.signature_data = None
        self.thumb_data = None
        # Connect the add button to the database function
        self.dialog_ui.add_btn_2.clicked.connect(self.add_to_database)
        # Connect the cancel button to close the dialog
        self.dialog_ui.cancel_btn.clicked.connect(self.dialog.reject)
        self.dialog_ui.upload_id.clicked.connect(self.open_file_dialog_id)
        self.dialog_ui.upload_sign.clicked.connect(self.open_file_dialog_signature)
        self.dialog_ui.add_thumb.clicked.connect(self.open_file_dialog_thumb)
        # Set focus on the username field
        #self.dialog_ui.lineEdit_idno.setFocus()
        # Execute the dialog
        self.dialog.exec()

    def calculate_age(self, birthday):
        today = QDate.currentDate()
        birth_date = QDate.fromString(birthday, "yyyy-MM-dd")
        age = today.year() - birth_date.year()
        if (today.month() < birth_date.month()) or (today.month() == birth_date.month() and today.day() < birth_date.day()):
            age -= 1
        return age


    def generate_id(self, address):
        """Generate a unique ID based on the selected address."""
        # Map addresses to codes
        address_code_mapping = {
            "Agot": "AC-AGT",
            "Agumaymayan": "AC-AGU",
            "Amoingon": "AC-AMN",
            "Apitong": "AC-APT",
            "Balagasan": "AC-BAL",
            "Balaring": "AC-BLR",
            "Balimbing": "AC-BLM",
            "Balogo": "AC-BLG",
            "Bamban": "AC-BAM",
            "Bangbangalon": "AC-BAN",
            "Bantad": "AC-BND",
            "Bantay": "AC-BNY",
            "Bayuti": "AC-BAY",
            "Binunga": "AC-BIN",
            "Boi": "AC-BOI",
            "Boton": "AC-BOT",
            "Buliasnin": "AC-BUL",
            "Bunganay": "AC-BUN",
            "Caganhao": "AC-CAG",
            "Canat": "AC-CAN",
            "Catubugan": "AC-CAT",
            "Cawit": "AC-CAW",
            "Daig": "AC-DAI",
            "Daypay": "AC-DAY",
            "Duyay": "AC-DUY",
            "Hinapulan": "AC-HIN",
            "Ihatub": "AC-IHA",
            "Isok": "AC-ISKI",
            "Isok II Poblacion": "AC-ISKII",
            "Laylay": "AC-LAY",
            "Lupac": "AC-LUP",
            "Mahinhin": "AC-MAH",
            "Mainit": "AC-MAI",
            "Malbog": "AC-MLG",
            "Maligaya": "AC-MGY",
            "Malusak": "AC-MLK",
            "Mansiwat": "AC-MAN",
            "Mataas na Bayan": "AC-MNB",
            "Maybo": "AC-MAY",
            "Mercado": "AC-MER",
            "Murallon": "AC-MUR",
            "Ogbac": "AC-OGB",
            "Pawa": "AC-PAW",
            "Pili": "AC-PIL",
            "Poctoy": "AC-POC",
            "Poras": "AC-POR",
            "Puting Buhangin": "AC-PUB",
            "Puyog": "AC-PUY",
            "Sabong": "AC-SAB",
            "San Miguel": "AC-SML",
            "Santol": "AC-SNL",
            "Sawi": "AC-SAW",
            "Tabi": "AC-TAB",
            "Tabigue": "AC-TBG",
            "Tagwak": "AC-TAG",
            "Tambunan": "AC-TAM",
            "Tampus": "AC-TMS",
            "Tanza": "AC-TNZ",
            "Tugos": "AC-TGS",
            "Tumagabok": "AC-TMK",
            "Tumapon": "AC-TMN",
        }

        address_code = address_code_mapping.get(address, "UNKNOWN")
        #print(f"Generating ID for address '{address}' with code '{address_code}'")

        # Retrieve the highest current ID
        current_id = self.db.get_current_senior_id(f"{address_code}-")
        #print(f"Current ID retrieved for address '{address}': {current_id}")

        if current_id:
            numeric_part = int(current_id.split('-')[-1])
            new_numeric_part = numeric_part + 1
            #print(f"Incrementing numeric part from {numeric_part} to {new_numeric_part}")
        else:
            new_numeric_part = 1
            #print("No existing ID found, starting with numeric part: 1")

        new_id = f"{address_code}-{str(new_numeric_part).zfill(4)}"
        #print(f"Generated new ID: {new_id}")
        return new_id



    def add_to_database(self):
        try:
            # Get the selected address
            address = self.address_dialog.currentText()
            
            # Generate the ID based on the selected address
            brgy_id = self.generate_id(address)

            #id_no = self.id_no_dialog.text()
            first_name = self.first_name_dialog.text()
            last_name = self.last_name_dialog.text()
            suffix = self.suffix_dialog.text()
            middle_name = self.middle_name_dialog.text()
            gender = self.gender_dialog.currentText()
            sss = "Yes" if self.checkBox_sss.isChecked() else "No"
            gsis = "Yes" if self.checkBox_gsis.isChecked() else "No"
            social_pension = "Yes" if self.checkBox_socialpension.isChecked() else "No"
            indigent = self.indigent_dialog.currentText()
            status = self.status_dialog.currentText()
            birthday = self.birthday_dialog.date().toString("yyyy-MM-dd")
            age = self.calculate_age(birthday)

            # display result
            result = self.db.add_senior(brgy_id, first_name, last_name, suffix, middle_name, gender, address, sss, gsis, social_pension, indigent, status, birthday, age, self.id_pic_data, self.signature_data, self.thumb_data)

            # Check if result is a success
            if result:
                self.filter_table()  # Update table after adding data
                self.dialog.accept()
            else:
                QMessageBox.warning(self, "Database Error", "Failed to add data to the database.")
        except ValueError as ve:
            QMessageBox.warning(self, "Input Error", str(ve))
        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))



    def show_data(self, result):
        headers = ["Senior Code", "First Name", "Last Name", "Suffix", "Middle Name", "Gender", "Address", "Birthday", "Age", "Status", "GSIS", "SSS", "Social Pension", "Indigent"]
        self.result_table.setRowCount(0)
        self.result_table.setColumnCount(len(headers))
        self.result_table.setHorizontalHeaderLabels(headers)

        male_count = 0
        female_count = 0

        if result:
            self.result_table.setRowCount(len(result))

            for row, info in enumerate(result):
                # Retrieve values from the info dictionary
                gsis_value = info.get("gsis", "1")  # Default to "1" (No) if not found
                sss_value = info.get("sss", "1")    # Default to "1" (No) if not found
                social_pension_value = info.get("social_pension", "1")  # Default to "1" (No) if not found

                info_list = [
                    info.get("brgy_id", ""),
                    #info.get("id_no", ""),
                    info.get("first_name", ""),
                    info.get("last_name", ""),
                    info.get("suffix", ""),
                    info.get("middle_name", ""),
                    info.get("gender", ""),
                    info.get("address", ""),
                    info.get("birthday", ""),
                    info.get("age", ""),
                    info.get("status", ""),
                    "Yes" if gsis_value == "Yes" else "No",  # Fix here
                    "Yes" if sss_value == "Yes" else "No",    # Fix here
                    "Yes" if social_pension_value == "Yes" else "No",  
                    info.get("indigent", "")
                ]

                for column, item in enumerate(info_list):
                    cell_item = QTableWidgetItem(str(item))
                    cell_item.setTextAlignment(Qt.AlignCenter)  # Align text to center
                    self.result_table.setItem(row, column, cell_item)

                # Count males and females
                gender = info.get("gender", "").lower()
                if gender == "male":
                    male_count += 1
                elif gender == "female":
                    female_count += 1

            # Update total labels
            self.total_num_label.setText(str(len(result)))
            total_males = self.db.count_males()
            total_females = self.db.count_females()
            pension_total = self.db.count_social_pensioners()
            total_seniors = self.db.count_all_seniors()
            self.male_total = self.ui.male_total
            self.female_total = self.ui.female_total
            self.pension_total = self.ui.pension_total
            self.total_dashboard = self.ui.total_dashboard

            # Set the text of the label to the total number of males
            self.male_total.setText(f"{total_males}")
            self.female_total.setText(f"{total_females}")
            self.pension_total.setText(f"{pension_total}")
            self.total_dashboard.setText(f"{total_seniors}")

            # Resize columns to fit content
            self.result_table.resizeColumnsToContents()


    def show_summary_data(self, result):
        headers = ["Barangay", "Male", "Female", "Total"]
        self.tableWidget_summary.setRowCount(0)  # Clear existing rows
        self.tableWidget_summary.setColumnCount(len(headers))
        self.tableWidget_summary.setHorizontalHeaderLabels(headers)

        # Initialize counters
        male_count = 0
        female_count = 0

        if result:
            self.tableWidget_summary.setRowCount(len(result))  # Set row count based on the result length

            for row, info in enumerate(result):
                # Assuming info contains: {'barangay': ..., 'male': ..., 'female': ..., 'total': ...}
                barangay = info.get("barangay", "")
                males = info.get("male", 0)
                females = info.get("female", 0)
                total = info.get("total", 0)

                # Insert data into the table
                self.tableWidget_summary.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_summary.setItem(row, 1, QTableWidgetItem(str(males)))
                self.tableWidget_summary.setItem(row, 2, QTableWidgetItem(str(females)))
                self.tableWidget_summary.setItem(row, 3, QTableWidgetItem(str(total)))

                # Update counts
                male_count += males
                female_count += females

            # Add a final row for the totals
            total_row = len(result)
            self.tableWidget_summary.insertRow(total_row)
            
            # Create bold items for the "Total" row
            bold_font = QFont()
            bold_font.setBold(True)
            
            total_item = QTableWidgetItem("Total")
            total_item.setFont(bold_font)
            self.tableWidget_summary.setItem(total_row, 0, total_item)
            
            male_total_item = QTableWidgetItem(str(male_count))
            male_total_item.setFont(bold_font)
            self.tableWidget_summary.setItem(total_row, 1, male_total_item)
            
            female_total_item = QTableWidgetItem(str(female_count))
            female_total_item.setFont(bold_font)
            self.tableWidget_summary.setItem(total_row, 2, female_total_item)
            
            total_count_item = QTableWidgetItem(str(male_count + female_count))
            total_count_item.setFont(bold_font)
            self.tableWidget_summary.setItem(total_row, 3, total_count_item)

            # Optional: Resize columns to fit content
            self.tableWidget_summary.resizeColumnsToContents()


    def show_socpen_summary_data(self, result):
        headers = ["Barangay", "Social Pensioner", "Total"]
        self.tableWidget_socpen.setRowCount(0)  # Clear existing rows
        self.tableWidget_socpen.setColumnCount(len(headers))
        self.tableWidget_socpen.setHorizontalHeaderLabels(headers)

        # Initialize counters
        total_seniors = 0
        total_socpen = 0

        if result:
            self.tableWidget_socpen.setRowCount(len(result))  # Set row count based on the result length

            for row, info in enumerate(result):
                # Assuming info contains: {'barangay': ..., 'total_seniors': ..., 'social_pension_count': ...}
                barangay = info.get("barangay", "")
                social_pension_count = info.get("social_pension_count", 0)
                total = info.get("total_seniors", 0)

                # Insert data into the table
                self.tableWidget_socpen.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_socpen.setItem(row, 1, QTableWidgetItem(str(social_pension_count)))
                self.tableWidget_socpen.setItem(row, 2, QTableWidgetItem(str(total)))

                # Update totals
                total_seniors += total
                total_socpen += social_pension_count

            # Add a final row for the totals
            total_row = len(result)
            self.tableWidget_socpen.insertRow(total_row)
            
            # Create bold items for the "Total" row
            bold_font = QFont()
            bold_font.setBold(True)
            
            total_item = QTableWidgetItem("Total")
            total_item.setFont(bold_font)
            self.tableWidget_socpen.setItem(total_row, 0, total_item)
            
            socpen_total_item = QTableWidgetItem(str(total_socpen))
            socpen_total_item.setFont(bold_font)
            self.tableWidget_socpen.setItem(total_row, 1, socpen_total_item)
            
            seniors_total_item = QTableWidgetItem(str(total_seniors))
            seniors_total_item.setFont(bold_font)
            self.tableWidget_socpen.setItem(total_row, 2, seniors_total_item)

            # Optional: Resize columns to fit content
            self.tableWidget_socpen.resizeColumnsToContents()


    def show_sss_summary_data(self, result):
        headers = ["Barangay", "SSS Count", "Total"]
        self.tableWidget_sss.setRowCount(0)  # Clear existing rows
        self.tableWidget_sss.setColumnCount(len(headers))
        self.tableWidget_sss.setHorizontalHeaderLabels(headers)

        # Initialize counters
        total_seniors = 0
        total_sss = 0

        if result:
            self.tableWidget_sss.setRowCount(len(result))  # Set row count based on the result length

            for row, info in enumerate(result):
                # Assuming info contains: {'barangay': ..., 'total_seniors': ..., 'sss_count': ...}
                barangay = info.get("barangay", "")
                sss_count = info.get("sss_count", 0)
                total = info.get("total_seniors", 0)

                # Insert data into the table
                self.tableWidget_sss.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_sss.setItem(row, 1, QTableWidgetItem(str(sss_count)))
                self.tableWidget_sss.setItem(row, 2, QTableWidgetItem(str(total)))

                # Update totals
                total_seniors += total
                total_sss += sss_count

            # Add a final row for the totals
            total_row = len(result)
            self.tableWidget_sss.insertRow(total_row)
            
            # Create bold items for the "Total" row
            bold_font = QFont()
            bold_font.setBold(True)
            
            total_item = QTableWidgetItem("Total")
            total_item.setFont(bold_font)
            self.tableWidget_sss.setItem(total_row, 0, total_item)
            
            sss_total_item = QTableWidgetItem(str(total_sss))
            sss_total_item.setFont(bold_font)
            self.tableWidget_sss.setItem(total_row, 1, sss_total_item)
            
            seniors_total_item = QTableWidgetItem(str(total_seniors))
            seniors_total_item.setFont(bold_font)
            self.tableWidget_sss.setItem(total_row, 2, seniors_total_item)

            # Optional: Resize columns to fit content
            self.tableWidget_sss.resizeColumnsToContents()


    def show_gsis_summary_data(self, result):
        headers = ["Barangay", "GSIS Count", "Total"]
        self.tableWidget_gsis.setRowCount(0)  # Clear existing rows
        self.tableWidget_gsis.setColumnCount(len(headers))
        self.tableWidget_gsis.setHorizontalHeaderLabels(headers)

        # Initialize counters
        total_seniors = 0
        total_gsis = 0

        if result:
            self.tableWidget_gsis.setRowCount(len(result))  # Set row count based on the result length

            for row, info in enumerate(result):
                # Assuming info contains: {'barangay': ..., 'total_seniors': ..., 'gsis_count': ...}
                barangay = info.get("barangay", "")
                gsis_count = info.get("gsis_count", 0)
                total = info.get("total_seniors", 0)

                # Insert data into the table
                self.tableWidget_gsis.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_gsis.setItem(row, 1, QTableWidgetItem(str(gsis_count)))
                self.tableWidget_gsis.setItem(row, 2, QTableWidgetItem(str(total)))

                # Update totals
                total_seniors += total
                total_gsis += gsis_count

            # Add a final row for the totals
            total_row = len(result)
            self.tableWidget_gsis.insertRow(total_row)
            
            # Create bold items for the "Total" row
            bold_font = QFont()
            bold_font.setBold(True)
            
            total_item = QTableWidgetItem("Total")
            total_item.setFont(bold_font)
            self.tableWidget_gsis.setItem(total_row, 0, total_item)
            
            gsis_total_item = QTableWidgetItem(str(total_gsis))
            gsis_total_item.setFont(bold_font)
            self.tableWidget_gsis.setItem(total_row, 1, gsis_total_item)
            
            seniors_total_item = QTableWidgetItem(str(total_seniors))
            seniors_total_item.setFont(bold_font)
            self.tableWidget_gsis.setItem(total_row, 2, seniors_total_item)

            # Optional: Resize columns to fit content
            self.tableWidget_gsis.resizeColumnsToContents()



    def show_birthday_this_month(self, result):
            headers = ["Name", "Birthday", "Age"]
            self.table_birthday.setRowCount(0)  # Clear existing rows
            self.table_birthday.setColumnCount(len(headers))
            self.table_birthday.setHorizontalHeaderLabels(headers)

            if result:
                self.table_birthday.setRowCount(len(result))  # Set row count based on the result length

                for row, info in enumerate(result):
                    first_name = f"{info.get('first_name', '')} {info.get('middle_name', '')[:1]}. {info.get('last_name', '')}".strip()
                    birthday = info.get("birthday", "")
                    age = info.get("age", 0)

                    # Insert data into the table
                    self.table_birthday.setItem(row, 0, QTableWidgetItem(first_name))
                    self.table_birthday.setItem(row, 1, QTableWidgetItem(str(birthday)))
                    self.table_birthday.setItem(row, 2, QTableWidgetItem(str(age)))

            # Optional: Resize columns to fit content
            self.table_birthday.resizeColumnsToContents()


    def show_summary_age(self, result):
        headers = ["Age Range", "Male", "Female", "Total"]
        self.tableWidget_age.setRowCount(0)  # Clear existing rows
        self.tableWidget_age.setColumnCount(len(headers))
        self.tableWidget_age.setHorizontalHeaderLabels(headers)

        # Initialize counters
        male_count = 0
        female_count = 0
        total_count = 0

        # Age ranges for display
        age_ranges = ['60-69', '70-79', '80-89', '90-99', '100-109']

        # Insert data into the table
        for age_range in age_ranges:
            row_data = next((info for info in result if info['age_range'] == age_range), None)
            if row_data:
                males = row_data.get("male", 0)
                females = row_data.get("female", 0)
                total = row_data.get("total", 0)
            else:
                males = females = total = 0

            # Insert row in the table
            row_position = self.tableWidget_age.rowCount()
            self.tableWidget_age.insertRow(row_position)
            self.tableWidget_age.setItem(row_position, 0, QTableWidgetItem(age_range))
            self.tableWidget_age.setItem(row_position, 1, QTableWidgetItem(str(males)))
            self.tableWidget_age.setItem(row_position, 2, QTableWidgetItem(str(females)))
            self.tableWidget_age.setItem(row_position, 3, QTableWidgetItem(str(total)))

            # Update total counts
            male_count += males
            female_count += females
            total_count += total

        # Add a total row at the bottom
        total_row = self.tableWidget_age.rowCount()
        self.tableWidget_age.insertRow(total_row)

        # Create bold font for the total row
        bold_font = QFont()
        bold_font.setBold(True)

        # Set bold font for the total items
        total_item = QTableWidgetItem("Total")
        total_item.setFont(bold_font)
        self.tableWidget_age.setItem(total_row, 0, total_item)

        male_total_item = QTableWidgetItem(str(male_count))
        male_total_item.setFont(bold_font)
        self.tableWidget_age.setItem(total_row, 1, male_total_item)

        female_total_item = QTableWidgetItem(str(female_count))
        female_total_item.setFont(bold_font)
        self.tableWidget_age.setItem(total_row, 2, female_total_item)

        total_count_item = QTableWidgetItem(str(total_count))
        total_count_item.setFont(bold_font)
        self.tableWidget_age.setItem(total_row, 3, total_count_item)

        # Resize columns to fit content
        self.tableWidget_age.resizeColumnsToContents()

    def open_file_dialog_id(self):
            file_dialog = QFileDialog(self)
            file_dialog.setFileMode(QFileDialog.ExistingFiles)
            file_dialog.setNameFilter("Image Files (*.png *.jpg *.bmp)")
            file_dialog.setViewMode(QFileDialog.List)

            if file_dialog.exec():
                selected_files = file_dialog.selectedFiles()
                if selected_files:
                    file_path = selected_files[0]  # Get the first selected file
                    self.id_pic_data = self.load_image(file_path)
                    # Optionally display the image in the dialog
                    self.display_image(self.dialog_ui.id_pic_frame, self.id_pic_data)

    def open_file_dialog_signature(self):
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        file_dialog.setNameFilter("Image Files (*.png *.jpg *.bmp)")
        file_dialog.setViewMode(QFileDialog.List)

        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                file_path = selected_files[0]  # Get the first selected file
                self.signature_data = self.load_image(file_path)
                # Optionally display the image in the dialog
                self.display_image(self.dialog_ui.signature_frame, self.signature_data)


    def open_file_dialog_thumb(self):
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        file_dialog.setNameFilter("Image Files (*.png *.jpg *.bmp)")
        file_dialog.setViewMode(QFileDialog.List)

        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                file_path = selected_files[0]  # Get the first selected file
                self.thumb_data = self.load_image(file_path)
                # Optionally display the image in the dialog
                self.display_image(self.dialog_ui.thumb_frame, self.thumb_data)

    def load_image(self, file_path):
        """Load an image file and return its binary data."""
        with open(file_path, 'rb') as file:
            return file.read()

    def display_image(self, label, image_data):
        """Display an image on a QLabel."""
        pixmap = QPixmap()
        pixmap.loadFromData(image_data)
        if not pixmap.isNull():
            # Scale the pixmap to fit the label while maintaining the aspect ratio
            label_size = label.size()
            scaled_pixmap = pixmap.scaled(
                label_size,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            label.setPixmap(scaled_pixmap)
            label.setScaledContents(False)
        else:
            print("Failed to load image.")

    def on_dashboard_btn_1_toggled(self):
        self.ui.stackedWidget.setCurrentIndex(0)

    def on_dashboard_btn_2_toggled(self):
        self.ui.stackedWidget.setCurrentIndex(0)

    def on_records_btn_1_toggled(self):
        self.ui.stackedWidget.setCurrentIndex(1)

    def on_records_btn_2_toggled(self):
        self.ui.stackedWidget.setCurrentIndex(1)

    def on_settings_btn_1_toggled(self):
        self.ui.stackedWidget.setCurrentIndex(2)

    def on_settings_btn_2_toggled(self):
        self.ui.stackedWidget.setCurrentIndex(2)


    def open_file_dialog_id(self):
        # Open a file dialog and allow the user to select an image file
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        
        # Set the file type filter to PNG and JPEG files only
        file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg)")
        file_dialog.setViewMode(QFileDialog.List)
        
        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                # Process the selected file (for now, just load and display it)
                file_path = selected_files[0]  # Get the first selected file
                
                # Load the image using QPixmap
                pixmap = QPixmap(file_path)
                
                if not pixmap.isNull():
                    # Scale the pixmap to fit the label while maintaining the aspect ratio
                    label_size = self.dialog_ui.id_pic_frame.size()
                    scaled_pixmap = pixmap.scaled(
                        label_size,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    
                    # Set the scaled pixmap on the label
                    self.dialog_ui.id_pic_frame.setPixmap(scaled_pixmap)
                    
                    # Ensure the label does not stretch the image
                    self.dialog_ui.id_pic_frame.setScaledContents(False)
                else:
                    print("Failed to load image.")

    def open_file_dialog_signature(self):
        # Open a file dialog and allow the user to select an image file
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        
        # Set the file type filter to PNG and JPEG files only
        file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg)")
        file_dialog.setViewMode(QFileDialog.List)
        
        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                # Process the selected file (for now, just load and display it)
                file_path = selected_files[0]  # Get the first selected file
                
                # Load the image using QPixmap
                pixmap = QPixmap(file_path)
                
                if not pixmap.isNull():
                    # Scale the pixmap to fit the label while maintaining the aspect ratio
                    label_size = self.dialog_ui.signature_frame.size()
                    scaled_pixmap = pixmap.scaled(
                        label_size,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    
                    # Set the scaled pixmap on the label
                    self.dialog_ui.signature_frame.setPixmap(scaled_pixmap)
                    
                    # Ensure the label does not stretch the image
                    self.dialog_ui.signature_frame.setScaledContents(False)
                else:
                    print("Failed to load image.")

    def set_username_guest(self):
        self.ui.username_label.setText("Hello, Guest!")
        # Disable the buttons
        self.ui.add_btn.setEnabled(False)
        self.ui.delete_btn.setEnabled(False)
        self.ui.edit_btn.setEnabled(False)

    def hide_selected_row(self):
        # Check if a row is selected
        selected_items = self.result_table.selectedItems()
        if not selected_items:
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Warning)
            msg.setWindowTitle("No Selection")
            msg.setText("Please select a row to hide.")
            msg.setStyleSheet("""
                QMessageBox {
                    color: black;
                    font-family: 'Poppins';
                    font-size: 11pt;
                }
                QMessageBox QLabel {
                    color: black;
                }
                QMessageBox QPushButton {
                    color: black;
                }
                QMessageBox QPushButton:pressed {
                    background-color: #c0c0c0;
                }
                QMessageBox QPushButton:default {
                    color: black;
                    border: 1px solid #b0b0b0;
                }
            """)
            msg.exec()
            return

        selected_row = selected_items[0].row()
        brgy_id_item = self.result_table.item(selected_row, 0)  # Assuming 'brgy_id' is in the first column
        if brgy_id_item:
            brgy_id = brgy_id_item.text()

            # Confirmation dialog
            reply = QMessageBox(self)
            reply.setIcon(QMessageBox.Question)
            reply.setWindowTitle('Confirm')
            reply.setText(f"Are you sure you want to hide the row with Barangay ID No. {brgy_id}?")
            reply.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
            reply.setDefaultButton(QMessageBox.No)
            reply.setStyleSheet("""
                QMessageBox {
                    color: black;
                    font-family: 'Poppins';
                    font-size: 11pt;
                }
                QMessageBox QLabel {
                    color: black;
                }
                QMessageBox QPushButton {
                    color: black;
                }
                QMessageBox QPushButton:pressed {
                    background-color: #c0c0c0;
                }
                QMessageBox QPushButton:default {
                    color: black;
                }
            """)
            reply.exec()

            if reply.clickedButton() == reply.button(QMessageBox.Yes):
                # Call the method to hide the senior
                result = self.db.hide_senior(brgy_id)
                if result:
                    self.filter_table()  # Refresh the table
                    msg = QMessageBox(self)
                    msg.setIcon(QMessageBox.Information)
                    msg.setWindowTitle("Success")
                    msg.setText("The selected row has been delete.")
                    msg.setStyleSheet("""
                        QMessageBox {
                            color: black;
                            font-family: 'Poppins';
                            font-size: 11pt;
                        }
                        QMessageBox QLabel {
                            color: black;
                        }
                        QMessageBox QPushButton {
                            color: black;
                        }
                        QMessageBox QPushButton:pressed {
                            background-color: #c0c0c0;
                        }
                        QMessageBox QPushButton:default {
                            color: black;
                        }
                    """)
                    msg.exec()
                else:
                    msg = QMessageBox(self)
                    msg.setIcon(QMessageBox.Warning)
                    msg.setWindowTitle("Database Error")
                    msg.setText("Failed to delete the row in the database.")
                    msg.setStyleSheet("""
                        QMessageBox {
                            color: black;
                            font-family: 'Poppins';
                            font-size: 11pt;
                        }
                        QMessageBox QLabel {
                            color: black;
                        }
                        QMessageBox QPushButton {
                            color: black;
                        }
                        QMessageBox QPushButton:pressed {
                            background-color: #c0c0c0;
                        }
                        QMessageBox QPushButton:default {
                            color: black;
                        }
                    """)
                    msg.exec()
            else:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Information)
                msg.setWindowTitle("Cancelled")
                msg.setText("The action has been cancelled.")
                msg.setStyleSheet("""
                    QMessageBox {
                        color: black;
                        font-family: 'Poppins';
                        font-size: 11pt;
                    }
                    QMessageBox QLabel {
                        color: black;
                    }
                    QMessageBox QPushButton {
                        color: black;
                    }
                    QMessageBox QPushButton:pressed {
                        background-color: #c0c0c0;
                    }
                    QMessageBox QPushButton:default {
                        border: 1px solid #b0b0b0;
                    }
                """)
                msg.exec()
        else:
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Warning)
            msg.setWindowTitle("Error")
            msg.setText("Failed to retrieve Barangay ID for the selected row.")
            msg.setStyleSheet("""
                QMessageBox {
                    color: black;
                    font-family: 'Poppins';
                    font-size: 11pt;
                }
                QMessageBox QLabel {
                    color: black;
                }
                QMessageBox QPushButton {
                    color: black;
                    border: 1px solid #d0d0d0;
                }
                QMessageBox QPushButton:pressed {
                    background-color: #c0c0c0;
                }
                QMessageBox QPushButton:default {
                    color: black;
                }
            """)
            msg.exec()

            
    def export_to_excel_masterlist(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Excel", "", "Excel Files (*.xlsx);;All Files (*)", options=options)
        if file_path:
            if not file_path.endswith('.xlsx'):
                file_path += '.xlsx'

            data = []
            for row in range(self.result_table.rowCount()):
                row_data = []
                for column in range(self.result_table.columnCount()):
                    item = self.result_table.item(row, column)
                    row_data.append(item.text() if item else "")
                data.append(row_data)

            df = pd.DataFrame(data, columns=[self.result_table.horizontalHeaderItem(i).text() for i in range(self.result_table.columnCount())])
            df.to_excel(file_path, index=False)

            # Open the saved Excel file and modify it
            wb = load_workbook(file_path)
            ws = wb.active

            # Define a thin border style and center alignment
            thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
            center_alignment = Alignment(horizontal='center', vertical='center')

            # Apply borders and center align for the header
            for cell in ws[1]:  # Header
                cell.border = thin_border
                cell.alignment = center_alignment

            # Set maximum column width
            max_column_width = 30  # Adjust this value as needed

            # Adjust column widths, including first and last column based on header
            for col in range(len(df.columns)):
                max_length = 0
                
                # Check header length
                header_length = len(str(ws.cell(row=1, column=col + 1).value))
                max_length = max(max_length, header_length)
                
                for row in range(2, len(data) + 2):  # Data rows
                    cell_value = ws.cell(row=row, column=col + 1)
                    if cell_value.value:
                        max_length = max(max_length, len(str(cell_value.value)))
                    cell_value.alignment = center_alignment  # Center align the cell

                # Set column width with a maximum limit
                ws.column_dimensions[ws.cell(row=1, column=col + 1).column_letter].width = min(max_length + 2, max_column_width)

                # Apply border to each cell in the column
                for row in ws.iter_rows(min_row=2, max_row=len(data) + 1, min_col=col + 1, max_col=col + 1):
                    for cell in row:
                        cell.border = thin_border
                        cell.alignment = center_alignment  # Center align the cell

            # Save the workbook again
            wb.save(file_path)

    def export_to_excel_barangay(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Excel", "", "Excel Files (*.xlsx);;All Files (*)", options=options)
        if file_path:
            if not file_path.endswith('.xlsx'):
                file_path += '.xlsx'
            
            data = []
            for row in range(self.tableWidget_summary.rowCount()):
                row_data = []
                for column in range(self.tableWidget_summary.columnCount()):
                    item = self.tableWidget_summary.item(row, column)
                    row_data.append(item.text() if item else "")
                data.append(row_data)

            df = pd.DataFrame(data, columns=[self.tableWidget_summary.horizontalHeaderItem(i).text() for i in range(self.tableWidget_summary.columnCount())])
            df.to_excel(file_path, index=False)

            # Open the saved Excel file and modify it
            wb = load_workbook(file_path)
            ws = wb.active

            # Define a thin border style and center alignment
            thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
            center_alignment = Alignment(horizontal='center', vertical='center')

            # Apply borders and center align for the header
            for cell in ws[1]:  # Header
                cell.border = thin_border
                cell.alignment = center_alignment

            # Set maximum column width
            max_column_width = 30  # Adjust this value as needed

            # Adjust column widths, including first and last column based on header
            for col in range(len(df.columns)):
                max_length = 0
                
                # Check header length
                header_length = len(str(ws.cell(row=1, column=col + 1).value))
                max_length = max(max_length, header_length)
                
                for row in range(2, len(data) + 2):  # Data rows
                    cell_value = ws.cell(row=row, column=col + 1)
                    if cell_value.value:
                        max_length = max(max_length, len(str(cell_value.value)))
                    cell_value.alignment = center_alignment  # Center align the cell

                # Set column width with a maximum limit
                ws.column_dimensions[ws.cell(row=1, column=col + 1).column_letter].width = min(max_length + 2, max_column_width)

                # Apply border to each cell in the column
                for row in ws.iter_rows(min_row=2, max_row=len(data) + 1, min_col=col + 1, max_col=col + 1):
                    for cell in row:
                        cell.border = thin_border
                        cell.alignment = center_alignment  # Center align the cell

            # Save the workbook again
            wb.save(file_path)

    def export_to_excel_age(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Excel", "", "Excel Files (*.xlsx);;All Files (*)", options=options)
        if file_path:
            if not file_path.endswith('.xlsx'):
                file_path += '.xlsx'
            data = []
            for row in range(self.tableWidget_age.rowCount()):
                row_data = []
                for column in range(self.tableWidget_age.columnCount()):
                    item = self.tableWidget_age.item(row, column)
                    row_data.append(item.text() if item else "")
                data.append(row_data)

            df = pd.DataFrame(data, columns=[self.tableWidget_age.horizontalHeaderItem(i).text() for i in range(self.tableWidget_age.columnCount())])
            df.to_excel(file_path, index=False)

            # Open the saved Excel file and modify it
            wb = load_workbook(file_path)
            ws = wb.active

            # Define a thin border style and center alignment
            thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
            center_alignment = Alignment(horizontal='center', vertical='center')

            # Apply borders and center align for the header
            for cell in ws[1]:  # Header
                cell.border = thin_border
                cell.alignment = center_alignment

            # Set maximum column width
            max_column_width = 30  # Adjust this value as needed

            # Adjust column widths and apply borders
            for col in range(len(df.columns)):
                max_length = 0
                
                header_length = len(str(ws.cell(row=1, column=col + 1).value))
                max_length = max(max_length, header_length)
                
                for row in range(2, len(data) + 2):  # Data rows
                    cell_value = ws.cell(row=row, column=col + 1)
                    if cell_value.value:
                        max_length = max(max_length, len(str(cell_value.value)))
                    cell_value.alignment = center_alignment  # Center align the cell

                ws.column_dimensions[ws.cell(row=1, column=col + 1).column_letter].width = min(max_length + 2, max_column_width)

                # Apply border to each cell in the column
                for row in ws.iter_rows(min_row=2, max_row=len(data) + 1, min_col=col + 1, max_col=col + 1):
                    for cell in row:
                        cell.border = thin_border
                        cell.alignment = center_alignment  # Center align the cell

            # Save the workbook again
            wb.save(file_path)

    def export_to_excel_socpen(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Excel", "", "Excel Files (*.xlsx);;All Files (*)", options=options)
        if file_path:
            if not file_path.endswith('.xlsx'):
                file_path += '.xlsx'
            data = []
            for row in range(self.tableWidget_socpen.rowCount()):
                row_data = []
                for column in range(self.tableWidget_socpen.columnCount()):
                    item = self.tableWidget_socpen.item(row, column)
                    row_data.append(item.text() if item else "")
                data.append(row_data)

            df = pd.DataFrame(data, columns=[self.tableWidget_socpen.horizontalHeaderItem(i).text() for i in range(self.tableWidget_socpen.columnCount())])
            df.to_excel(file_path, index=False)

            # Open the saved Excel file and modify it
            wb = load_workbook(file_path)
            ws = wb.active

            # Define a thin border style and center alignment
            thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
            center_alignment = Alignment(horizontal='center', vertical='center')

            # Apply borders and center align for the header
            for cell in ws[1]:  # Header
                cell.border = thin_border
                cell.alignment = center_alignment

            # Set maximum column width
            max_column_width = 30  # Adjust this value as needed

            # Adjust column widths and apply borders
            for col in range(len(df.columns)):
                max_length = 0
                
                header_length = len(str(ws.cell(row=1, column=col + 1).value))
                max_length = max(max_length, header_length)
                
                for row in range(2, len(data) + 2):  # Data rows
                    cell_value = ws.cell(row=row, column=col + 1)
                    if cell_value.value:
                        max_length = max(max_length, len(str(cell_value.value)))
                    cell_value.alignment = center_alignment  # Center align the cell

                ws.column_dimensions[ws.cell(row=1, column=col + 1).column_letter].width = min(max_length + 2, max_column_width)

                # Apply border to each cell in the column
                for row in ws.iter_rows(min_row=2, max_row=len(data) + 1, min_col=col + 1, max_col=col + 1):
                    for cell in row:
                        cell.border = thin_border
                        cell.alignment = center_alignment  # Center align the cell

            # Save the workbook again
            wb.save(file_path)


    def open_file_dialog_signature(self):
        # Open a file dialog and allow the user to select an image file
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        
        # Set the file type filter to PNG and JPEG files only
        file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg)")
        file_dialog.setViewMode(QFileDialog.List)
        
        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                # Process the selected file (for now, just load and display it)
                file_path = selected_files[0]  # Get the first selected file
                
                # Load the image using QPixmap
                pixmap = QPixmap(file_path)
                
                if not pixmap.isNull():
                    # Scale the pixmap to fit the label while maintaining the aspect ratio
                    label_size = self.dialog_ui.signature_frame.size()
                    scaled_pixmap = pixmap.scaled(
                        label_size,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    
                    # Set the scaled pixmap on the label
                    self.dialog_ui.signature_frame.setPixmap(scaled_pixmap)
                    
                    # Read the image file as binary
                    with open(file_path, "rb") as image_file:
                        self.signature_data = image_file.read()  # Store binary data for the signature

                    # Ensure the label does not stretch the image
                    self.dialog_ui.signature_frame.setScaledContents(False)


    def open_file_dialog_id(self):
        # Open a file dialog and allow the user to select an image file
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        
        # Set the file type filter to PNG and JPEG files only
        file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg)")
        file_dialog.setViewMode(QFileDialog.List)
        
        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                # Process the selected file (for now, just load and display it)
                file_path = selected_files[0]  # Get the first selected file
                
                # Load the image using QPixmap
                pixmap = QPixmap(file_path)
                
                if not pixmap.isNull():
                    # Get the label size
                    label_size = self.dialog_ui.id_pic_frame.size()
                    
                    # Scale the pixmap while keeping the aspect ratio
                    scaled_pixmap = pixmap.scaled(
                        label_size,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    
                    # Set the scaled pixmap on the label
                    self.dialog_ui.id_pic_frame.setPixmap(scaled_pixmap)
                    
                    # Align the pixmap to the center of the label to avoid stretching
                    self.dialog_ui.id_pic_frame.setAlignment(Qt.AlignCenter)

                    # Read the image file as binary (use PNG or other lossless format if possible)
                    with open(file_path, "rb") as image_file:
                        self.id_pic_data = image_file.read()  # Store binary data for the ID picture

                    # Ensure the label does not stretch the image
                    self.dialog_ui.id_pic_frame.setScaledContents(False)

    def open_file_dialog_thumb(self):
        # Open a file dialog and allow the user to select an image file
        file_dialog = QFileDialog(self)
        file_dialog.setFileMode(QFileDialog.ExistingFiles)
        
        # Set the file type filter to PNG and JPEG files only
        file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg)")
        file_dialog.setViewMode(QFileDialog.List)
        
        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()
            if selected_files:
                # Process the selected file
                file_path = selected_files[0]  # Get the first selected file
                
                # Load the image using QPixmap
                pixmap = QPixmap(file_path)
                
                if not pixmap.isNull():
                    # Get the label size
                    label_size = self.dialog_ui.thumb_frame.size()
                    
                    # Scale the pixmap while keeping the aspect ratio
                    scaled_pixmap = pixmap.scaled(
                        label_size,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    
                    # Set the scaled pixmap on the thumbnail label
                    self.dialog_ui.thumb_frame.setPixmap(scaled_pixmap)
                    
                    # Align the pixmap to the center of the label to avoid stretching
                    self.dialog_ui.thumb_frame.setAlignment(Qt.AlignCenter)

                    # Read the image file as binary
                    with open(file_path, "rb") as image_file:
                        self.thumb_data = image_file.read()  # Store binary data for the thumbnail

                    # Ensure the label does not stretch the image
                    self.dialog_ui.thumb_frame.setScaledContents(False)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())