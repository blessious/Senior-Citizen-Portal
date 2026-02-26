    def show_message_box(self, title, message, icon_type):
        msg = QMessageBox()
        msg.setIcon(icon_type)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()

    def update_label(self):
        from_date = self.ui.from_calendar.date()
        to_date = self.ui.to_calendar.date()

        if from_date < to_date:
            from_date_str = from_date.toString("M/d/yyyy")
            to_date_str = to_date.toString("M/d/yyyy")
            self.ui.date_range.setText(f"Date Range: {from_date_str} - {to_date_str}")
        else:
            self.ui.date_range.setText("Error: 'From' date must be earlier than 'To' date.")


# ----------------------------- 📊 DATA DISPLAY -----------------------------------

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

                birthday = info.get("birthday")
                birthday = str(birthday) if birthday else ""

                age = info.get("age")
                age = str(age) if age is not None else ""

                info_list = [
                    info.get("brgy_id", ""),
                    info.get("first_name", ""),
                    info.get("last_name", ""),
                    info.get("suffix", ""),
                    info.get("middle_name", ""),
                    info.get("gender", ""),
                    info.get("address", ""),
                    birthday,
                    age,
                    info.get("status", ""),
                    "Yes" if gsis_value == "Yes" else "No",
                    "Yes" if sss_value == "Yes" else "No",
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
        headers = ["Barangay", "Social Pensioner"]
        self.tableWidget_socpen.setRowCount(0)  # Clear existing rows
        self.tableWidget_socpen.setColumnCount(len(headers))
        self.tableWidget_socpen.setHorizontalHeaderLabels(headers)

        # Initialize counters
        total_seniors = 0
        total_socpen = 0

        if result:
            # Sort the result alphabetically by barangay from A to Z (ascending, case-insensitive)
            result = sorted(result, key=lambda x: x.get("barangay", "").lower(), reverse=False)

            row = 0  # Start row for table
            for info in result:
                # Assuming info contains: {'barangay': ..., 'total_seniors': ..., 'social_pension_count': ...}
                barangay = info.get("barangay", "")
                social_pension_count = info.get("social_pension_count", 0)
                total = info.get("total_seniors", 0)

                # Skip the row if the social pension count is 0
                if social_pension_count == 0:
                    continue

                # Insert data into the table
                self.tableWidget_socpen.insertRow(row)  # Insert a new row at the correct position
                self.tableWidget_socpen.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_socpen.setItem(row, 1, QTableWidgetItem(str(social_pension_count)))
                self.tableWidget_socpen.setItem(row, 2, QTableWidgetItem(str(total)))

                # Update totals
                total_seniors += total
                total_socpen += social_pension_count

                row += 1  # Move to the next row for table

            # Add a final row for the totals at the bottom
            total_row = row  # The last row position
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
        headers = ["Barangay", "SSS Count", "Total Seniors"]
        self.tableWidget_sss.setRowCount(0)  # Clear existing rows
        self.tableWidget_sss.setColumnCount(len(headers))
        self.tableWidget_sss.setHorizontalHeaderLabels(headers)

        # Initialize counters
        total_seniors = 0
        total_sss = 0

        if result:
            # Sort the result alphabetically by barangay from A to Z (ascending, case-insensitive)
            result = sorted(result, key=lambda x: x.get("barangay", "").lower(), reverse=False)

            row = 0  # Start row for table
            for info in result:
                # Assuming info contains: {'barangay': ..., 'total_seniors': ..., 'sss_count': ...}
                barangay = info.get("barangay", "")
                sss_count = info.get("sss_count", 0)
                total = info.get("total_seniors", 0)

                # Skip the row if the count is 0
                if sss_count == 0:
                    continue

                # Insert data into the table
                self.tableWidget_sss.insertRow(row)  # Insert a new row at the correct position
                self.tableWidget_sss.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_sss.setItem(row, 1, QTableWidgetItem(str(sss_count)))
                self.tableWidget_sss.setItem(row, 2, QTableWidgetItem(str(total)))

                # Update totals
                total_seniors += total
                total_sss += sss_count

                row += 1  # Move to the next row for table

            # Add a final row for the totals at the bottom
            total_row = row  # The last row position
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
        headers = ["Barangay", "GSIS Count", "Total Seniors"]
        self.tableWidget_gsis.setRowCount(0)  # Clear existing rows
        self.tableWidget_gsis.setColumnCount(len(headers))
        self.tableWidget_gsis.setHorizontalHeaderLabels(headers)

        # Initialize counters
        total_seniors = 0
        total_gsis = 0

        if result:
            # Sort the result alphabetically by barangay from A to Z (ascending, case-insensitive)
            result = sorted(result, key=lambda x: x.get("barangay", "").lower(), reverse=False)

            row = 0  # Start row for table
            for info in result:
                # Assuming info contains: {'barangay': ..., 'total_seniors': ..., 'gsis_count': ...}
                barangay = info.get("barangay", "")
                gsis_count = info.get("gsis_count", 0)
                total = info.get("total_seniors", 0)

                # Skip the row if the count is 0
                if gsis_count == 0:
                    continue

                # Insert data into the table
                self.tableWidget_gsis.insertRow(row)  # Insert a new row at the correct position
                self.tableWidget_gsis.setItem(row, 0, QTableWidgetItem(barangay))
                self.tableWidget_gsis.setItem(row, 1, QTableWidgetItem(str(gsis_count)))
                self.tableWidget_gsis.setItem(row, 2, QTableWidgetItem(str(total)))

                # Update totals
                total_seniors += total
                total_gsis += gsis_count

                row += 1  # Move to the next row for table

            # Add a final row for the totals at the bottom
            total_row = row  # The last row position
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

# ----------------------------- 📂 FILE OPERATIONS & EXPORTS -----------------------------------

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