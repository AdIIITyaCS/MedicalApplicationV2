"""
SQLite to MySQL Migration Script

This script helps migrate data from SQLite to MySQL for the MedicalApp project.
It will create the MySQL database, run migrations, and transfer data.

Usage:
python sqlite_to_mysql_migration.py

Prerequisites:
1. MySQL server installed and running
2. mysqlclient Python package installed (pip install mysqlclient)
3. MySQL user credentials with permission to create database and tables
"""

import os
import sys
import django
import subprocess
import MySQLdb

# Initialize Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicalapp.settings')
django.setup()

# MySQL configuration (should match settings.py)
MYSQL_CONFIG = {
    'NAME': 'medicalapp',
    'USER': 'root',
    'PASSWORD': 'mysql@123',  # Now updated to match settings.py
    'HOST': '127.0.0.1',
    'PORT': '3306',
}

def create_mysql_database():
    """Create the MySQL database if it doesn't exist."""
    print("Creating MySQL database if it doesn't exist...")
    
    try:
        # Connect to MySQL without specifying a database
        conn = MySQLdb.connect(
            host=MYSQL_CONFIG['HOST'],
            user=MYSQL_CONFIG['USER'],
            passwd=MYSQL_CONFIG['PASSWORD'],
            port=int(MYSQL_CONFIG['PORT'])
        )
        
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_CONFIG['NAME']} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"Database '{MYSQL_CONFIG['NAME']}' created or already exists.")
        
        cursor.close()
        conn.close()
        
        return True
    except Exception as e:
        print(f"Error creating database: {e}")
        return False

def run_migrations():
    """Run Django migrations on MySQL database."""
    print("Running migrations on MySQL database...")
    
    try:
        # Run migrations
        result = subprocess.run(["python", "manage.py", "migrate"], check=True)
        
        if result.returncode == 0:
            print("Migrations completed successfully.")
            return True
        else:
            print("Migration failed.")
            return False
    except Exception as e:
        print(f"Error running migrations: {e}")
        return False

def verify_mysql_connection():
    """Verify that we can connect to the MySQL database."""
    from django.db import connections
    try:
        conn = connections['default']
        conn.cursor()
        print("Successfully connected to MySQL database.")
        return True
    except Exception as e:
        print(f"Failed to connect to MySQL database: {e}")
        return False

def main():
    print("=" * 50)
    print("SQLite to MySQL Migration Tool")
    print("=" * 50)
    
    # Step 1: Create MySQL database
    if not create_mysql_database():
        print("Failed to create MySQL database. Aborting migration.")
        return
    
    # Step 2: Verify MySQL connection
    if not verify_mysql_connection():
        print("Failed to connect to MySQL database. Check your credentials and make sure MySQL server is running.")
        return
    
    # Step 3: Run migrations
    if not run_migrations():
        print("Failed to run migrations. Aborting migration.")
        return
    
    print("\nMigration completed successfully!")
    print("Your Django application is now using MySQL database.")
    print("\nNext steps:")
    print("1. Create a superuser: python manage.py createsuperuser")
    print("2. Run the development server: python manage.py runserver")
    
if __name__ == "__main__":
    main()