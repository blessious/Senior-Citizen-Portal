import datetime
import mysql.connector
from mysql.connector import Error
from mysql.connector.pooling import MySQLConnectionPool
from PySide6.QtWidgets import QMessageBox
from PySide6.QtCore import QTimer, QObject, Signal
from datetime import datetime
import threading
import time

class DatabaseConnection(QObject):
    # Signal to notify when data changes occur
    data_changed = Signal()
    
    def __init__(self, server_ip="192.168.1.93"):
        super().__init__()
        self.server_ip = server_ip
        self.connection_pool = None
        self.last_sync_time = datetime.now()
        
        # Setup connection pool for multiple users
        self.setup_connection_pool()
        
        # Setup periodic sync check
        self.sync_timer = QTimer()
        self.sync_timer.timeout.connect(self.check_for_updates)
        self.sync_timer.start(5000)  # Check every 5 seconds

    def setup_connection_pool(self):
        """Setup connection pool for multiple concurrent connections"""
        try:
            # Database connection parameters for network access
            config = {
                'host': self.server_ip,
                'user': 'root',
                'password': '1234',
                'database': 'db_senior',
                'pool_name': 'senior_pool',
                'pool_size': 10,  # Maximum 10 concurrent connections
                'pool_reset_session': True,
                'autocommit': True,
                'connect_timeout': 10,
                'connection_timeout': 10
            }
            
            self.connection_pool = MySQLConnectionPool(**config)
            print(f"Successfully connected to database server at {self.server_ip}")
            
        except Error as e:
            print(f"Error creating connection pool: {e}")
            self.connection_pool = None

    def get_connection(self):
        """Get a connection from the pool"""
        if self.connection_pool:
            try:
                return self.connection_pool.get_connection()
            except Error as e:
                print(f"Error getting connection: {e}")
                # Try to recreate pool
                self.setup_connection_pool()
                if self.connection_pool:
                    return self.connection_pool.get_connection()
        return None

    def ensure_connection(self):
        """Ensure connection pool is available"""
        if self.connection_pool is None:
            self.setup_connection_pool()

    def check_for_updates(self):
        """Check if there are any updates since last sync"""
        try:
            connection = self.get_connection()
            if connection:
                with connection.cursor() as cursor:
                    # Check for records modified after last sync
                    query = """
                        SELECT COUNT(*) FROM senior_citizens_new 
                        WHERE created_at > %s OR updated_at > %s
                    """
                    cursor.execute(query, (self.last_sync_time, self.last_sync_time))
                    result = cursor.fetchone()
                    
                    if result and result[0] > 0:
                        self.data_changed.emit()  # Notify UI to refresh
                        self.last_sync_time = datetime.now()
                        
                connection.close()
        except Error as e:
            print(f"Error checking for updates: {e}")

    def check_duplicate(self, first_name, last_name):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return False
            
        try:
            query = (
                "SELECT COUNT(*) FROM senior_citizens_new "
                "WHERE first_name = %s AND last_name = %s AND hidden = FALSE"
            )
            with connection.cursor() as cursor:
                cursor.execute(query, (first_name, last_name))
                result = cursor.fetchone()
                return result[0] > 0
        except Error as e:
            print(f"Error: {e}")
            return False
        finally:
            connection.close()

    def add_senior(self, brgy_id, first_name, last_name, suffix=None, middle_name=None, gender=None,
                address=None, sss=None, gsis=None, social_pension=None, indigent=None,
                status=None, birthday=None, age=None, id_pic=None, signature=None, thumbmark=None):
        
        brgy_id = str(brgy_id)

        if not all([brgy_id, first_name, last_name, address, gender, status, birthday]):
            raise ValueError("All required fields must be filled out.")

        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            raise Exception("Could not establish database connection")

        try:
            with connection.cursor() as cursor:
                # Start transaction for atomic operation
                connection.start_transaction()
                
                # Check for duplicate with lock to prevent race conditions
                duplicate_query = """
                    SELECT COUNT(*) FROM senior_citizens_new 
                    WHERE first_name = %s AND last_name = %s AND birthday = %s
                    FOR UPDATE
                """
                cursor.execute(duplicate_query, (first_name, last_name, birthday))
                (count,) = cursor.fetchone()

                if count > 0:
                    connection.rollback()
                    raise ValueError("Duplicate record: A senior with the same first name, last name, and birthday already exists.")

                # Insert if no duplicate
                current_time = datetime.now()
                insert_query = """
                    INSERT INTO senior_citizens_new 
                    (brgy_id, first_name, last_name, suffix, middle_name, gender, address, 
                    sss, gsis, social_pension, indigent, status, birthday, age, 
                    id_pic, signature, thumbmark, created_at, updated_at)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                values = (
                    brgy_id, first_name, last_name, suffix, middle_name, gender, address,
                    sss, gsis, social_pension, indigent, status, birthday, age,
                    id_pic, signature, thumbmark, current_time, current_time
                )

                cursor.execute(insert_query, values)
                connection.commit()
                
                # Emit signal for real-time sync
                self.data_changed.emit()
                
                return cursor.rowcount

        except Error as e:
            connection.rollback()
            print(f"Database error: {e}")
            return 0
        except ValueError as ve:
            connection.rollback()
            raise ve
        finally:
            connection.close()

    def fetch_seniors(self, address=None, gender=None, search_text=None, from_date=None, to_date=None, age=None):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = "SELECT * FROM senior_citizens_new WHERE hidden = FALSE"
            params = []

            # Filter by age if provided
            if age is not None:
                current_date = datetime.now()
                birth_year = current_date.year - age  # Calculate birth year

                # Get start and end of the birth year
                start_date = f"{birth_year}-01-01"
                end_date = f"{birth_year}-12-31"

                # Add condition to the query for age
                query += " AND birthday BETWEEN %s AND %s"
                params.append(start_date)
                params.append(end_date)

            # Filter by address if provided
            if address:
                query += " AND address = %s"
                params.append(address)

            # Filter by gender if provided
            if gender:
                query += " AND gender = %s"
                params.append(gender)

            # Filter by date range if provided
            if from_date and to_date:
                query += " AND birthday BETWEEN %s AND %s"
                params.append(from_date)
                params.append(to_date)

            # Search filter if text is provided
            if search_text:
                query += (" AND (first_name LIKE %s OR last_name LIKE %s OR suffix LIKE %s OR "
                        "middle_name LIKE %s OR address LIKE %s OR status LIKE %s "
                        "OR gsis LIKE %s OR sss LIKE %s OR social_pension LIKE %s "
                        "OR indigent LIKE %s)")
                # Change the multiplier to 10 instead of 11, so we have exactly 10 search parameters.
                search_params = [f"%{search_text}%"] * 10
                params.extend(search_params)

            # Add ordering for consistent results
            query += " ORDER BY created_at DESC"

            # Debug prints
            print(f"Query: {query}")
            print(f"Params: {params}")

            # Optional check: number of params should equal number of %s placeholders
            if len(params) != query.count('%s'):
                print(f"Error: Mismatch in parameters and placeholders. Parameters: {len(params)}, Placeholders: {query.count('%s')}")
                return []

            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query, tuple(params))
                result = cursor.fetchall()
                return result

        except Error as e:
            print(f"Error: {e}")
            return []
        finally:
            connection.close()

    def hide_senior(self, brgy_id):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0
            
        try:
            current_time = datetime.now()
            query = "UPDATE senior_citizens_new SET hidden = TRUE, updated_at = %s WHERE brgy_id = %s"
            with connection.cursor() as cursor:
                cursor.execute(query, (current_time, brgy_id))
                connection.commit()
                
                # Emit signal for real-time sync
                self.data_changed.emit()
                
                return cursor.rowcount
        except Error as e:
            print(f"Error: {e}")
            return 0
        finally:
            connection.close()

    def show_message_box(self, title, message, icon_type):
        msg = QMessageBox()
        msg.setIcon(icon_type)
        msg.setWindowTitle(title)
        msg.setText(message)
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

    def fetch_senior_by_id(self, brgy_id):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = "SELECT * FROM senior_citizens_new WHERE brgy_id = %s"
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query, (brgy_id,))
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching senior by ID: {e}")
            return []
        finally:
            connection.close()

    def update_senior(self, first_name, last_name, suffix=None, middle_name=None,
                    gender=None, address=None, sss=None, gsis=None, social_pension=None,
                    indigent=None, status=None, birthday=None, age=None,
                    id_pic=None, signature=None, thumbmark=None,
                    lookup_brgy_id=None):

        if not first_name or not last_name or not gender:
            raise ValueError("First name, last name, and gender are required fields.")

        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0

        try:
            current_time = datetime.now()
            query = """
                UPDATE senior_citizens_new 
                SET first_name = %s, last_name = %s, suffix = %s, middle_name = %s, gender = %s, 
                    address = %s, sss = %s, gsis = %s, social_pension = %s, indigent = %s, status = %s, 
                    birthday = %s, id_pic = %s, signature = %s, thumbmark = %s, age = %s, updated_at = %s
                WHERE brgy_id = %s
            """

            values = (
                first_name, last_name, suffix, middle_name, gender, address,
                sss, gsis, social_pension, indigent, status, birthday,
                id_pic, signature, thumbmark, age, current_time,
                lookup_brgy_id
            )

            with connection.cursor() as cursor:
                cursor.execute(query, values)
                connection.commit()
                
                # Emit signal for real-time sync
                self.data_changed.emit()
                
                return cursor.rowcount

        except Error as e:
            print(f"Error during database update: {e}")
            return 0
        finally:
            connection.close()

    def update_brgy_id(self, old_id, new_id):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0
            
        try:
            current_time = datetime.now()
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE senior_citizens_new SET brgy_id = %s, updated_at = %s WHERE brgy_id = %s",
                    (new_id, current_time, old_id)
                )
                connection.commit()
                
                # Emit signal for real-time sync
                self.data_changed.emit()
                
                return cursor.rowcount
        except Error as e:
            print(f"Error updating brgy_id: {e}")
            return 0
        finally:
            connection.close()

    def fetch_summary(self):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = """
                SELECT address AS barangay,
                    SUM(CASE WHEN gender = 'Male' THEN 1 ELSE 0 END) AS male,
                    SUM(CASE WHEN gender = 'Female' THEN 1 ELSE 0 END) AS female,
                    COUNT(*) AS total
                FROM senior_citizens_new
                WHERE hidden = FALSE
                GROUP BY address
                ORDER BY address ASC;
            """
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching summary: {e}")
            return []
        finally:
            connection.close()

    def fetch_social_pension_summary(self):
        """Fetches a summary of social pension counts by barangay, specifically counting seniors with 'Yes' in social_pension."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = """
                    SELECT address AS barangay,
                        COUNT(*) AS total_seniors,
                        SUM(CASE WHEN social_pension = 'Yes' THEN 1 ELSE 0 END) AS social_pension_count
                    FROM senior_citizens_new
                    WHERE hidden = FALSE
                    GROUP BY address
                    ORDER BY address ASC;

            """
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching social pension summary: {e}")
            return []
        finally:
            connection.close()
        
    def fetch_sss_summary(self):
        """Fetches a summary of SSS counts by barangay, specifically counting seniors with 'Yes' in the sss field."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = """
                SELECT address AS barangay,
                    COUNT(*) AS total_seniors,
                    SUM(CASE WHEN sss = 'Yes' THEN 1 ELSE 0 END) AS sss_count
                FROM senior_citizens_new
                WHERE hidden = FALSE
                GROUP BY address
                ORDER BY address ASC;
            """
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching SSS summary: {e}")
            return []
        finally:
            connection.close()

    def fetch_gsis_summary(self):
        """Fetches a summary of GSIS counts by barangay, specifically counting seniors with 'Yes' in the gsis field."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = """
                SELECT address AS barangay,
                    COUNT(*) AS total_seniors,
                    SUM(CASE WHEN gsis = 'Yes' THEN 1 ELSE 0 END) AS gsis_count
                FROM senior_citizens_new
                WHERE hidden = FALSE
                GROUP BY address
                ORDER BY address ASC;
            """
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching GSIS summary: {e}")
            return []
        finally:
            connection.close()

    def fetch_summary_age(self):
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = """
            SELECT 
                age_ranges.age_range,
                COALESCE(SUM(CASE WHEN gender = 'Male' THEN 1 ELSE 0 END), 0) AS male,
                COALESCE(SUM(CASE WHEN gender = 'Female' THEN 1 ELSE 0 END), 0) AS female,
                COALESCE(COUNT(*), 0) AS total
            FROM (
                SELECT '60-69' AS age_range
                UNION ALL SELECT '70-79'
                UNION ALL SELECT '80-89'
                UNION ALL SELECT '90-99'
                UNION ALL SELECT '100-109'
            ) AS age_ranges
            LEFT JOIN senior_citizens_new ON 
                (   (age BETWEEN 60 AND 69 AND age_ranges.age_range = '60-69') OR
                    (age BETWEEN 70 AND 79 AND age_ranges.age_range = '70-79') OR
                    (age BETWEEN 80 AND 89 AND age_ranges.age_range = '80-89') OR
                    (age BETWEEN 90 AND 99 AND age_ranges.age_range = '90-99') OR
                    (age >= 100 AND age_ranges.age_range = '100-109')
                )
            WHERE hidden = FALSE
            GROUP BY age_ranges.age_range
            ORDER BY age_ranges.age_range;
            """
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching age summary: {e}")
            return []
        finally:
            connection.close()

    def count_males(self):
        """Returns the total number of male seniors in the database."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0
            
        try:
            query = """
                SELECT COUNT(*) AS total_males
                FROM senior_citizens_new
                WHERE gender = 'Male' AND hidden = FALSE;
            """
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchone()
                return result[0] if result else 0
        except Error as e:
            print(f"Error counting males: {e}")
            return 0
        finally:
            connection.close()

    def count_females(self):
        """Returns the total number of female seniors in the database."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0
            
        try:
            query = """
                SELECT COUNT(*) AS total_females
                FROM senior_citizens_new
                WHERE gender = 'Female' AND hidden = FALSE;
            """
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchone()
                return result[0] if result else 0
        except Error as e:
            print(f"Error counting females: {e}")
            return 0
        finally:
            connection.close()

    def count_social_pensioners(self):
        """Returns the total number of seniors with a 'Yes' value in social pension."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0
            
        try:
            query = """
                SELECT COUNT(*) AS total_social_pensioners
                FROM senior_citizens_new
                WHERE social_pension = 'Yes' AND hidden = FALSE;
            """
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchone()
                return result[0] if result else 0
        except Error as e:
            print(f"Error counting social pensioners: {e}")
            return 0
        finally:
            connection.close()

    def count_all_seniors(self):
        """Returns the total number of seniors in the database."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return 0
            
        try:
            # SQL query to count all seniors that are not hidden
            query = """
                SELECT COUNT(*) AS total_seniors
                FROM senior_citizens_new
                WHERE hidden = FALSE;
            """
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchone()
                # Return the total count of seniors, or 0 if no result
                return result[0] if result else 0
        except Error as e:
            print(f"Error counting all seniors: {e}")
            return 0  # Return 0 in case of an error
        finally:
            connection.close()

    def get_current_senior_id(self, prefix):
        """Get the current highest senior ID for a given prefix (including hidden ones)."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return None
            
        try:
            query = f"""
                SELECT brgy_id 
                FROM senior_citizens_new 
                WHERE brgy_id LIKE '{prefix}%'
                ORDER BY brgy_id DESC 
                LIMIT 1
            """
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchone()
                return result[0] if result else None
        except Error as e:
            print(f"Error fetching current senior ID: {e}")
            return None
        finally:
            connection.close()

    def fetch_birthdays_this_month(self):
        """Fetches all seniors with birthdays occurring in the current month."""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            # SQL query to fetch seniors with birthdays in the current month
            query = """
                SELECT * 
                FROM senior_citizens_new
                WHERE hidden = FALSE AND MONTH(birthday) = MONTH(CURRENT_DATE)
            """

            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching birthdays this month: {e}")
            return []
        finally:
            connection.close()

    def fetch_birthdays_for_month(self, selected_month):
        """
        Fetches all seniors with birthdays in the specified month
        """
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return []
            
        try:
            query = """
                SELECT first_name, last_name, gender, address, birthday, brgy_id
                FROM senior_citizens_new 
                WHERE hidden = FALSE AND MONTH(birthday) = %s
            """
            
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query, (selected_month,))
                result = cursor.fetchall()
                return result
        except Error as e:
            print(f"Error fetching birthdays for month {selected_month}: {e}")
            return []
        finally:
            connection.close()
    
    def get_senior_images(self, brgy_id):
        """Get senior images by brgy_id"""
        self.ensure_connection()
        connection = self.get_connection()
        if not connection:
            return None
            
        try:
            query = "SELECT id_pic, signature, thumbmark FROM senior_citizens_new WHERE brgy_id = %s"
            with connection.cursor() as cursor:
                cursor.execute(query, (brgy_id,))
                result = cursor.fetchone()
                return result  # Returns (id_pic, signature, thumbmark) if found, otherwise None
        except Error as e:
            print(f"Error fetching senior images: {e}")
            return None
        finally:
            connection.close()

    def __del__(self):
        """Cleanup when object is destroyed"""
        if hasattr(self, 'sync_timer'):
            self.sync_timer.stop()
        print("Database connection pool closed.")