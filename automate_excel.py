from openpyxl import load_workbook
import mysql.connector
import shutil
import os
import sys
import json
import calendar
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, filedialog

# Initialize Tkinter (for message boxes)
root = tk.Tk()
root.withdraw()

# Configuration file handling
def load_config():
    """Load configuration from config.json or create default if not exists"""
    config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json')
    
    default_config = {
        "templates_directory": "",
        "output_directory": "",
        "database": {
            "host": "localhost",
            "user": "root",
            "password": "1234",
            "database": "db_senior"
        }
    }
    
    if os.path.exists(config_file):
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
                # Merge with defaults to ensure all keys exist
                for key in default_config:
                    if key not in config:
                        config[key] = default_config[key]
                return config
        except Exception as e:
            messagebox.showerror("Config Error", f"Error reading config.json: {e}")
            return default_config
    else:
        # Create default config file
        try:
            with open(config_file, 'w') as f:
                json.dump(default_config, f, indent=4)
            messagebox.showinfo("Config Created", f"Default config.json created at:\n{config_file}\n\nPlease edit it with your paths and run again.")
        except Exception as e:
            messagebox.showerror("Config Error", f"Could not create config.json: {e}")
        return default_config

def get_directory_path(title, initial_dir=""):
    """Helper function to get directory path from user"""
    path = filedialog.askdirectory(title=title, initialdir=initial_dir)
    return path if path else ""

def setup_paths_interactively():
    """Interactive setup for first-time users"""
    messagebox.showinfo("Setup Required", "First time setup required. Please select your directories.")
    
    # Get templates directory
    templates_dir = get_directory_path("Select Payroll Templates Directory")
    if not templates_dir:
        messagebox.showerror("Setup Cancelled", "Templates directory is required. Exiting.")
        exit()
    
    # Get output directory
    output_dir = get_directory_path("Select Output Directory for Payroll Files")
    if not output_dir:
        messagebox.showerror("Setup Cancelled", "Output directory is required. Exiting.")
        exit()
    
    return templates_dir, output_dir

def validate_and_get_paths():
    """Validate paths and get them from config or user input"""
    config = load_config()
    
    templates_dir = config.get("templates_directory", "")
    output_dir = config.get("output_directory", "")
    
    # Check if paths are empty or don't exist
    if not templates_dir or not os.path.exists(templates_dir):
        if not templates_dir:
            messagebox.showinfo("Setup Needed", "Templates directory not configured.")
        else:
            messagebox.showerror("Path Error", f"Templates directory not found:\n{templates_dir}")
        
        templates_dir, output_dir = setup_paths_interactively()
        
        # Update config
        config["templates_directory"] = templates_dir
        config["output_directory"] = output_dir
        
        config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json')
        try:
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            messagebox.showerror("Config Error", f"Could not save config: {e}")
    
    if not output_dir or not os.path.exists(output_dir):
        if not output_dir:
            messagebox.showinfo("Setup Needed", "Output directory not configured.")
        else:
            messagebox.showerror("Path Error", f"Output directory not found:\n{output_dir}")
        
        templates_dir, output_dir = setup_paths_interactively()
        
        # Update config
        config["templates_directory"] = templates_dir
        config["output_directory"] = output_dir
        
        config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json')
        try:
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            messagebox.showerror("Config Error", f"Could not save config: {e}")
    
    return templates_dir, output_dir, config["database"]

# Get and validate paths
templates_dir, output_dir, db_config = validate_and_get_paths()

# --- Parse month argument ---
if len(sys.argv) < 2:
    messagebox.showerror("Missing Argument", "No month provided. Exiting.")
    exit()

month_name = sys.argv[1]
try:
    month_number = list(calendar.month_name).index(month_name)
except ValueError:
    messagebox.showerror("Invalid Month", f"Invalid month name: {month_name}")
    exit()

# --- Define template paths ---
payroll_template_path = os.path.join(templates_dir, "payroll_template.xlsx")

if not os.path.exists(payroll_template_path):
    messagebox.showerror("Missing Template", f"payroll_template.xlsx not found at:\n{payroll_template_path}")
    exit()

# Create output subdirectory if it doesn't exist
month_year = f"{month_name}-{datetime.now().year}"
final_output_dir = os.path.join(output_dir, "payroll")
if not os.path.exists(final_output_dir):
    os.makedirs(final_output_dir)

# --- Database connection class ---
class DatabaseConnection:
    def __init__(self, db_config):
        try:
            self.connection = mysql.connector.connect(
                host=db_config["host"],
                user=db_config["user"],
                password=db_config["password"],
                database=db_config["database"]
            )

            if self.connection.is_connected():
                print("Successfully connected to the database.")
            else:
                print("Failed to connect to the database.")
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
            self.connection = None

    def fetch_birthdays_this_month(self, selected_month):
        if not self.connection or not self.connection.is_connected():
            messagebox.showerror("Database Error", "Database connection is not active.")
            return []

        try:
            query = """
                SELECT first_name, last_name, gender, address, birthday, brgy_id
                FROM senior_citizens_new 
                WHERE hidden = FALSE AND MONTH(birthday) = %s
            """
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, (selected_month,))
            result = cursor.fetchall()
            cursor.close()
            return result
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Error fetching birthdays: {e}")
            return []

# --- Helper function to get template path and starting row ---
def get_template_info(file_index):
    if file_index == 1:
        # First file uses payroll_template.xlsx, starts at row 11
        template_path = payroll_template_path
        start_row = 11
        output_filename = f"{month_year}.xlsx"
    else:
        # Subsequent files use total_carried_forward_X.xlsx, start at row 12
        carried_forward_num = file_index - 1
        template_filename = f"total_carried_forward_{carried_forward_num}.xlsx"
        template_path = os.path.join(templates_dir, template_filename)
        start_row = 12
        output_filename = f"{month_year}_carried_forward_{carried_forward_num}.xlsx"
        
        # Check if the carried forward template exists
        if not os.path.exists(template_path):
            messagebox.showerror("Missing Template", f"Template not found: {template_filename}")
            return None, None, None
    
    return template_path, start_row, output_filename

# --- Fetch seniors and write to Excel ---
db = DatabaseConnection(db_config)
birthday_seniors = db.fetch_birthdays_this_month(month_number)

if not birthday_seniors:
    messagebox.showinfo("No Data", f"No seniors with birthdays found for {month_name}.")
    exit()

file_count = 1
wb = None
ws = None
row_num = None
created_files = []

for i, senior in enumerate(birthday_seniors):
    # Check if we need to start a new file (every 10 seniors)
    if i % 10 == 0:
        # Save previous file if it exists
        if wb is not None:
            output_path = os.path.join(final_output_dir, created_files[-1])
            wb.save(output_path)
        
        # Get template info for new file
        template_path, start_row, output_filename = get_template_info(file_count)
        if template_path is None:
            break
        
        # Copy template and load workbook
        try:
            output_path = os.path.join(final_output_dir, output_filename)
            shutil.copy(template_path, output_path)
            wb = load_workbook(output_path)
            ws = wb.active
            row_num = start_row
            created_files.append(output_filename)
            file_count += 1
        except Exception as e:
            messagebox.showerror("File Error", f"Error loading template {template_path}:\n{e}")
            exit(1)

    def get_top_left_cell(cell):
        for merged_range in ws.merged_cells.ranges:
            if cell.coordinate in merged_range:
                return ws.cell(row=merged_range.min_row, column=merged_range.min_col)
        return cell

    # Write senior data to current row
    cell_b = get_top_left_cell(ws[f'B{row_num}'])
    cell_h = get_top_left_cell(ws[f'H{row_num}'])
    cell_o = get_top_left_cell(ws[f'O{row_num}'])
    cell_s = get_top_left_cell(ws[f'S{row_num}'])
    cell_y = get_top_left_cell(ws[f'Y{row_num}'])
    cell_aa = get_top_left_cell(ws[f'AA{row_num}'])

    cell_b.value = f"{senior['first_name']} {senior['last_name']}"
    cell_h.value = senior['address']
    cell_o.value = senior['birthday'].strftime('%Y-%m-%d')
    cell_s.value = senior['brgy_id']
    cell_y.value = senior['gender']
    cell_aa.value = 500
    
    row_num += 1

# Save the last file
if wb is not None:
    output_path = os.path.join(final_output_dir, created_files[-1])
    wb.save(output_path)

messagebox.showinfo("Success", f"Excel files saved with {len(birthday_seniors)} seniors having birthdays in {month_name}.\nFiles created: {len(created_files)}\nOutput location: {final_output_dir}")