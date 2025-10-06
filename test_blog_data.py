import os
import sys
import django
from django.utils.text import slugify
from pathlib import Path
import random
import datetime

# Setup Django
sys.path.append(str(Path(__file__).resolve().parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicalapp.settings')
django.setup()

from django.contrib.auth import get_user_model
from blog.models import Category, Post

# --- SEEDING DISABLED NOTICE ---
DISABLE_SEEDING = True  # Set to False manually if you really want to reseed demo posts

def create_test_data():
    if DISABLE_SEEDING:
        print("Seeding is disabled (DISABLE_SEEDING=True). No demo posts created.")
        return
    
    """Create test data for the blog app"""
    User = get_user_model()
    
    # Make sure categories exist
    categories = []
    for cat_name in ['Mental Health', 'Heart Disease', 'COVID-19', 'Immunization']:
        category, created = Category.objects.get_or_create(
            name=cat_name,
            slug=slugify(cat_name)
        )
        categories.append(category)
        print(f"Category {'created' if created else 'already exists'}: {cat_name}")
    
    # Find a doctor user, or create one if none exists
    doctor = None
    try:
        doctor = User.objects.filter(user_type='doctor').first()
        if not doctor:
            doctor = User.objects.create_user(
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
            print(f"Created test doctor user: {doctor.username}")
        else:
            print(f"Using existing doctor user: {doctor.username}")
    except Exception as e:
        print(f"Error finding/creating doctor: {e}")
        return
    
    # Create some blog posts
    sample_posts = [
        {
            'title': 'Understanding Anxiety Disorders',
            'summary': 'Anxiety disorders are the most common mental health concern in the United States. Learn about symptoms and treatment options.',
            'content': '''Anxiety disorders are the most common mental health concern in the United States. An estimated 40 million adults in the U.S. have an anxiety disorder. However, only about 37% of those suffering receive treatment.

These disorders are highly treatable, yet many people do not seek help. This is often due to a lack of understanding about mental health or fear of stigma.

Common symptoms of anxiety disorders include:
- Excessive worry
- Restlessness
- Fatigue
- Difficulty concentrating
- Irritability
- Sleep problems

Treatment options may include therapy, medication, or a combination of both. Cognitive-behavioral therapy (CBT) has been shown to be particularly effective for anxiety disorders.''',
            'category': 'Mental Health'
        },
        {
            'title': 'Heart Disease Prevention Tips',
            'summary': 'Heart disease is the leading cause of death in the United States. Learn how to reduce your risk with these prevention tips.',
            'content': '''Heart disease is the leading cause of death for both men and women in the United States. Every year, about 655,000 Americans die from heart disease—that's 1 in every 4 deaths.

The good news is that many forms of heart disease can be prevented by making healthier choices and managing health conditions.

Key prevention strategies include:

1. Eat a healthy diet that's low in salt, saturated fat, and added sugars.
2. Exercise regularly – aim for at least 150 minutes of moderate-intensity activity per week.
3. Maintain a healthy weight.
4. Quit smoking and avoid secondhand smoke.
5. Control your cholesterol and blood pressure.
6. Drink alcohol only in moderation.
7. Manage stress in healthy ways.
8. Get regular health screenings.

By making these lifestyle changes, you can significantly reduce your risk of heart disease and improve your overall health.''',
            'category': 'Heart Disease'
        },
        {
            'title': 'COVID-19 Vaccination Facts',
            'summary': 'Get the facts about COVID-19 vaccines and learn why vaccination is important for individual and public health.',
            'content': '''COVID-19 vaccines are safe and effective. They work with your immune system so your body will be ready to fight the virus if you are exposed. Getting vaccinated may also protect people around you, particularly people at increased risk for severe illness from COVID-19.

Common questions about COVID-19 vaccines:

- Are COVID-19 vaccines safe? Yes, COVID-19 vaccines have undergone extensive testing and continuous monitoring to ensure they meet safety standards.

- Can COVID-19 vaccines make me sick with COVID-19? No, none of the authorized vaccines contain the live virus that causes COVID-19.

- If I've already had COVID-19, do I still need to get vaccinated? Yes, you should be vaccinated regardless of whether you already had COVID-19.

- What are the side effects? Common side effects include pain at the injection site, fatigue, headache, muscle pain, chills, fever, and nausea. These typically resolve within a day or two.

Vaccines remain our best tool to protect against severe illness, hospitalization, and death from COVID-19.''',
            'category': 'COVID-19'
        },
        {
            'title': 'The Importance of Childhood Immunizations',
            'summary': 'Childhood immunizations protect against serious and potentially life-threatening diseases. Learn about recommended vaccines and schedules.',
            'content': '''Immunizations, or vaccines, help protect children against serious diseases. When children are not vaccinated, they are at increased risk for diseases and can also spread diseases to others in their classrooms and community.

Immunization has had a major impact on improving children's health over the past century. Most parents today have never seen first-hand the devastating consequences of diseases that vaccines now prevent, such as polio, measles, or whooping cough.

The recommended immunization schedule is designed to protect infants and children early in life, when they are most vulnerable and before they are exposed to potentially life-threatening diseases.

Key vaccines for children include:
- DTaP (diphtheria, tetanus, pertussis)
- Polio vaccine
- MMR (measles, mumps, rubella)
- Chickenpox vaccine
- Hepatitis vaccines
- Pneumococcal vaccine
- Meningococcal vaccine

By following the recommended immunization schedule, you're giving your child the best protection against serious diseases.''',
            'category': 'Immunization'
        }
    ]
    
    for post_data in sample_posts:
        # Find the right category
        category = next((c for c in categories if c.name == post_data['category']), categories[0])
        
        # Create unique slug
        slug = slugify(post_data['title'])
        unique_slug = slug
        counter = 1
        
        # Make sure the slug is unique
        while Post.objects.filter(slug=unique_slug).exists():
            unique_slug = f"{slug}-{counter}"
            counter += 1
        
        # Create the post
        post, created = Post.objects.get_or_create(
            title=post_data['title'],
            defaults={
                'slug': unique_slug,
                'author': doctor,
                'category': category,
                'summary': post_data['summary'],
                'content': post_data['content'],
                'is_draft': False  # Published posts
            }
        )
        
        if created:
            print(f"Created post: {post.title}")
        else:
            print(f"Post already exists: {post.title}")

if __name__ == "__main__":
    print("Creating test data for the blog app...")
    create_test_data()
    print("Done!")