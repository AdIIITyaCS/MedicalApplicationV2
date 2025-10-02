import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicalapp.settings')
django.setup()

from accounts.models import CustomUser

print("=" * 60)
print("USER PROFILE PICTURE DEBUG")
print("=" * 60)

users = CustomUser.objects.all()
print(f"\nTotal users in database: {users.count()}\n")

for user in users:
    print(f"Username: {user.username}")
    print(f"User Type: {user.user_type}")
    print(f"Has profile_picture: {bool(user.profile_picture)}")
    if user.profile_picture:
        print(f"Picture path: {user.profile_picture.name}")
        print(f"Picture URL: {user.profile_picture.url}")
        full_path = user.profile_picture.path
        print(f"Full path: {full_path}")
        print(f"File exists: {os.path.exists(full_path)}")
    else:
        print("No profile picture uploaded")
    print("-" * 60)
