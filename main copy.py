import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QDialog, QTableWidgetItem, QMessageBox, QFileDialog, QPushButton
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtCore import QDate, QTimer, QDateTime, Qt
from sidebar2_ui import Ui_MainWindow
from add_ui import Ui_senior_dialog
from update_ui import Ui_update_dialog
from database_connection import DatabaseConnection
import io
from PySide6.QtGui import QKeySequence

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # Additional setup if needed
        self.ui.icon_only_widget.hide()
        self.setWindowTitle("Senior Citizen Portal")
        self.setWindowIcon(QIcon("path/to/icon.png"))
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
        # Connect comboBox signals to filter method
        self.ui.comboBox_barangay.currentIndexChanged.connect(self.filter_table)
        self.ui.comboBox_gender.currentIndexChanged.connect(self.filter_table)
        self.ui.search_lineedit.textChanged.connect(self.filter_table)
        # Connect clear button to clear method
        self.ui.clear_btn.clicked.connect(self.clear_filters)
        self.result_table = self.ui.tableWidget
        self.total_num_label = self.ui.total_num  # Reference to the QLabel for total number
        self.total_num_label_dashboard = self.ui.total
        self.edit_info = self.ui.edit_btn
        # Add references for new labels
        self.total_male_label = self.ui.total_male
        self.total_female_label = self.ui.total_female
        self.date_label = self.ui.date_label  # Reference to the QLabel for date
        self.time_label = self.ui.time_label    # Reference to the QLabel for time
        # Load data when the application starts
        self.show_data(self.db.fetch_seniors())
        # Set up a timer to update the date and time every second
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_date_time)
        self.timer.start(1000)  # Update every second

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
            msg.setStyleSheet("""QMessageBox {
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
            }""")
            msg.exec()
            return  # Exit the method if no row is selected

        # Create and show the dialog if a row is selected
        self.dialog = QDialog(self)
        self.dialog_ui = Ui_update_dialog()
        self.dialog_ui.setupUi(self.dialog)

        # Access dialog UI elements
        self.first_name_dialog = self.dialog_ui.lineEdit_firstname
        self.id_no_dialog = self.dialog_ui.lineEdit_idno
        self.last_name_dialog = self.dialog_ui.lineEdit_lastname
        self.suffix_dialog = self.dialog_ui.lineEdit_suffix
        self.middle_name_dialog = self.dialog_ui.lineEdit_middlename
        self.gender_dialog = self.dialog_ui.comboBox_gender
        self.address_dialog = self.dialog_ui.comboBox_address
        self.sss_dialog = self.dialog_ui.lineEdit_sss
        self.gsis_dialog = self.dialog_ui.lineEdit_gsis
        self.social_pension_dialog = self.dialog_ui.lineEdit_socialpension
        self.indigent_dialog = self.dialog_ui.comboBox
        self.status_dialog = self.dialog_ui.comboBox_status
        self.birthday_dialog = self.dialog_ui.dateEdit

        # Add placeholders for image data
        self.id_pic_data = None
        self.signature_data = None

        # Connect buttons
        self.dialog_ui.cancel_btn.clicked.connect(self.dialog.reject)
        self.dialog_ui.upload_id.clicked.connect(self.open_file_dialog_id)
        self.dialog_ui.upload_sign.clicked.connect(self.open_file_dialog_signature)
        self.dialog_ui.update_btn.clicked.connect(self.update_senior_info)  # Connect the update button

        # Retrieve data from the selected row
        selected_row = selected_items[0].row()
        self.id_no_dialog.setText(self.result_table.item(selected_row, 1).text())  # ID No
        self.first_name_dialog.setText(self.result_table.item(selected_row, 2).text())  # First Name
        self.last_name_dialog.setText(self.result_table.item(selected_row, 3).text())  # Last Name
        self.suffix_dialog.setText(self.result_table.item(selected_row, 4).text())  # Suffix
        self.middle_name_dialog.setText(self.result_table.item(selected_row, 5).text())  # Middle Name
        self.gender_dialog.setCurrentText(self.result_table.item(selected_row, 6).text())  # Gender
        self.address_dialog.setCurrentText(self.result_table.item(selected_row, 7).text())  # Address
        self.birthday_dialog.setDate(QDate.fromString(self.result_table.item(selected_row, 8).text(), 'yyyy-MM-dd'))  # Birthday
        self.sss_dialog.setText(self.result_table.item(selected_row, 12).text())  # SSS
        self.gsis_dialog.setText(self.result_table.item(selected_row, 11).text())  # GSIS
        self.social_pension_dialog.setText(self.result_table.item(selected_row, 13).text())  # Social Pension
        self.indigent_dialog.setCurrentText(self.result_table.item(selected_row, 14).text())  # Indigent
        self.status_dialog.setCurrentText(self.result_table.item(selected_row, 10).text())  # Status

        # Execute the dialog
        self.dialog.exec()


    def update_senior_info(self):
        # Retrieve data from the dialog fields
        id_no = self.id_no_dialog.text()
        first_name = self.first_name_dialog.text()
        last_name = self.last_name_dialog.text()
        suffix = self.suffix_dialog.text()
        middle_name = self.middle_name_dialog.text()
        gender = self.gender_dialog.currentText()
        address = self.address_dialog.currentText()
        sss = self.sss_dialog.text()
        gsis = self.gsis_dialog.text()
        social_pension = self.social_pension_dialog.text()
        indigent = self.indigent_dialog.currentText()
        status = self.status_dialog.currentText()
        birthday = self.birthday_dialog.date().toString('yyyy-MM-dd')

        # Retrieve the id of the selected row
        selected_items = self.result_table.selectedItems()
        if selected_items:
            selected_row = selected_items[0].row()
            senior_id = self.result_table.item(selected_row, 0).text()  # Assuming 'Senior No.' is the first column

            # Call the method to update the senior in the database
            result = self.db.update_senior(
                senior_id, id_no, first_name, last_name, suffix, middle_name, gender, address, sss, gsis,
                social_pension, indigent, status, birthday
            )

            if result:
                self.filter_table()  # Refresh the table
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Information)
                msg.setWindowTitle("Success")
                msg.setText("The record has been updated.")
                msg.setStyleSheet("""QMessageBox {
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
                }""")
                msg.exec()
                self.dialog.accept()  # Close the dialog
            else:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Database Error")
                msg.setText("Failed to update the record in the database.")
                msg.setStyleSheet("""QMessageBox {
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
                }""")
                msg.exec()
        else:
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Warning)
            msg.setWindowTitle("Selection Error")
            msg.setText("Please select a row to update.")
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

        # Fetch data with filters
        result = self.db.fetch_seniors(address=address, gender=gender, search_text=search_text)
        self.show_data(result)

    def clear_filters(self):
        # Reset combo boxes and search line edit to default values
        self.ui.comboBox_barangay.setCurrentIndex(0)
        self.ui.comboBox_gender.setCurrentIndex(0)
        self.ui.search_lineedit.clear()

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
        self.id_no_dialog = self.dialog_ui.lineEdit_idno
        self.last_name_dialog = self.dialog_ui.lineEdit_lastname
        self.suffix_dialog = self.dialog_ui.lineEdit_suffix
        self.middle_name_dialog = self.dialog_ui.lineEdit_middlename
        self.gender_dialog = self.dialog_ui.comboBox_gender
        self.address_dialog = self.dialog_ui.comboBox_address
        self.sss_dialog = self.dialog_ui.lineEdit_sss
        self.gsis_dialog = self.dialog_ui.lineEdit_gsis
        self.social_pension_dialog = self.dialog_ui.lineEdit_socialpension
        self.indigent_dialog = self.dialog_ui.comboBox
        self.status_dialog = self.dialog_ui.comboBox_status
        self.birthday_dialog = self.dialog_ui.dateEdit
        # Add placeholders for image data
        self.id_pic_data = None
        self.signature_data = None
        # Connect the add button to the database function
        self.dialog_ui.add_btn_2.clicked.connect(self.add_to_database)
        # Connect the cancel button to close the dialog
        self.dialog_ui.cancel_btn.clicked.connect(self.dialog.reject)
        self.dialog_ui.upload_id.clicked.connect(self.open_file_dialog_id)
        self.dialog_ui.upload_sign.clicked.connect(self.open_file_dialog_signature)
        # Set focus on the username field
        self.dialog_ui.lineEdit_idno.setFocus()
        # Execute the dialog
        self.dialog.exec()

    def calculate_age(self, birthday):
        today = QDate.currentDate()
        birth_date = QDate.fromString(birthday, "yyyy-MM-dd")
        age = today.year() - birth_date.year()
        if (today.month() < birth_date.month()) or (today.month() == birth_date.month() and today.day() < birth_date.day()):
            age -= 1
        return age

    def add_to_database(self):
        try:
            id_no = self.id_no_dialog.text()
            first_name = self.first_name_dialog.text()
            last_name = self.last_name_dialog.text()
            suffix = self.suffix_dialog.text()
            middle_name = self.middle_name_dialog.text()
            gender = self.gender_dialog.currentText()
            address = self.address_dialog.currentText()
            sss = self.sss_dialog.text()
            gsis = self.gsis_dialog.text()
            social_pension = self.social_pension_dialog.text()
            indigent = self.indigent_dialog.currentText()
            status = self.status_dialog.currentText()
            birthday = self.birthday_dialog.date().toString("yyyy-MM-dd")
            age = self.calculate_age(birthday)

            # Add age to the database
            result = self.db.add_senior(id_no, first_name, last_name, suffix, middle_name, gender, address, sss, gsis, social_pension, indigent, status, birthday, age, self.id_pic_data, self.signature_data)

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
        headers = ["Senior No.", "ID No.", "First Name", "Last Name", "Suffix", "Middle Name", "Gender", "Address", "Birthday", "Age", "Status", "GSIS", "SSS", "Social Pension", "Indigent"]
        self.result_table.setRowCount(0)
        self.result_table.setColumnCount(len(headers))
        self.result_table.setHorizontalHeaderLabels(headers)

        male_count = 0
        female_count = 0

        if result:
            self.result_table.setRowCount(len(result))

            for row, info in enumerate(result):
                info_list = [
                    info.get("id", ""),
                    info.get("id_no", ""),
                    info.get("first_name", ""),
                    info.get("last_name", ""),
                    info.get("suffix", ""),
                    info.get("middle_name", ""),
                    info.get("gender", ""),
                    info.get("address", ""),
                    info.get("birthday", ""),
                    info.get("age", ""),
                    info.get("status", ""),
                    info.get("gsis", ""),
                    info.get("sss", ""),
                    info.get("social_pension", ""),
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
            self.total_num_label_dashboard.setText(str(len(result)))
            self.total_male_label.setText(f"Total Male: {male_count}")
            self.total_female_label.setText(f"Total Female: {female_count}")
                    # Resize columns to fit content
            self.result_table.resizeColumnsToContents()
            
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
            msg.setText("Please select a row to delete.")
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
        id_no_item = self.result_table.item(selected_row, 1)  # Adjust index as needed
        if id_no_item:
            id_no = id_no_item.text()

            # Confirmation dialog
            reply = QMessageBox(self)
            reply.setIcon(QMessageBox.Question)
            reply.setWindowTitle('Confirm')
            reply.setText(f"Are you sure you want to delete the row with ID No. {id_no}?")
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
                result = self.db.hide_senior(id_no)
                if result:
                    self.filter_table()  # Refresh the table
                    msg = QMessageBox(self)
                    msg.setIcon(QMessageBox.Information)
                    msg.setWindowTitle("Success")
                    msg.setText("The selected row has been deleted.")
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
            msg.setText("Failed to retrieve ID for the selected row.")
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
            
            

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())