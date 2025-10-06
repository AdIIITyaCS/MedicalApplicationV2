"""
Create initial data for the MedicalApp
- Creates blog categories
- Creates test doctor and patient users
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicalapp.settings')
django.setup()

from accounts.models import CustomUser
from blog.models import Category
from django.utils.text import slugify

def create_categories():
    """Create the default blog categories"""
    categories = ['Mental Health', 'Heart Disease', 'COVID-19', 'Immunization']
    print("Creating blog categories...")
    
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(
            name=cat_name,
            defaults={'slug': slugify(cat_name)}
        )
        if created:
            print(f"Created category: {cat_name}")
        else:
            print(f"Category already exists: {cat_name}")

def create_users():
    """Create test doctor and patient users"""
    print("Creating test users...")
    
    # Create a test doctor if not exists
    if not CustomUser.objects.filter(username='testdoctor').exists():
        doctor = CustomUser.objects.create_user(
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
        print("Created test doctor user: testdoctor (password: password123)")
    else:
        print("Test doctor already exists")
    
    # Create a test patient if not exists
    if not CustomUser.objects.filter(username='testpatient').exists():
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
        print("Created test patient user: testpatient (password: password123)")
    else:
        print("Test patient already exists")

if __name__ == "__main__":
    print("=" * 60)
    print("Creating initial data for the MedicalApp")
    print("=" * 60)
    
    create_categories()
    create_users()
    
    print("\nInitial data created successfully!")
    print("\nYou can now run the server:")
    print("python manage.py runserver")