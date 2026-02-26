import sys
import mysql.connector
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtCore import Qt
from login_ui import Ui_Login
from main import MainWindow
from PySide6.QtGui import QIcon, QPixmap

class LoginWindow(QWidget, Ui_Login):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # Set up the UI
        self.pushButton.clicked.connect(self.login_button_clicked)
        self.setWindowTitle("Login")
        self.guest_btn.clicked.connect(self.guest_button_clicked)

        # Set focus on the username field
        self.lineEdit.setFocus()
        self.setWindowIcon(QIcon("C:\\Users\\admin\Pictures\\Saved Pictures\\logo.ico"))
        
    def keyPressEvent(self, event):
        # Check if the Enter key was pressed
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.login_button_clicked()
        else:
            super().keyPressEvent(event)  # Call base class method for other key events
    
    def guest_button_clicked(self):
        self.new_window = MainWindow()
        self.new_window.set_username_guest()  # Call the method to set username as Guest
        self.new_window.show()
        self.close()

    def login_button_clicked(self):
        input_username = self.lineEdit.text()
        input_password = self.lineEdit_2.text()
        
        # Print entered username and password
        print(f"Attempting to login with Username: '{input_username}' and Password: '{input_password}'")  

        try:
            # Connect to MySQL database
            connection = mysql.connector.connect(
                host="192.168.1.93",
                user="root",
                password="1234",
                database="db_senior"
            )
            cursor = connection.cursor()

            # Print connection status
            print("Database connection successful.")

            # Query to retrieve all users for debugging
            cursor.execute("SELECT username, password FROM users")
            users = cursor.fetchall()

            print("Users in database:")
            if users:
                for user in users:
                    print(f"Username: {user[0]}, Password: {user[1]}")
            else:
                print("No users found in the database.")

            # Query to check if the username and password exist
            query = "SELECT * FROM users WHERE username = %s AND password = %s"
            cursor.execute(query, (input_username, input_password))
            
            result = cursor.fetchone()

            if result:
                # If login is successful, open the main window
                self.new_window = MainWindow()
                self.new_window.show()
                self.close()
            else:
                # Customize QMessageBox appearance
                msg_box = QMessageBox(self)
                msg_box.setIcon(QMessageBox.Warning)
                msg_box.setText("Invalid username or password")
                msg_box.setWindowTitle("Login Failed")
                msg_box.setStyleSheet("background-color: #2e2e2e; color: #ffffff;")
                msg_box.exec()

            cursor.close()
            connection.close()

        except mysql.connector.Error as err:
            msg_box = QMessageBox(self)
            msg_box.setIcon(QMessageBox.Critical)
            msg_box.setText(f"Error: {err}")
            msg_box.setWindowTitle("Database Error")
            msg_box.setStyleSheet("background-color: #2e2e2e; color: #ffffff;")
            msg_box.exec()

def main():
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()