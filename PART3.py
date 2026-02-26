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
            

    def export_to_excel_payroll(self):
        try:
            # Get selected month
            selected_month = self.comboBox_month.currentText()
            if not selected_month or selected_month == "Select a month":
                print("Please select a month.")
                return

            # Adjust the path if automate_excel.py is in a different directory
            script_path = os.path.join(os.getcwd(), "automate_excel.py")

            # Run the Python script with the selected month as an argument
            subprocess.run(["python", script_path, selected_month], check=True)
            print("Payroll Excel export successful.")
        except subprocess.CalledProcessError as e:
            print("Error running automate_excel.py:", e)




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

# ----------------------------- 🎹 EVENT HANDLERS -----------------------------------

    def keyPressEvent(self, event):
        # Check for Ctrl+N
        if event.modifiers() & Qt.ControlModifier and event.key() == Qt.Key_N:
            self.show_add_dialog()
        else:
            super().keyPressEvent(event)  # Call base class method for other key events


# ════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())