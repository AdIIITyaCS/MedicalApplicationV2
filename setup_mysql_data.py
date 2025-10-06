"""
IMPORTANT: Before running this script, make sure to:
1. Install mysqlclient or PyMySQL
2. Update the MySQL password in both settings.py and this script 
   if different from 'password'
3. Have MySQL server running
"""

import os
import sys
import django
import subprocess

# Initialize Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicalapp.settings')
django.setup()

def create_mysql_users():
    """Create test users in the MySQL database."""
    from accounts.models import CustomUser
    
    print("Creating test users...")
    
    # Check if users already exist
    if CustomUser.objects.filter(username='testdoctor').exists():
        print("Test doctor already exists.")
    else:
        doctor = CustomUser.objects.create_user(
            username='testdoctor',
            password='password123',
            email='testdoctor@example.com',
            first_name='Test',
            last_name='Doctor',
            user_type='doctor',
            address_line1='123 Medical Street',
            city='Medical City',
            state='MS',
            pincode='12345'
        )
        print(f"Created test doctor: {doctor.username}")
    
    if CustomUser.objects.filter(username='testpatient').exists():
        print("Test patient already exists.")
    else:
        patient = CustomUser.objects.create_user(
            username='testpatient',
            password='password123',
            email='testpatient@example.com',
            first_name='Test',
            last_name='Patient',
            user_type='patient',
            address_line1='456 Patient Avenue',
            city='Patient City',
            state='PT',
            pincode='67890'
        )
        print(f"Created test patient: {patient.username}")

def create_blog_categories():
    """Create the required blog categories."""
    from blog.models import Category
    from django.utils.text import slugify
    
    print("Creating blog categories...")
    
    categories = ['Mental Health', 'Heart Disease', 'COVID-19', 'Immunization']
    
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(
            name=cat_name,
            defaults={'slug': slugify(cat_name)}
        )
        if created:
            print(f"Created category: {cat.name}")
        else:
            print(f"Category already exists: {cat.name}")

def setup_database():
    """Set up the MySQL database with test data."""
    
    # Create test users
    create_mysql_users()
    
    # Create blog categories
    create_blog_categories()

if __name__ == "__main__":
    print("=" * 50)
    print("Setting up MySQL database with initial data")
    print("=" * 50)
    
    setup_database()
    
    print("\nSetup completed!")
    print("You can now run the development server: python manage.py runserver")