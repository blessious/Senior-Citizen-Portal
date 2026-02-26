class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ------------------------- 🧱 BASIC WINDOW SETUP -----------------------------

        self.setWindowTitle("Senior Citizen Portal")
        self.setWindowIcon(QIcon("C:\\Users\\admin\\Pictures\\Saved Pictures\\logo.ico"))
        self.ui.icon_only_widget.hide()

        # ------------------------- 🗃️ INITIALIZE DATABASE -----------------------------

        self.db = DatabaseConnection()

        # ------------------------- 🔗 BUTTON CONNECTIONS - NAVIGATION ---------------------------


        self.ui.dashboard_btn_1.clicked.connect(self.on_dashboard_btn_1_toggled)
        self.ui.dashboard_btn_2.clicked.connect(self.on_dashboard_btn_2_toggled)
        self.ui.records_btn_1.clicked.connect(self.on_records_btn_1_toggled)
        self.ui.records_btn_2.clicked.connect(self.on_records_btn_2_toggled)
        self.ui.settings_btn_1.clicked.connect(self.on_settings_btn_1_toggled)
        self.ui.settings_btn_2.clicked.connect(self.on_settings_btn_2_toggled)

        # ═══════ 🔘 BUTTON CONNECTIONS - ACTIONS 🔘 ══════════════

        self.ui.add_btn.clicked.connect(self.show_add_dialog)
        self.ui.edit_btn.clicked.connect(self.show_edit_dialog)
        self.ui.delete_btn.clicked.connect(self.hide_selected_row)

        # --------------------- 🔗 BUTTON CONNECTIONS - EXPORT---------------------------------

        self.ui.print_btn.clicked.connect(self.export_to_excel_masterlist)
        self.ui.print_btn_barangay.clicked.connect(self.export_to_excel_barangay)
        self.ui.print_btn_age.clicked.connect(self.export_to_excel_age)
        self.ui.print_btn_socpen.clicked.connect(self.export_to_excel_socpen)
        self.ui.payroll_btn.clicked.connect(self.export_to_excel_payroll)
        self.comboBox_month = self.findChild(QComboBox, "comboBox_month")

       # --------------------- 🔐 BUTTON CONNECTIONS - LOGOUT--------------------------------

        self.ui.logout_btn_2.clicked.connect(self.show_logout_confirmation)

        # --------------------- 📅 DATE PICKER CONNECTIONS ---------------------------------

        self.ui.from_calendar.dateChanged.connect(self.update_label)
        self.ui.to_calendar.dateChanged.connect(self.update_label)
        self.ui.from_calendar.dateChanged.connect(self.filter_table)
        self.ui.to_calendar.dateChanged.connect(self.filter_table)

        # --------------------- 🔍 FILTER INPUT CONNECTIONS ---------------------------------

        self.ui.comboBox_barangay.currentIndexChanged.connect(self.filter_table)
        self.ui.comboBox_gender.currentIndexChanged.connect(self.filter_table)
        self.ui.comboBox_age.currentIndexChanged.connect(self.filter_table)
        self.ui.search_lineedit.textChanged.connect(self.filter_table)
        self.ui.clear_btn.clicked.connect(self.clear_filters)

        # ═══════ 🗂️ WIDGET REFERENCES ═══════

        self.table_birthday = self.ui.table_birthday
        self.table_birthday.resizeColumnsToContents()

        self.result_table = self.ui.tableWidget
        self.tableWidget_summary = self.ui.tableWidget_summary
        self.tableWidget_age = self.ui.tableWidget_age
        self.tableWidget_socpen = self.ui.tableWidget_socpen
        self.tableWidget_sss = self.ui.tableWidget_sss  
        self.tableWidget_gsis = self.ui.tableWidget_gsis

        self.total_num_label = self.ui.total_num
        self.total_dashboard = self.ui.total_dashboard
        self.edit_info = self.ui.edit_btn
        self.date_label = self.ui.date_label
        self.time_label = self.ui.time_label
        self.male_total = self.ui.male_total

        # ═══════ 🧮 LOAD INITIAL DATA ═══════

        self.show_data(self.db.fetch_seniors())
        self.show_summary_data(self.db.fetch_summary())
        self.show_summary_age(self.db.fetch_summary_age())
        self.show_birthday_this_month(self.db.fetch_birthdays_this_month())
        self.show_socpen_summary_data(self.db.fetch_social_pension_summary())
        self.show_sss_summary_data(self.db.fetch_sss_summary())
        self.show_gsis_summary_data(self.db.fetch_gsis_summary())

       # ═══════ ⏰ LIVE CLOCK (DATE & TIME) ═══════

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_date_time)
        self.timer.start(1000)

       # ═══════ 📅 SET DEFAULT CALENDAR DATES ═══════
        self.ui.from_calendar.setDate(QtCore.QDate(1800, 1, 1))
        self.ui.to_calendar.setDate(QtCore.QDate.currentDate())
        self.ui.date_range.setText("Date Range:")




# ----------------------------- 🧭 NAVIGATION & DASHBOARD -----------------------------------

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

# ----------------------------- 🔐 AUTHENTICATION & USER SESSION -----------------------------------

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

    def set_username_guest(self):
        self.ui.username_label.setText("Hello, Guest!")
        # Disable the buttons
        self.ui.add_btn.setEnabled(False)
        self.ui.delete_btn.setEnabled(False)
        self.ui.edit_btn.setEnabled(False)


# ----------------------------- 📦 DATA HANDLING & PROCESSING -----------------------------------

        # Initialize database with server IP
        self.db = DatabaseConnection(server_ip="192.168.1.17")
        
        # Connect to real-time sync signal
        self.db.data_changed.connect(self.on_data_changed)

    def on_data_changed(self):
        """Called when database data changes from other users"""
        self.filter_table()  # Refresh your table view

    def add_to_database(self):
        try:
            # Collect all form data
            address = self.address_dialog.currentText()
            first_name = self.first_name_dialog.text()
            last_name = self.last_name_dialog.text()
            suffix = self.suffix_dialog.text()
            middle_name = self.middle_name_dialog.text()
            gender = self.gender_dialog.currentText()
            brgy_id = self.generate_id(address)
            
            # Get checkbox values
            sss = "Yes" if self.checkBox_sss.isChecked() else "No"
            gsis = "Yes" if self.checkBox_gsis.isChecked() else "No"
            social_pension = "Yes" if self.checkBox_socialpension.isChecked() else "No"
            
            # Get dropdown values
            indigent = self.indigent_dialog.currentText()
            status = self.status_dialog.currentText()

            # Convert birthday to string and validate
            birthday_str = self.birthday_dialog.date().toString("yyyy-MM-dd")
            birthday = QDate.fromString(birthday_str, "yyyy-MM-dd")

            if not birthday.isValid():
                raise ValueError("Invalid birthday date.")

            # Calculate age
            age = self.calculate_age(birthday)
            
            # Send data to database
            result = self.db.add_senior(brgy_id,
                first_name, last_name, suffix, middle_name, gender, address,
                sss, gsis, social_pension, indigent, status,
                birthday_str, age, self.id_pic_data, self.signature_data, self.thumb_data
            )

            if result:
                # Clear the table and show only the newly added record
                self.show_only_latest_record(brgy_id, first_name, last_name, suffix, middle_name, 
                                            gender, address, sss, gsis, social_pension, indigent, 
                                            status, birthday_str, age)
                self.dialog.accept()
            else:
                QMessageBox.warning(self, "Database Error", "Failed to add data to the database.")

        except ValueError as ve:
            QMessageBox.warning(self, "Input Error", str(ve))
        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))

    def show_only_latest_record(self, brgy_id, first_name, last_name, suffix, middle_name, 
                            gender, address, sss, gsis, social_pension, indigent, 
                            status, birthday, age):
        # Clear the table
        self.result_table.setRowCount(0)  # Assuming your table widget is named table_widget
        
        # Add only the new record
        self.result_table.insertRow(0)
        
        # Add data to each column (adjust column indices based on your table structure)
        self.result_table.setItem(0, 0, QTableWidgetItem(str(brgy_id)))
        self.result_table.setItem(0, 1, QTableWidgetItem(first_name))
        self.result_table.setItem(0, 2, QTableWidgetItem(last_name))
        self.result_table.setItem(0, 3, QTableWidgetItem(suffix or ""))
        self.result_table.setItem(0, 4, QTableWidgetItem(middle_name or ""))
        self.result_table.setItem(0, 5, QTableWidgetItem(gender))
        self.result_table.setItem(0, 6, QTableWidgetItem(address))
        self.result_table.setItem(0, 7, QTableWidgetItem(sss))
        self.result_table.setItem(0, 8, QTableWidgetItem(gsis))
        self.result_table.setItem(0, 9, QTableWidgetItem(social_pension))
        self.result_table.setItem(0, 10, QTableWidgetItem(indigent))
        self.result_table.setItem(0, 11, QTableWidgetItem(status))
        self.result_table.setItem(0, 12, QTableWidgetItem(birthday))
        self.result_table.setItem(0, 13, QTableWidgetItem(str(age)))
   
        #Fit text
        self.result_table.resizeColumnsToContents()
        self.result_table.resizeRowsToContents()

        for col in range(self.result_table.columnCount()):
            item = self.result_table.item(0, col)
            if item:
                item.setTextAlignment(Qt.AlignCenter)

    def generate_id(self, address):
        """Generate a unique ID based on the selected address."""
        address_code_mapping = {
            "Agot": "AC-AGT", "Agumaymayan": "AC-AGU", "Amoingon": "AC-AMN", "Apitong": "AC-APT",
            "Balagasan": "AC-BAL", "Balaring": "AC-BLR", "Balimbing": "AC-BLM", "Balogo": "AC-BLG",
            "Bamban": "AC-BAM", "Bangbangalon": "AC-BAN", "Bantad": "AC-BND", "Bantay": "AC-BNY",
            "Bayuti": "AC-BAY", "Binunga": "AC-BIN", "Boi": "AC-BOI", "Boton": "AC-BOT",
            "Buliasnin": "AC-BUL", "Bunganay": "AC-BUN", "Caganhao": "AC-CAG", "Canat": "AC-CAN",
            "Catubugan": "AC-CAT", "Cawit": "AC-CAW", "Daig": "AC-DAI", "Daypay": "AC-DAY",
            "Duyay": "AC-DUY", "Hinapulan": "AC-HIN", "Ihatub": "AC-IHA", "Isok": "AC-ISKI",
            "Isok II Poblacion": "AC-ISKII", "Laylay": "AC-LAY", "Lupac": "AC-LUP", "Mahinhin": "AC-MAH",
            "Mainit": "AC-MAI", "Malbog": "AC-MLG", "Maligaya": "AC-MGY", "Malusak": "AC-MLK",
            "Mansiwat": "AC-MAN", "Mataas na Bayan": "AC-MNB", "Maybo": "AC-MAY", "Mercado": "AC-MER",
            "Murallon": "AC-MUR", "Ogbac": "AC-OGB", "Pawa": "AC-PAW", "Pili": "AC-PIL",
            "Poctoy": "AC-POC", "Poras": "AC-POR", "Puting Buhangin": "AC-PUB", "Puyog": "AC-PUY",
            "Sabong": "AC-SAB", "San Miguel": "AC-SML", "Santol": "AC-SNL", "Sawi": "AC-SAW",
            "Tabi": "AC-TAB", "Tabigue": "AC-TBG", "Tagwak": "AC-TAG", "Tambunan": "AC-TAM",
            "Tampus": "AC-TMS", "Tanza": "AC-TNZ", "Tugos": "AC-TGS", "Tumagabok": "AC-TMK",
            "Tumapon": "AC-TMN",
        }

        address_code = address_code_mapping.get(address, "UNKNOWN")
        current_id = self.db.get_current_senior_id(f"{address_code}-")

        if current_id:
            numeric_part = int(current_id.split('-')[-1])
            new_numeric_part = numeric_part + 1
        else:
            new_numeric_part = 1

        new_id = f"{address_code}-{str(new_numeric_part).zfill(4)}"
        return new_id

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

            # Validation
            if not first_name or not last_name or not gender:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Input Error")
                msg.setText("Please fill out the required fields (First Name, Last Name, Gender).")
                msg.setStyleSheet(self.dialog_style())
                msg.exec()
                return

            selected_items = self.result_table.selectedItems()
            if not selected_items:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Selection Error")
                msg.setText("Please select a row to update.")
                msg.setStyleSheet(self.dialog_style())
                msg.exec()
                return

            # Get birthday and compute age
            birth_date_qdate = self.birthday_dialog.date()
            birthday = birth_date_qdate.toString("yyyy-MM-dd")
            age = self.calculate_age(birth_date_qdate)

            selected_row = selected_items[0].row()
            current_brgy_id = self.result_table.item(selected_row, 0).text()
            current_address = self.result_table.item(selected_row, 6).text()

            new_brgy_id = self.generate_id(address) if address != current_address else current_brgy_id

            # If address changed, update the brgy_id in DB
            if new_brgy_id != current_brgy_id:
                self.db.update_brgy_id(current_brgy_id, new_brgy_id)
                current_brgy_id = new_brgy_id  # Use the updated ID moving forward

            id_pic_data = self.id_pic_data if hasattr(self, 'id_pic_data') else None
            signature_data = self.signature_data if hasattr(self, 'signature_data') else None
            thumb_data = self.thumb_data if hasattr(self, 'thumb_data') else None

            result = self.db.update_senior(
                first_name, last_name, suffix, middle_name, gender, address,
                sss, gsis, social_pension, indigent, status, birthday,
                age, id_pic_data, signature_data, thumb_data,
                current_brgy_id
            )

            if result > 0:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Information)
                msg.setWindowTitle("Success")
                msg.setText(f"Senior information updated successfully. BRGY ID: {current_brgy_id}")
                msg.setStyleSheet(self.dialog_style())
                msg.exec()
                self.dialog.accept()
                updated_row = self.db.fetch_senior_by_id(current_brgy_id)
                self.show_data(updated_row)
            else:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Database Error")
                msg.setText("Failed to update. Please make sure the record exists.")
                msg.setStyleSheet(self.dialog_style())
                msg.exec()

        except Exception as e:
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Critical)
            msg.setWindowTitle("Error")
            msg.setText(f"Something went wrong: {str(e)}")
            msg.setStyleSheet(self.dialog_style())
            msg.exec()


    def dialog_style(self):
        return """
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
        """



    def calculate_age(self, birth_date_qdate):
        today = QDate.currentDate()
        age = today.year() - birth_date_qdate.year()
        if (today.month() < birth_date_qdate.month()) or (today.month() == birth_date_qdate.month() and today.day() < birth_date_qdate.day()):
            age -= 1
        return age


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
        print(f"Selected Age: {age}")
        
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


# ----------------------------- 🪪 DIALOGS & UI COMPONENTS----------------------------------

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