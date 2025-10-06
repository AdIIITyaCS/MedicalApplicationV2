from django.core.management.base import BaseCommand
from blog.models import Category
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Create initial blog categories'

    def handle(self, *args, **kwargs):
        # Define the 4 initial categories as required
        categories = [
            'Mental Health',
            'Heart Disease',
            'COVID-19',
            'Immunization'
        ]
        
        created_count = 0
        existing_count = 0
        
        for category_name in categories:
            slug = slugify(category_name)
            
            # Check if category exists
            if not Category.objects.filter(slug=slug).exists():
                Category.objects.create(
                    name=category_name,
                    slug=slug
                )
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created category: {category_name}'))
            else:
                existing_count += 1
                self.stdout.write(self.style.WARNING(f'Category already exists: {category_name}'))
        
        self.stdout.write(self.style.SUCCESS(
            f'Categories created: {created_count}, already existing: {existing_count}'
        ))