"""
Simple MySQL Database Setup Script for MedicalApp

This script will:
1. Prompt for your MySQL root password
2. Create the medicalapp database
3. Run Django migrations
4. Add initial data (users and categories)

Usage:
python setup_mysql_db.py
"""

import os
import sys
import getpass
import django
import subprocess
import MySQLdb

# Initialize Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicalapp.settings')

def update_settings_file(password):
    """Update the database settings with the provided password."""
    settings_file = os.path.join(os.path.dirname(__file__), 'medicalapp', 'settings.py')
    
    with open(settings_file, 'r') as f:
        content = f.read()
    
    # Find the database configuration
    import re
    pattern = r"'PASSWORD': '([^']*)'"
    content = re.sub(pattern, f"'PASSWORD': '{password}'", content)
    
    with open(settings_file, 'w') as f:
        f.write(content)
    
    print("Updated settings.py with the provided password.")

def create_database(password):
    """Create the MySQL database."""
    try:
        # Connect to MySQL server
        conn = MySQLdb.connect(
            host='127.0.0.1',
            user='root',
            passwd=password,
            port=3306
        )
        
        cursor = conn.cursor()
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS medicalapp CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("Database 'medicalapp' created or already exists.")
        
        cursor.close()
        conn.close()
        
        return True
    except Exception as e:
        print(f"Error creating database: {e}")
        return False

def run_migrations():
    """Run Django migrations."""
    try:
        # Initialize Django with updated settings
        django.setup()
        
        # Run migrations
        from django.core.management import call_command
        call_command('migrate')
        
        print("Migrations completed successfully.")
        return True
    except Exception as e:
        print(f"Error running migrations: {e}")
        return False

def create_test_data():
    """Create test users and categories."""
    try:
        # Create users
        from accounts.models import CustomUser
        
        if not CustomUser.objects.filter(username='testdoctor').exists():
            CustomUser.objects.create_user(
                username='testdoctor',
                password='password123',
                email='testdoctor@example.com',
                first_name='Test',
                last_name='Doctor',
                user_type='doctor',
                address_line1='123 Medical Lane',
                city='Medical City',
                state='MS',
                pincode='12345'
            )
            print("Created test doctor user.")
            
        if not CustomUser.objects.filter(username='testpatient').exists():
            CustomUser.objects.create_user(
                username='testpatient',
                password='password123',
                email='testpatient@example.com',
                first_name='Test',
                last_name='Patient',
                user_type='patient',
                address_line1='456 Patient Ave',
                city='Patient City',
                state='PT',
                pincode='67890'
            )
            print("Created test patient user.")
        
        # Create categories
        from blog.models import Category
        from django.utils.text import slugify
        
        categories = ['Mental Health', 'Heart Disease', 'COVID-19', 'Immunization']
        
        for cat_name in categories:
            Category.objects.get_or_create(
                name=cat_name,
                defaults={'slug': slugify(cat_name)}
            )
        
        print("Created blog categories.")
        return True
    except Exception as e:
        print(f"Error creating test data: {e}")
        return False

def main():
    print("=" * 50)
    print("MySQL Database Setup for MedicalApp")
    print("=" * 50)
    
    # Get MySQL root password
    password = getpass.getpass("Enter your MySQL root password: ")
    
    # Update settings file with the password
    update_settings_file(password)
    
    # Create database
    if not create_database(password):
        print("Failed to create database. Aborting setup.")
        return
    
    # Run migrations
    if not run_migrations():
        print("Failed to run migrations. Aborting setup.")
        return
    
    # Create test data
    if not create_test_data():
        print("Failed to create test data.")
    
    print("\nSetup completed successfully!")
    print("\nYou can now run the development server:")
    print("python manage.py runserver")
    
if __name__ == "__main__":
    main()