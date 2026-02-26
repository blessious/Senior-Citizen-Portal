import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTableWidget, QTableWidgetItem, 
    QPushButton, QVBoxLayout, QWidget
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Zoomable Table Example")
        
        # Create a central widget and layout
        self.central_widget = QWidget()
        self.layout = QVBoxLayout(self.central_widget)

        # Create a QTableWidget
        self.table_widget = QTableWidget(10, 5)  # 10 rows and 5 columns
        self.populate_table()

        # Create zoom buttons
        self.zoom_in_button = QPushButton("Zoom In")
        self.zoom_out_button = QPushButton("Zoom Out")
        
        self.zoom_in_button.clicked.connect(self.zoom_in)
        self.zoom_out_button.clicked.connect(self.zoom_out)

        # Add widgets to the layout
        self.layout.addWidget(self.table_widget)
        self.layout.addWidget(self.zoom_in_button)
        self.layout.addWidget(self.zoom_out_button)

        self.setCentralWidget(self.central_widget)
        self.zoom_factor = 1.0

    def populate_table(self):
        for row in range(10):
            for column in range(5):
                item = QTableWidgetItem(f"Item {row},{column}")
                self.table_widget.setItem(row, column, item)

    def zoom_in(self):
        self.zoom_factor += 0.1
        self.update_table_font()

    def zoom_out(self):
        if self.zoom_factor > 0.1:  # Prevent zooming out too much
            self.zoom_factor -= 0.1
            self.update_table_font()

    def update_table_font(self):
        font_size = 10 + int(self.zoom_factor * 10)  # Base size + scaling
        font = self.table_widget.font()
        font.setPointSize(font_size)
        self.table_widget.setFont(font)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
