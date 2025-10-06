"""
Create MySQL database for Django application
Uses password: mysql@123
"""

import MySQLdb

def create_mysql_database():
    """Create the MySQL database if it doesn't exist."""
    print("Attempting to create MySQL database...")
    
    try:
        # Connect to MySQL without specifying a database
        conn = MySQLdb.connect(
            host='127.0.0.1',
            user='root',
            passwd='mysql@123',  # Hard-coded password
            port=3306
        )
        
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS medicalapp CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"Database 'medicalapp' created or already exists.")
        
        cursor.close()
        conn.close()
        
        return True
    except Exception as e:
        print(f"Error creating database: {e}")
        return False

if __name__ == "__main__":
    if create_mysql_database():
        print("\nDatabase created successfully. Next steps:")
        print("1. Run Django migrations: python manage.py migrate")
        print("2. Create a superuser: python manage.py createsuperuser")
        print("3. Run the server: python manage.py runserver")
    else:
        print("\nFailed to create database. Please check:")
        print("1. MySQL server is running")
        print("2. The password 'mysql@123' is correct for the root user")
        print("3. MySQL is properly installed")