from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QtCharts  # Importing QtCharts
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter

class ChartWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bar Chart Example")

        # Create a QChart object to hold the chart data
        chart = QtCharts.QChart()

        # Create a bar series and add data to it
        series = QtCharts.QBarSeries()

        bar_set = QtCharts.QBarSet("Category 1")
        bar_set.append([10, 20, 30, 40, 50])
        series.append(bar_set)

        chart.addSeries(series)

        # Create a QChartView to display the chart
        chart_view = QtCharts.QChartView(chart)

        # Optional: Set rendering hint for better quality
        chart_view.setRenderHint(QPainter.Antialiasing)

        # Set the chart view as the central widget of the window
        self.setCentralWidget(chart_view)

if __name__ == "__main__":
    app = QApplication([])
    window = ChartWindow()
    window.resize(800, 600)
    window.show()
    app.exec()
