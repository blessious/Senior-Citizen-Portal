# Senior Citizen Portal & Payroll System

A comprehensive desktop application designed for managing senior citizen records and automating payroll generation for the municipality.

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### 📋 Prerequisites

Before running the application, ensure you have the following installed:
* **Python 3.10 or higher**
* **MySQL Server** (via XAMPP, WAMP, or MySQL Community Server)

### 🔧 Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/Senior-Citizen-Portal.git
   cd Senior-Citizen-Portal
   ```

2. **Install Dependencies**
   Install the required Python libraries using pip:
   ```bash
   pip install PySide6 mysql-connector-python openpyxl pandas
   ```

3. **Database Setup**
   * Open your MySQL management tool (e.g., phpMyAdmin or MySQL Workbench).
   * Create a new database named `db_senior`.
   * Import the provided SQL file: `finalDB.sql` (or the latest `.sql` file in the directory).

4. **Configuration**
   * Open `database_connection.py`.
   * Locate the `server_ip` variable in the `__init__` method (approx. line 15).
   * Change it to `localhost` if you are running MySQL on the same machine:
     ```python
     self.db = DatabaseConnection(server_ip="localhost")
     ```
   * Ensure the database credentials (user and password) in `setup_connection_pool` match your MySQL setup.

### ▶️ Running the App

Once configured, launch the application by running:
```bash
python main.py
```

---

## 🛠️ Main Features

* **Dashboard Analytics**: Real-time summary of total seniors, gender distribution, and social pension status.
* **Record Management**: Add, update, and soft-delete senior citizen records.
* **Multimedia Storage**: Stores ID photos, signatures, and thumbmarks directly in the database as BLOBs.
* **Automated Payroll**: Generates Excel payroll files based on birth month using pre-defined templates.
* **Real-time Sync**: Automatically refreshes data when changes are detected from other users in a networked environment.

## 📂 Directory Structure

* `main.py`: The main application entry point.
* `database_connection.py`: Handles all MySQL interactions and real-time syncing.
* `automate_excel.py`: Logic for generating high-fidelity Excel reports.
* `*_ui.py`: Compiled Python files from Qt Designer layouts.
* `Payroll Templates/`: Contains the `.xlsx` templates used for report generation.

---

## 📄 License

This project is intended for municipal use and OJT training purposes.
